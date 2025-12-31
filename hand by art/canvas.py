import cv2
import numpy as np

class Canvas:
    def __init__(self):
        self.canvas = np.zeros((480, 640, 3), dtype=np.uint8)
        self.color = (255, 0, 0)
        self.brush = 5
        self.xp, self.yp = 0, 0

    def draw(self, x, y):
        if self.xp == 0 and self.yp == 0:
            self.xp, self.yp = x, y

        cv2.line(self.canvas, (self.xp, self.yp), (x, y), self.color, self.brush)
        self.xp, self.yp = x, y

    def clear(self):
        self.canvas[:] = 0

    def reset(self):
        self.xp, self.yp = 0, 0
