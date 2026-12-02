"""hoja_clips.py <tema>: un fotograma de cada clip que usa el spec, con su nombre (los nombres del banco a veces mienten)."""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw
tema = sys.argv[1]
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
d = json.load(open(os.path.join(R, 'vox', tema + '.spec.json'), encoding='utf-8'))
clips = sorted((k, v) for k, v in d['medios'].items() if k.endswith('.mp4'))
out = os.path.join(R, 'vox', 'flujo', 'clips_' + tema); os.makedirs(out, exist_ok=True)
ims = []
for k, v in clips:
    f = os.path.join(out, k[:-4] + '.jpg')
    if not os.path.exists(f):
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', '2', '-i', os.path.join(R, v), '-frames:v', '1', '-vf', 'scale=480:-2', f])
    if os.path.exists(f):
        im = Image.open(f).convert('RGB').resize((480, 270)); dr = ImageDraw.Draw(im)
        dr.rectangle((0, 0, 480, 16), fill='black'); dr.text((4, 2), k[:-4], fill='yellow'); ims.append(im)
cols = 4; rows = (len(ims) + cols - 1) // cols
h = Image.new('RGB', (cols * 480, rows * 270))
for i, im in enumerate(ims): h.paste(im, ((i % cols) * 480, (i // cols) * 270))
h.save(os.path.join(out, 'hoja.jpg'), quality=85); print(len(ims), os.path.join(out, 'hoja.jpg'))
