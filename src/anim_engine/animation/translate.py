from .animation import*
import numpy as np
class Translate(Animation):
    def __init__(self,tx,ty ,**kwargs):
        self.delta = np.array([tx,ty])
        super().__init__(**kwargs)
    def setup(self,scene):
        super().setup(scene)
        self.start_objs = deepcopy(self.obj.get_all_obj())
        self.num_objs = len(self.start_objs)
    def update(self,t):
        alpha = self.rate_func(t)
        for index , (start_obj,cr_obj) in enumerate(zip(self.start_objs,self.obj.get_all_obj())):
            sub_alpha = self.get_sub_alpha(index,self.num_objs,alpha)
            translate_val = self.delta*sub_alpha
            translated_points = start_obj.points + translate_val
            cr_obj.points = translated_points