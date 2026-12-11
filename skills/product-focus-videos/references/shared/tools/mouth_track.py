# Build the 30 fps mouth track for a talking avatar: one letter per frame, c = closed, o = open, u = round ("oh").
# Rhubarb gives the shape, the voice's loudness gives the flap (simple cartoon lip-sync, about 5 changes a second).
#   E, F -> u   C, D, H -> o   B -> o while the voice is loud, else c   A, G, X -> c   no state lasts 1 frame.
# Needs ffmpeg + numpy. First run Rhubarb on a 16 kHz mono WAV with the script as dialog text:
#   ffmpeg -i voice.mp3 -ac 1 -ar 16000 voice16.wav
#   rhubarb -q -f json -d script.txt voice16.wav > mouth.json        (add -r phonetic for Hindi and other non-English)
# Usage: python mouth_track.py mouth.json voice16.wav track.txt <video-seconds>
# In the page: const mouthAt = t => TRACK[Math.floor(t * 30)] || 'c'   (see talking-avatar.js)
import json, subprocess, sys, numpy as np
cues = json.load(open(sys.argv[1]))['mouthCues']; wav = sys.argv[2]; out = sys.argv[3]; dur = float(sys.argv[4])
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', wav, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout
x = np.frombuffer(raw, np.float32); fps = 30; n = int(dur * fps) + 1
env = np.array([np.sqrt((x[int(i / fps * 16000):int((i + 1) / fps * 16000)] ** 2).mean() + 1e-12) if int(i / fps * 16000) < len(x) else 0 for i in range(n)])
db = 20 * np.log10(env + 1e-9); loud = db > (np.percentile(db[db > -60], 55) if (db > -60).any() else -30)
def cue(t):
    for c in cues:
        if c['start'] <= t < c['end']: return c['value']
    return 'X'
tr = []
for i in range(n):
    t = (i + 0.5) / fps; v = cue(t)
    if v in 'EF': s = 'u'
    elif v in 'CDH': s = 'o'
    elif v == 'B' and loud[i]: s = 'o'
    else: s = 'c'
    tr.append(s)
# no 1-frame flickers: a state must hold >= 2 frames
for i in range(1, n - 1):
    if tr[i] != tr[i - 1] and tr[i] != tr[i + 1]: tr[i] = tr[i - 1]
s = ''.join(tr); open(out, 'w').write(s)
print('frames', n, 'closed', s.count('c'), 'open', s.count('o'), 'round', s.count('u'), 'switches', sum(1 for i in range(1, n) if s[i] != s[i - 1]))
