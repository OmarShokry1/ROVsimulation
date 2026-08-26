from depthSensor import DepthSensor
from depthController import DepthController

sensor = DepthSensor(initial_depth=0.0)
controller = DepthController(depth_sensor=sensor, target_depth=5.0)

for i in range(15):
    current_depth = sensor.get_depth()
    action = controller.control()

    print(
        f"Depth: {current_depth:.2f} m | "
        f"Target: {controller.target_depth:.2f} m | "
        f"Action: {action}"
    )

    if action == "DOWN":
        sensor.update_depth(0.5)

    elif action == "UP":
        sensor.update_depth(-0.5)