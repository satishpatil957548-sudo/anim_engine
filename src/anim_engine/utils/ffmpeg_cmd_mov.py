[
'ffmpeg', '-y',
'-f', 'rawvideo',
'-pix_fmt', 'argb',
'-s', f'{self.resolution[0]}x{self.resolution[1]}',
'-r', str(self.fps),
'-i', '-',
'-c:v', 'qtrle',
f'{self.file_name}.mov'
] Change this for MP4

self.ffmpeg_command = [
    'ffmpeg', '-y',

    '-f', 'rawvideo',
    '-pix_fmt', 'bgra',
    '-s', f'{self.resolution[0]}x{self.resolution[1]}',
    '-r', str(self.fps),
    '-i', '-',

    '-c:v', 'h264_mediacodec',
    '-pix_fmt', 'yuv420p',

    f'{self.file_name}.mp4'
]