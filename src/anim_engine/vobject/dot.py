from .circle import*
class Dot(Circle):
    def __init__(self, radius = 1, x = 0, y = 0,**kwargs):
        super().__init__(radius, x, y,**kwargs)
            
        