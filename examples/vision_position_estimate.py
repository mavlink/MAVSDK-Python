#!/usr/bin/env python3

"""
Feed simulated external-vision position to PX4 and compare it with its estimate.

Run `make px4_sitl gz_x500` in PX4 and `param set EKF2_EV_CTRL 3` in the PX4
console. Install mavsdk-grpc and run this script while the simulated vehicle
is on the ground. Use QGroundControl to take off and land. Press Ctrl+C to
stop the feed.

See vision_position_estimate.md for the walkthrough, comparison, and
instructions for checking fusion in PX4. Use --help for noise and delay options.
"""

import argparse
import asyncio
import math
import random
import time
from collections import deque

from mavsdk_grpc import System
from mavsdk_grpc.mocap import (
    AngleBody,
    Covariance,
    PositionBody,
    VisionPositionEstimate,
)

CONNECT_ADDRESS = "udpin://0.0.0.0:14540"
SEND_RATE_HZ = 30.0
DEFAULT_NOISE_STD_M = 0.02
STATUS_INTERVAL_S = 2.0
GROUND_TRUTH_TIMEOUT_S = 10.0

EARTH_RADIUS_M = 6378137.0


def global_to_local_ned(latitude_deg, longitude_deg, altitude_m, origin):
    """Convert nearby WGS84 coordinates to a local tangent-plane NED frame."""
    origin_latitude_deg, origin_longitude_deg, origin_altitude_m = origin
    latitude_delta_rad = math.radians(latitude_deg - origin_latitude_deg)
    longitude_delta_rad = math.radians(longitude_deg - origin_longitude_deg)
    origin_latitude_rad = math.radians(origin_latitude_deg)

    north_m = EARTH_RADIUS_M * latitude_delta_rad
    east_m = EARTH_RADIUS_M * math.cos(origin_latitude_rad) * longitude_delta_rad
    down_m = origin_altitude_m - altitude_m
    return north_m, east_m, down_m


def add_position_noise(position, noise_std_m):
    """Add independent Gaussian noise to a local NED position sample."""
    return tuple(axis + random.gauss(0.0, noise_std_m) for axis in position)


def print_position(label, north_m, east_m, down_m):
    print(f"[{label}] N={north_m:+8.2f} m  E={east_m:+8.2f} m  D={down_m:+8.2f} m", flush=True)


async def wait_for_connection(drone):
    print("Waiting for PX4...")
    async for state in drone.core.connection_state():
        if state.is_connected:
            print("Connected")
            return


async def vision_position_feed(drone, noise_std_m, delay_ms):
    """Publish noisy, optionally delayed simulator truth as vision position."""
    ground_truth_stream = drone.telemetry.ground_truth()

    try:
        first_sample = await asyncio.wait_for(
            ground_truth_stream.__anext__(), timeout=GROUND_TRUTH_TIMEOUT_S
        )
    except asyncio.TimeoutError as exc:
        raise RuntimeError(
            "No simulator ground-truth data received. Check that the selected "
            "simulator publishes ground truth through PX4."
        ) from exc

    origin = (
        first_sample.latitude_deg,
        first_sample.longitude_deg,
        first_sample.absolute_altitude_m,
    )
    delay_samples = round(delay_ms * SEND_RATE_HZ / 1000.0)
    delay_buffer: deque[tuple[tuple[float, ...], tuple[float, ...]]] = deque()
    position_variance = noise_std_m**2
    covariance_matrix = [0.0] * 21
    covariance_matrix[0] = position_variance
    covariance_matrix[6] = position_variance
    covariance_matrix[11] = position_variance
    covariance_matrix[15] = math.nan
    covariance_matrix[18] = math.nan
    covariance_matrix[20] = math.nan
    pose_covariance = Covariance(covariance_matrix)
    # This ground-truth stream supplies position. PX4 treats NaN attitude as unavailable.
    unknown_attitude = AngleBody(math.nan, math.nan, math.nan)
    last_print = time.monotonic() - STATUS_INTERVAL_S

    print(
        f"Requested ground truth at {SEND_RATE_HZ:.0f} Hz "
        f"(noise={noise_std_m:.3f} m, delay={delay_ms} ms)"
    )

    async def publish_sample(sample):
        nonlocal last_print

        position = global_to_local_ned(
            sample.latitude_deg,
            sample.longitude_deg,
            sample.absolute_altitude_m,
            origin,
        )
        delay_buffer.append((position, add_position_noise(position, noise_std_m)))

        if len(delay_buffer) <= delay_samples:
            return

        truth, (north_m, east_m, down_m) = delay_buffer.popleft()
        vision_position = VisionPositionEstimate(
            time_usec=0,
            position_body=PositionBody(north_m, east_m, down_m),
            angle_body=unknown_attitude,
            pose_covariance=pose_covariance,
            reset_counter=0,
        )
        await drone.mocap.set_vision_position_estimate(vision_position)
        now = time.monotonic()
        if now - last_print >= STATUS_INTERVAL_S:
            last_print = now
            print_position("TRUTH", *truth)
            print_position("VISION", north_m, east_m, down_m)

    await publish_sample(first_sample)

    async for sample in ground_truth_stream:
        await publish_sample(sample)


