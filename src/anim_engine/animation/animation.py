from ..utils.rate_functions import linear
from ..utils.interpolate import interpolate
from copy import deepcopy
class Animation:
    def __init__(self,
        obj = None,
        start_time = 0,
        duration = 1,
        rate_func = linear,
        lag_ratio = 0):
        self.obj = obj
        self.start_time = start_time
        self.duration = duration
        self.total_time = self.start_time + self.duration
        self.rate_func = rate_func
        self.started = False
        self.lag_ratio = lag_ratio
    
    def update(self,t):
        pass
        

    def get_sub_alpha(self,index,num_objs,alpha):
        full_time = (num_objs-1)*self.lag_ratio + 1
        start_time = index*self.lag_ratio
        current_time = full_time*alpha
        sub_alpha = current_time - start_time
        if sub_alpha < 0:
            return 0
        elif sub_alpha >1:
            return 1
        else:
            return sub_alpha

    def setup(self,scene):
        if self.obj is not None:
            scene.add(self.obj)
        self.started = True
        
        
    
    def finish(self,scene):
        scene.animations.remove(self)

                                