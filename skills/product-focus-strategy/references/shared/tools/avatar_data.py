# Write the data file a talking-avatar page loads: window.POSEMETA (every pose's talk.json) and window.TRACK (the mouth track).
# Usage: python avatar_data.py <talk-dir> <track.txt> <out data.js>      (talk-dir holds one folder per pose from talk_pose.py)
import json, os, sys
talk, track, out = sys.argv[1], sys.argv[2], sys.argv[3]
meta = {p: json.load(open(os.path.join(talk, p, 'talk.json'))) for p in sorted(os.listdir(talk)) if os.path.isfile(os.path.join(talk, p, 'talk.json'))}
meta = {p: {k: m[k] for k in ('w', 'h', 'box', 'eyes') if k in m} for p, m in meta.items()}
open(out, 'w').write('window.POSEMETA=' + json.dumps(meta) + ';\nwindow.TRACK="' + open(track).read().strip() + '";\n')
print('wrote', out, 'with', len(meta), 'poses:', ', '.join(meta))