async def monitor_local_position(drone):
    """Display displacement from PX4's first finite local position sample."""
    origin = None
    last_print = time.monotonic() - STATUS_INTERVAL_S

    async for position_velocity in drone.telemetry.position_velocity_ned():
        position = position_velocity.position
        if not all(
            math.isfinite(axis) for axis in (position.north_m, position.east_m, position.down_m)
        ):
            continue
        if origin is None:
            origin = position
        now = time.monotonic()
        if now - last_print < STATUS_INTERVAL_S:
            continue
        last_print = now
        print_position(
            "PX4 EKF",
            position.north_m - origin.north_m,
            position.east_m - origin.east_m,
            position.down_m - origin.down_m,
        )


async def monitor_local_position_health(drone):
    """Report changes in PX4 local-position validity."""
    previous_state = None

    async for health in drone.telemetry.health():
        current_state = health.is_local_position_ok

        if current_state != previous_state:
            state_text = "valid" if current_state else "not valid"
            print(f"[HEALTH] PX4 local position is {state_text}")
            previous_state = current_state


async def run(noise_std_m, delay_ms):
    drone = System()
    tasks = []

    await drone.connect(system_address=CONNECT_ADDRESS)
    await wait_for_connection(drone)

    try:
        await drone.telemetry.set_rate_ground_truth(SEND_RATE_HZ)

        tasks = [
            asyncio.create_task(vision_position_feed(drone, noise_std_m, delay_ms)),
            asyncio.create_task(monitor_local_position(drone)),
            asyncio.create_task(monitor_local_position_health(drone)),
        ]
        await asyncio.gather(*tasks)

    finally:
        for task in tasks:
            task.cancel()

        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)


def main():
    parser = argparse.ArgumentParser(description="Feed simulated vision position to PX4.")
    parser.add_argument(
        "--noise-std-m",
        type=float,
        default=DEFAULT_NOISE_STD_M,
        help="Position noise standard deviation per axis in meters (default: %(default)s).",
    )
    parser.add_argument(
        "--delay-ms",
        type=int,
        default=0,
        help="Approximate delivery delay in milliseconds (default: %(default)s).",
    )
    args = parser.parse_args()
    if not math.isfinite(args.noise_std_m) or args.noise_std_m < 0:
        parser.error("--noise-std-m must be a finite, non-negative number")
    if args.delay_ms < 0:
        parser.error("--delay-ms must be non-negative")

    try:
        asyncio.run(run(args.noise_std_m, args.delay_ms))
    except KeyboardInterrupt:
        print("\nStopped")
    except RuntimeError as error:
        parser.exit(1, f"\nError: {error}\n")


if __name__ == "__main__":
    main()
