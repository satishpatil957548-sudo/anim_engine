from .animation import*
import numpy as np
class Scale(Animation):
    def __init__(self, sx, sy, pivot = [0,0], **kwargs):
        self.pivot = np.asarray(pivot)
        super().__init__(**kwargs)
        self.mat = np.array([
            [sx, 0],
            [0, sy]
        ], dtype=float)

    def setup(self, scene):
        super().setup(scene)
        self.points = self.obj.points.copy()
        self.I = np.eye(2)

    def update(self, t):
        alpha = self.rate_func(t)
        t_points = self.points - self.pivot
        scale_mat = self.I + alpha * (self.mat - self.I)
        scaled_points = t_points @ scale_mat
        final_points = scaled_points + self.pivot
        self.obj.points = final_points