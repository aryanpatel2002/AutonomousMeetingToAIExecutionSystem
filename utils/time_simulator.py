
class TimeSimulator:
    def __init__(self):
        self.step = 0

    def tick(self):
        self.step += 1
        return self.step

    def fast_forward(self, steps=3):
        return [self.tick() for _ in range(steps)]