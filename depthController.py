from iDepth import IDepth


class DepthController:

    def __init__(self, depth_sensor: IDepth, target_depth=5.0):
        self.depth_sensor = depth_sensor
        self.target_depth = target_depth
        self.tolerance = 0.1

    def control(self):
        current_depth = self.depth_sensor.get_depth()

        error = self.target_depth - current_depth

        if abs(error) <= self.tolerance:
            return "HOLD"

        elif error > 0:
            return "DOWN"

        else:
            return "UP"