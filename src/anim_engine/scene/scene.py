import numpy as np
import time
import subprocess
import cairo
from ..animation.animation import Animation
class Scene:
    def __init__(self,
        file_name = "video",
        resolution = (1920,1080),
        fps = 30):
        self.time = 0
        self.file_name = file_name
        self.resolution = resolution
        self.fps = fps
        self.canvas = []
        self.animations = []
        self.surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.resolution[0], self.resolution[1])
        self.ffmpeg_command =  [
    'ffmpeg', '-y',
    '-f', 'rawvideo',
    '-pix_fmt', 'bgra',                         # input from pycairo
    '-s', f'{self.resolution[0]}x{self.resolution[1]}',
    '-r', str(self.fps),
    '-i', '-',

    # convert to mp4-compatible format
    '-vf', 'format=yuv420p',
    '-c:v', 'libx264',
    '-preset', 'medium',
    '-crf', '18',

    f'{self.file_name}.mp4'
]
    
    def add(self,*objs):
        for obj in objs:
            if obj not in self.canvas:
                self.canvas.append(obj)
    
    def play(self,*animations):
        for anim in animations:
            anim.start_time = self.time
            anim.total_time = anim.start_time +anim.duration
            self.time = max([self.time, anim.total_time])
            self.animations.append(anim)


    def play_explicit(self,*animations):
        for anim in animations:
            self.animations.append(anim)


    def get_total_time(self):
        time = max([anim.start_time + anim.duration for anim in self.animations ])
        return time
        
    def capture_scene(self,ctx):
        ctx.set_source_rgba(0, 0, 0, 1) 
        ctx.paint()
        for obj in self.canvas:
            ctx.new_path()
            obj.draw(ctx)
        return self.surface.get_data()
    
    def gen_img(self):
        ctx = cairo.Context(self.surface)
        ctx.translate(self.resolution[0]/2,self.resolution[1]/2)
        ctx.scale(1,-1)
        for obj in self.canvas:
            obj.draw(ctx)
        self.surface.write_to_png(f"{self.file_name}.png")
        subprocess.run(["xdg-open", f"{self.file_name}.png"])

    def render_video(self):
        total_time = self.get_total_time()
        time_steps = np.linspace(0, total_time, total_time*self.fps)
        pipe = subprocess.Popen(
    self.ffmpeg_command,
    stdin=subprocess.PIPE,
    stdout=subprocess.DEVNULL,
    stderr=subprocess.PIPE  # capture errors!
)
        ctx = cairo.Context(self.surface)
        ctx.translate(self.resolution[0]/2,self.resolution[1]/2)
        ctx.scale(1,-1)
        if self.resolution[0] != 1920 and self.resolution[1] != 1080:
            sx = self.resolution[0]/1920
            sy = self.resolution[1]/1080
            ctx.scale(sx,sy)
        start_time_ = time.time()
        for t in time_steps:
            index = 0
            while index < len(self.animations):
                anim = self.animations[index]
                if t >= anim.start_time and t < anim.total_time:
                    if not anim.started:
                        anim.setup(self)
                        anim.update(0)
                    else:
                        anim.update((t-anim.start_time)/anim.duration)
                    index += 1
                elif t >= anim.total_time:
                    anim.update(1)
                    #this will remove anim from sn
                    anim.finish(self)
                else:
                    index += 1
            buffer = self.capture_scene(ctx)
            pipe.stdin.write(buffer)
        pipe.stdin.close()
        pipe.wait()
        end_time = time.time()
        print(f"name : {self.file_name}\nresolution : {self.resolution[0]}x{self.resolution[1]}\nfps: {self.fps}")
        print(f"renderd in {end_time - start_time_} sec")

    def wait(self, duration = 1):
        anim = Animation(duration = duration)
        self.play(anim)     