
class Vgroup:
    def __init__(self,vobjects = []):
        self.vobjects = vobjects
    def get_all_obj(self):
        objs = []
        for obj in self.vobjects:
            for obj_ in obj.get_all_obj():
                objs.append(obj_)
        return objs
    def draw(self,ctx):
        for vobj in self.vobjects:
            vobj.draw(ctx)
    def scale(self,sx,sy):
        for vobj in self.vobjects:
            vobj.scale(sx,sy)