from .vobject import*
class Line(Vobject):
    def __init__(self,a,b,**kwargs):
        super().__init__(**kwargs)
        self.a = a
        self.b = b
        self.add_points_as_polyline([self.a,self.b])