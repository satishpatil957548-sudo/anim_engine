import numpy as np
from ..utils.cubic_bezier_box import*
class Vobject:
    """a class that represent a vector graphics"""
    def __init__(self,
        points = np.array([]),
        stroke_rgb =[1,1,1],
        stroke_opacity = 1,
        stroke_width = 1,
        fill_rgb = [1,1,1],
        fill_opacity = 0,
        rgb_source = None
        ):
        self.points = points
        self.stroke_rgb = stroke_rgb
        self.stroke_opacity = stroke_opacity
        self.stroke_width = stroke_width
        self.fill_rgb = fill_rgb
        self.fill_opacity = fill_opacity
        self.rgb_source = rgb_source
        self.position = None
        self.sub_obj = []
    
    def scale(self, sx, sy, pivot = None):
        if len(self.points) != 0:
            if pivot is None:
                self.points = self.points @ np.array([[sx,0],[0,sy]])
            else:
                translated_points = self.points - np.asarray(pivot)
                scaled_points = translated_points @ np.array([[sx, 0], [0, sy]])
                self.points = scaled_points + np.asarray(pivot)
        return self

    def translate(self, tx,ty):
        self.points += np.array([tx,ty])
        return self

    def rotate(self, angle,pivot = None):
        if len(self.points) != 0:
            mat = np.array([[np.cos(aangle), -np.sin(angle)],
                [np.sin(angle), np.cos(angle)]])
            if pivot is None:
                self.points = self.points @ mat
            else:
                translated_points = self.points - np.asarray(pivot)
                rotated_points = translated_points @ mat
                self.points = rotated_points + np.asarray(pivot)
        return self

    def translate_to(self, x, y):
        if len(self.points) != 0:
            delta = self.get_position() - np.array([x, y])
            self.points = self.points + delta
        return self
                                      

    def draw(self,ctx):
        if len(self.points) != 0:
            pre_i = 0
            ctx.move_to(*self.points[0])
            for i in range(0, len(self.points), 4):
                if not np.allclose(self.points[pre_i], self.points[i],atol = 1e-6):
                    ctx.move_to(*self.points[i])
                ctx.curve_to(*self.points[i+1], *self.points[i+2], *self.points[i+3])
                pre_i = i+3
        if self.fill_opacity > 0:
            ctx.set_source_rgba(*self.fill_rgb, self.fill_opacity)
            ctx.fill_preserve()
        if self.stroke_opacity > 0:
            ctx.set_source_rgba(*self.stroke_rgb,self.stroke_opacity)
            ctx.set_line_width(self.stroke_width)
            ctx.stroke()
    
    def add_points_as_bezier(self,points):
        if len(self.points) == 0:
            self.points = np.asarray(points)
        else:
            i = len(self.points)
            j = len(points)
            new_points = np.zeros((i+j,2))
            new_points[:i] = self.points
            new_points[i:] = np.asarray(points)
            self.points = new_points

    def line_to(self,point):
        if len(self.points) == 0:
            raise RuntimeError("there is no currnet point in vobject ")
        else:
            points = [self.points[-1], self.points[-1], point,point]
            self.add_points_as_bezier(points)
    
    def add_curve(self,p0,p1,p2,p3):
        self.add_points_as_bezier(np.array([p0,p1,p2,p3]))
    
    def add_points_as_polyline(self,points):
        bezier_points = []
        cr = points[0]
        for i in range(1,len(points)):
            bezier_points.append(cr)
            bezier_points.append(cr)
            bezier_points.append(points[i])
            bezier_points.append(points[i])
            cr = points[i]
        self.add_points_as_bezier(bezier_points)
            
    def curve_to(self,p1,p2,p3):
        if len(self.points) == 0:
            raise RuntimeError("there is no currnet point in vobject ")
        else:
            p0 = self.points[-1]
            self.add_curve(p0,p1,p2,p3)

    def get_all_obj(self):
        objs = []
        self.append_sub_obj_to(objs)
        return objs

    def append_sub_obj_to(self,objs):
        if self not in objs:
            objs.append(self)
        else:
            raise RuntimeError("there is cycle in tree")
        for obj in self.sub_obj:
            obj.append_sub_obj_to(objs)
    
# Assume curves is a list of [(P0,P1,P2,P3), ...]
    def get_bounding_box(self):
        all_min_x, all_min_y = float('inf'), float('inf')
        all_max_x, all_max_y = float('-inf'), float('-inf')
        
        for i in range(0,len(self.points), 4):
            (min_x, min_y), (max_x, max_y) = cubic_bezier_extrema(self.points[i], self.points[i+1], self.points[i+2], self.points[i+3])
            all_min_x = min(all_min_x, min_x)
            all_min_y = min(all_min_y, min_y)
            all_max_x = max(all_max_x, max_x)
            all_max_y = max(all_max_y, max_y)
        
        return (all_min_x, all_min_y), (all_max_x, all_max_y)

    def get_position(self):
        if self.position is None:
            box = self.get_bounding_box()
            dx = box[1][0] - box[0][0]
            dy = box[1][1] - box[0][1]
            x = box[0][0] + dx/2
            y = box[0][1] + dy/2
            self.position = [x, y]
        return self.position