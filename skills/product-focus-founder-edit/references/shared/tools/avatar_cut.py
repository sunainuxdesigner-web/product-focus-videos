# Cut an avatar pose sheet (a grid of poses on a flat key colour, usually magenta #FF00FF) into one transparent PNG
# per pose, trimmed to the character, plus a check sheet on a light and a dark background.
# Needs only ffmpeg and numpy (no Pillow).
# Usage: python avatar_cut.py <sheet.png|jpg|webp> <out-dir> [cols=4] [rows=2] [names=one,point,think,shock,wave,phone,thumb,wink] [key=FF00FF]
import json, os, subprocess, sys
import numpy as np

src, out = sys.argv[1], sys.argv[2]
cols = int(sys.argv[3]) if len(sys.argv) > 3 else 4
rows = int(sys.argv[4]) if len(sys.argv) > 4 else 2
names = (sys.argv[5] if len(sys.argv) > 5 else 'one,point,think,shock,wave,phone,thumb,wink').split(',')
key = sys.argv[6] if len(sys.argv) > 6 else 'FF00FF'
kr, kg, kb = (int(key[i:i + 2], 16) for i in (0, 2, 4))
os.makedirs(out, exist_ok=True)

w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                '-of', 'csv=p=0', src], capture_output=True, text=True, check=True).stdout.strip().split(','))
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True, check=True).stdout
img = np.frombuffer(raw, np.uint8).reshape(h, w, 4).astype(np.float32)

def save_png(a, path):
    hh, ww = a.shape[:2]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{ww}x{hh}', '-i', '-',
                    '-frames:v', '1', path], input=a.astype(np.uint8).tobytes(), check=True)

meta = {}
cw, ch = w / cols, h / rows
for i, name in enumerate(names[:cols * rows]):
    x0, y0 = int(round((i % cols) * cw)), int(round((i // cols) * ch))
    cell = img[y0:int(round(y0 + ch)), x0:int(round(x0 + cw))].copy()
    r, g, b = cell[..., 0], cell[..., 1], cell[..., 2]
    # distance from the key colour; magenta-ness = how much r and b exceed g
    dist = np.sqrt((r - kr) ** 2 + (g - kg) ** 2 + (b - kb) ** 2)
    spill = np.clip((np.minimum(r, b) - g) / 255.0, 0, 1)                     # >0 where the pixel leans magenta
    alpha = np.clip((dist - 60) / 90, 0, 1)                                   # hard key with a soft 60–150 edge
    alpha = np.minimum(alpha, 1 - np.clip((spill - 0.35) / 0.25, 0, 1) * (dist < 200))
    # despill: pull the magenta cast out of the edge pixels
    m = np.minimum(r, b); over = np.clip(m - g, 0, None) * (alpha < 1)
    cell[..., 0] -= over; cell[..., 2] -= over
    cell[..., 3] = alpha * 255
    ys, xs = np.where(alpha > 0.5)
    if len(ys) == 0:
        print('empty cell', name); continue
    pad = 6
    t, l = max(0, ys.min() - pad), max(0, xs.min() - pad)
    btm, rgt = min(cell.shape[0], ys.max() + pad + 1), min(cell.shape[1], xs.max() + pad + 1)
    crop = np.clip(cell[t:btm, l:rgt], 0, 255)
    save_png(crop, os.path.join(out, f'{name}.png'))
    meta[name] = {'w': int(rgt - l), 'h': int(btm - t), 'cell_offset': [int(x0 + l), int(y0 + t)]}
    print(f'{name}: {rgt - l}x{btm - t}')

json.dump(meta, open(os.path.join(out, 'poses.json'), 'w'), indent=1)
# check sheet: every pose composited on light and dark, to spot magenta fringes
crops = []
for name in meta:
    t, l = meta[name]['cell_offset'][1], meta[name]['cell_offset'][0]
    crops.append(name)
H = 300
for bg, tag in (((244, 241, 234), 'light'), ((17, 17, 17), 'dark')):
    row = []
    for name in crops:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(out, name + '.png'), '-vf', f'scale=-1:{H}',
                              '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True, check=True).stdout
        ww = len(raw) // (H * 4); a = np.frombuffer(raw, np.uint8).reshape(H, ww, 4).astype(np.float32)
        al = a[..., 3:4] / 255; comp = a[..., :3] * al + np.array(bg, np.float32) * (1 - al)
        tile = np.ones((H, 300, 3), np.float32) * np.array(bg, np.float32); x = max(0, (300 - ww) // 2)
        tile[:, x:x + min(ww, 300)] = comp[:, :min(ww, 300)]; row.append(tile)
    sheet = np.concatenate(row, 1); sheet = np.concatenate([sheet, np.full(sheet.shape[:2] + (1,), 255, np.float32)], 2)
    save_png(sheet, os.path.join(out, f'check-{tag}.png'))
print('wrote', out, '(look at check-light.png and check-dark.png for magenta fringes)')
