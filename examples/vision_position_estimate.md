# Feed simulated vision position into PX4

Use this example to test the external-position path before connecting a camera,
visual-inertial odometry (VIO) system, or motion-capture system. Gazebo supplies
the true position of a simulated quadrotor. The Python script adds small
measurement noise and sends the position to PX4 through MAVSDK's Mocap plugin.
PX4's EKF2 estimator can fuse it with its other sensors. QGroundControl flies
the vehicle while the script runs.

![Gazebo and QGroundControl views with an animated replay of the measured positions](vision_position_estimate/vision-replay.gif)

The animation combines screenshots from a simulator flight with a time-compressed
replay of its logged positions.

## Set up the simulator and start the feed

Run everything on the same machine. You need a PX4 checkout with
[Gazebo Harmonic](https://docs.px4.io/main/en/sim_gazebo_gz/), desktop
[QGroundControl](https://docs.qgroundcontrol.com/master/en/qgc-user-guide/getting_started/download_and_install.html),
and Python 3.9 or later.

1. In a terminal at the root of your PX4 checkout, start the standard Gazebo X500.

   ```sh
   make px4_sitl gz_x500
   ```

2. Wait for the `pxh>` prompt in the same terminal. Enable horizontal and
   vertical vision position fusion. GNSS stays enabled for this exercise.

   ```text
   param set EKF2_EV_CTRL 3
   ```

3. Open QGroundControl and wait until the simulated X500 connects and is ready
   to fly. In a second terminal at the root of this MAVSDK-Python checkout, create
   a virtual environment and start the feed while the quad is on the ground.

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install mavsdk-grpc
   python examples/vision_position_estimate.py
   ```

   The standard local simulation uses UDP port 14550 for QGroundControl and 14540
   for MAVSDK. Both can stay connected at the same time.

## Fly and compare

1. Wait for all three positions in the Python terminal. In QGroundControl's
   **Fly View**, choose **Takeoff**, set a low altitude, and confirm the action.
   The X500 climbs in Gazebo. The three lines in the terminal report positions
   in meters along **N**orth, **E**ast, and **D**own. The D value decreases as the
   quad climbs. During a hover, the values should settle near a fixed position.
2. For horizontal movement, select a nearby point in the QGroundControl map,
   choose **Go To Location**, and confirm. Watch the N and E values change.
   Use **Land** in QGroundControl when you're done.

| Terminal label | What it shows |
| --- | --- |
| `[TRUTH]` | Gazebo's position, relative to the first ground-truth sample |
| `[VISION]` | The corresponding noisy measurement sent to PX4, in the same frame as `[TRUTH]` |
| `[PX4 EKF]` | The estimator's position change from its first valid numerical sample |

![X500 in the Gazebo world with the vehicle listed in the entity tree](vision_position_estimate/gazebo-x500.png)

![QGroundControl Fly View showing the X500 in Hold with a Go To marker and a relative altitude of 13.2 meters](vision_position_estimate/qgc-flight.png)

![Logged X500 flight comparing Gazebo truth, the injected vision position, and PX4's estimate in east and height](vision_position_estimate/flight-comparison.png)

The plot uses logged data from a takeoff and eastward move. The traces have a
common time axis and use their preflight positions as the baseline. This run
kept GNSS fusion enabled.

## Check fusion and repeat

In the PX4 console, run `listener estimator_status_flags`. Use the flags below
to check when EKF2 is using the measurements. The `[HEALTH]` line in the Python
terminal reports local-position validity, which can stay valid with GNSS alone.

| When you check | `cs_ev_pos` | `cs_ev_hgt` | `cs_gnss_pos` |
| --- | --- | --- | --- |
| Before starting the example | False | False | True |
| With the feed running | True | True | True |
| After Ctrl+C and a short timeout | False | False | True |

After landing, stop the example with **Ctrl+C**. Leave PX4 and Gazebo running
and try a noisier measurement. This time the difference between `[TRUTH]` and
`[VISION]` is easier to see.

```sh
python examples/vision_position_estimate.py --noise-std-m 0.1
```

To try delayed delivery, restart with `--delay-ms 100`. The delay is approximate
because it is based on the requested sample rate. MAVSDK timestamps these
measurements when it sends them. The default experiment uses 2 cm noise per
axis, zero added delay, and a requested ground-truth rate of 30 Hz.

If the example waits for PX4, check that the simulator is running and MAVSDK can
receive UDP traffic on port 14540. If it connects but times out on ground truth,
verify that you started the standard `gz_x500` and that Gazebo is playing. If
vision samples appear and the fusion flags stay false, check `EKF2_EV_CTRL` in
the PX4 console.

For a real camera or VIO system, replace the simulated measurement source with
its pose. Match [PX4's coordinate-frame and timing
requirements](https://docs.px4.io/main/en/ros/external_position_estimation) and
enable fusion for the measurements the source actually provides.
