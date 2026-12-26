"""Draws the pictures, makes the sounds and writes skin.json: uv run --no-project --with pillow --with resvg-py --with numpy python make.py"""
import json, io, wave, numpy as np, resvg_py
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
def svg(w, h, body): return Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>')))).convert('RGBA')
def crop(im, top): w, h = im.size; k = w * 9 // 16; t = int((h - k) * top); return im.crop((0, t, w, t + k)).resize((1920, 1080), Image.LANCZOS)
def write(s): json.dump(s, open('skin.json', 'w'), indent=2)

# --- Smasnug: photo, blurred pane with round buttons, strip of apps ---
im = crop(Image.open('source/alaska.jpg').convert('RGB').crop((0, 0) + (lambda s: (s[1] * 16 // 9, s[1]))(Image.open('source/alaska.jpg').size)), 0)
im = ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.15)).enhance(1.15)
up = im.copy(); up = im.resize((1920, 1080)); soft = up.filter(ImageFilter.GaussianBlur(60))
tint = svg(1920, 1080, '<defs><linearGradient id="g"><stop offset="0" stop-color="#0c4a66"/><stop offset=".5" stop-color="#38606b"/><stop offset="1" stop-color="#8a5438"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#g)"/>').convert('RGB')
pane = Image.blend(soft, tint, .72); pane = ImageEnhance.Brightness(pane).enhance(.72); up.paste(pane.crop((0, 596, 1920, 866)), (0, 596))
strip = Image.blend(soft, Image.new('RGB', (1920, 1080), '#4b5663'), .8); up.paste(strip.crop((0, 866, 1920, 1080)), (0, 866)); ImageDraw.Draw(up).line((0, 596, 1920, 596), fill='#7fb0c4', width=2)
up.save('back.jpg', quality=90)
write({'name': 'Smasnug', 'version': '1.0', 'background': {'image': 'back.jpg'}, 'effects': {'smooth': True, 'glass': True}, 'animations': {'move': 'smooth', 'moveSpeed': 1.5, 'open': 'fade'},
  'clock': {'x': 1860, 'y': 60, 'size': 46, 'weight': 500, 'color': '#ffffff', 'align': 'right', 'shadow': '#00000080'},
  'decorations': [{'text': '{app}', 'x': 60, 'y': 616, 'size': 38, 'weight': 500, 'color': '#ffffff'}],
  'apps': {'layout': 'row', 'x': 60, 'y': 906, 'width': 204, 'gap': 6, 'spread': True, 'selected': {'grow': 1.18, 'border': '#ffffff', 'borderWidth': 5}, 'name': {'show': 'never'}},
  'settingsButton': {'x': 74, 'y': 692, 'size': 104, 'gap': 72, 'color': '#3b4753', 'background': '#ffffffd9', 'selected': {'background': '#ffffff', 'border': '#2aa3ff', 'borderWidth': 8, 'grow': 1.12}, 'names': {'size': 28, 'color': '#ffffff'},
    'buttons': [{'does': 'settings'}, {'does': 'inputs', 'image': 'inputs.png'}, {'does': 'store', 'image': 'store.png'}, {'does': 'skins', 'image': 'skins.png'}]},
  'menu': {'x': 60, 'y': 180, 'width': 900, 'rowHeight': 78, 'size': 36, 'color': '#ffffff', 'background': '#12293ab3', 'title': {'x': 84, 'y': 80, 'size': 54, 'weight': 500, 'color': '#ffffff'},
           'preview': {'x': 1080, 'y': 330, 'width': 740, 'border': '#ffffff', 'borderWidth': 4}, 'selected': {'color': '#ffffff', 'background': '#1f8fe0'}},
  'options': {'x': 1260, 'y': 200, 'width': 600, 'background': '#12293acc'}, 'sounds': {'forward': 'forward.wav', 'back': 'back.wav', 'open': 'open.wav'},
  'credits': {'Creator': 'hertn', 'Icons and sounds': 'hertn', 'Photo': 'Denali National Park'}})

# --- sounds, all made here ---
R = 44100
def save(f, s, peak=.9):
    s = s / np.abs(s).max() * peak; s[-60:] *= np.linspace(1, 0, 60)
    with wave.open(f, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((s * 32767).astype('<i2').tobytes())
def tone(f, long, fade, glide=1.): t = np.arange(int(R * long)) / R; return np.sin(2 * np.pi * f * (t + (glide - 1) * t * t / (2 * long))) * np.exp(-t / fade) * np.minimum(t / .0008, 1)
def after(*parts):   # (start in seconds, sound) laid over each other
    out = np.zeros(max(int(R * at) + len(x) for at, x in parts))
    for at, x in parts: k = int(R * at); out[k:k + len(x)] += x
    return out
def tock(f): return tone(f, .05, .007) + .5 * tone(f * 2.7, .05, .003)   # a dry wooden tick
save('forward.wav', tock(640), .8); save('back.wav', tock(540), .8)
save('open.wav', after((0, tone(523, .5, .12)), (.09, tone(784, .5, .16))), .6)
