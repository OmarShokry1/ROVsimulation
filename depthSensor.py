from iDepth import IDepth

class DepthSensor(IDepth):

    def __init__(self, initial_depth=0.0):
        self.depth = initial_depth

    def get_depth(self):
        return self.depth

    def update_depth(self, change):
        self.depth += change

        if self.depth < 0:
            self.depth = 0.0