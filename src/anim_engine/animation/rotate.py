from .animation import*
import numpy as np
class Rotate(Animation):
    def __init__(self,angle ,pivot = [0,0],**kwargs):
        self.angle = angle
        self.pivot = np.asarray(pivot)
        super().__init__(**kwargs)
    def setup(self,scene):
        super().setup(scene)
        self.start_objs = deepcopy(self.obj.get_all_obj())
        self.num_objs = len(self.start_objs)
    def update(self,t):
        alpha = self.rate_func(t)
        for index, (obj, cr_obj) in enumerate(zip(self.start_objs,self.obj.get_all_obj())):
            
            sub_alpha = self.get_sub_alpha(index,self.num_objs,alpha)
            rad = sub_alpha*self.angle
            mat = np.array([[np.cos(rad), -np.sin(rad)],
            [np.sin(rad), np.cos(rad)]])
            translated_points = obj.points - self.pivot
            rotated_points = translated_points @ mat
            
            cr_obj.points = rotated_points + self.pivot