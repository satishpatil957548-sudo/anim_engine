from .vobject import*

class Polygon(Vobject):
    def __init__(self,vertices,**kwargs):
        super().__init__(**kwargs)
        self.vertices = vertices
        self.add_points_as_polyline(self.vertices)
        self.line_to(self.vertices[0]) # close the polygon