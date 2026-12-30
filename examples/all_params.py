#!/usr/bin/env python3

import asyncio
from mavsdk_grpc import System


async def run():
    # Connect to the drone
    drone = System()
    await drone.connect(system_address="udpin://0.0.0.0:14540")

    # Get the list of parameters
    all_params = await drone.param.get_all_params()

    # Iterate through all int parameters
    for int_param in all_params.int_params:
        print(f"{int_param.name}: {int_param.value}")

    for float_param in all_params.float_params:
        print(f"{float_param.name}: {float_param.value}")


# Run the asyncio loop
asyncio.run(run())
