from .animation import*
from ..utils.cubic_bezier_functions import*#from copy import deepcopy
import numpy as np
class Create(Animation):
    def __init__(self,**kwargs):
        super().__init__(**kwargs)
    def setup(self,scene):
        super().setup(scene)
        self.set_len_atrib()
        self.objs = self.obj.get_all_obj()
        self.objs = deepcopy(self.objs)
        self.num_objs = len(self.objs)

    def update(self,t):
        alpha = self.rate_func(t)
        for index, (obj, cr_obj) in enumerate(zip(self.objs,self.obj.get_all_obj())):
            sub_alpha = self.get_sub_alpha(index,self.num_objs,alpha)
            cr_obj.points = np.array([])
            cr_len = obj.total_arc_len * sub_alpha
            pre_len = 0
            for index_1, length in enumerate(obj.cl):
                if cr_len <= length:
                    i = index_1*4
                    t = (cr_len-pre_len) /(length-pre_len)
                    cr_obj.points = obj.points[:i]
                    left, _ = split_cubic_bezier(obj.points[i],obj.points[i+1],obj.points[i+2],obj.points[i+3],t)
                    cr_obj.add_curve(*left)
                    break
                pre_len = length
            
    def set_len_atrib(self):
        for obj in self.obj.get_all_obj():
            length = 0
            cl = []
            for i in range(0, len(obj.points),4):
                p0 = obj.points[i]
                p1 = obj.points[i+1]
                p2 = obj.points[i+2]
                p3 = obj.points[i+3]
                length += cubic_bezier_arc_length(p0, p1, p2, p3)
                cl.append(length)
            obj.total_arc_len = length
            obj.cl = cl