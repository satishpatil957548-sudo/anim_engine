from .vobject import*
import math

class Circle(Vobject):
    def __init__(self, radius = 1, x = 0, y = 0,**kwargs):
        super().__init__(**kwargs)
        self.radius = radius
        self.x = x
        self.y = y
        self.k = self.radius*4*(math.sqrt(2) -1 )/3
        self.add_points_as_bezier([
            [self.radius, 0],[self.radius, self.k], [self.k, self.radius], [0, self.radius],
            [0,self.radius], [-self.k, self.radius], [-self.radius, self.k], [-self.radius, 0],
            [-self.radius, 0], [-self.radius, -self.k], [-self.k, -self.radius], [0, -self.radius],
            [0, -self.radius], [self.k, -self.radius], [self.radius, -self.k], [self.radius, 0]
            ])
        self.translate(self.x,self.y)