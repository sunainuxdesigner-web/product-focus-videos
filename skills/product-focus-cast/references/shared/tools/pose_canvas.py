# Put one cut pose (transparent PNG from avatar_cut.py) on a flat magenta square, ready to upload to an image AI
# together with the mouth reference for its talking strip. Needs ffmpeg only.
# Usage: python pose_canvas.py <pose.png> <out.png> [canvas=700] [pose-width=600]
import subprocess, sys
src, out = sys.argv[1], sys.argv[2]
cv = int(sys.argv[3]) if len(sys.argv) > 3 else 700
pw = int(sys.argv[4]) if len(sys.argv) > 4 else 600
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0xFF00FF:s={cv}x{cv}', '-i', src, '-filter_complex',
                f'[1]scale={pw}:-1[p];[0][p]overlay=(W-w)/2:H-h-{(cv - pw) // 2 - 10}:shortest=1', '-frames:v', '1', out], check=True)
print('wrote', out)
