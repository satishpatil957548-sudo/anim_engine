from .polygon import*
class Triangle(Polygon):
    def __init__(self, a = [-100,-100], b = [100,-100] , c = [0,100], **kwargs):
        super().__init__(vertices = [a,b,c],**kwargs)