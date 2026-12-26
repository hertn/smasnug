"""Draws the pictures, makes the sounds and writes skin.json: uv run --no-project --with pillow --with resvg-py --with numpy python make.py"""
import json, io, wave, numpy as np, resvg_py
from PIL import Image, ImageDraw, ImageEnhance
def svg(w, h, body): return Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>')))).convert('RGBA')

STRIP, LOW, TOP, END = '#11405a', '#112f42', 902, 1055   # the strip with the apps, and what is under it
CELL, LEFT = 96, 24                                     # the flat buttons at the left of the strip
RIGHT = LEFT + 4 * CELL
im = Image.open('source/alaska.jpg').convert('RGB'); w, h = im.size; im = im.crop((0, 0, h * 16 // 9, h)).resize((1920, 1080), Image.LANCZOS)
im = ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.12)).enhance(1.12).convert('RGBA')
im.alpha_composite(svg(1920, 1080, f'''<defs><linearGradient id="g" x1="0" y1="560" x2="0" y2="{TOP}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{LOW}" stop-opacity="0"/><stop offset=".2" stop-color="{LOW}" stop-opacity=".72"/><stop offset="1" stop-color="{LOW}" stop-opacity=".93"/></linearGradient></defs>
<rect y="560" width="1920" height="{TOP-560}" fill="url(#g)"/><rect y="{TOP}" width="1920" height="{END-TOP}" fill="{STRIP}"/><rect x="{RIGHT+6}" y="{TOP+26}" width="2" height="{END-TOP-52}" fill="#8fb0c0"/><rect y="{END}" width="1920" height="{1080-END}" fill="{LOW}"/>'''))
im.convert('RGB').save('back.jpg', quality=91)
# flat icons, a little low in their square: that puts them in the middle of the strip
for f in ('inputs', 'store', 'skins'):
    i = Image.open(f'source/{f}.png').convert('RGBA').resize((176, 176), Image.LANCZOS); o = Image.new('RGBA', (200, 200)); o.paste(i, (12, 32)); o.save(f + '.png')
teeth = ''.join(f'<rect x="92" y="78" width="16" height="16" rx="3" transform="rotate({a} 100 120)"/>' for a in range(0, 360, 45))
svg(200, 200, f'<g fill="#fff">{teeth}</g><circle cx="100" cy="120" r="27" fill="none" stroke="#fff" stroke-width="9"/><circle cx="100" cy="120" r="9" fill="#fff"/>').save('settings.png')

json.dump({'name': 'Smasnug', 'version': '1.1', 'background': {'image': 'back.jpg'}, 'effects': {'smooth': True}, 'animations': {'move': 'smooth', 'moveSpeed': 1.6, 'background': 'cut'},
  'clock': {'x': 1860, 'y': 56, 'size': 42, 'weight': 500, 'color': '#ffffff', 'align': 'right', 'shadow': '#00000080'},
  'decorations': [{'image': 'back.jpg', 'x': 0, 'y': 0, 'width': 1920}],
  'apps': {'layout': 'grid', 'columns': 12, 'x': RIGHT + 26, 'y': TOP + 21, 'width': 110, 'shape': 1, 'gap': 10, 'rowGap': 60, 'selected': {'grow': 1.39, 'shadow': .5}, 'name': {'show': 'never'}},
  'shelf': {'title': {'x': 60, 'y': 556, 'size': 34, 'weight': 500, 'color': '#ffffff'}, 'width': 1400,
            'posters': {'x': 60, 'bottom': 850, 'height': 214, 'gap': 10, 'headingSize': 28, 'color': '#ffffff', 'selected': {'grow': 1.06, 'border': '#ffffff', 'borderWidth': 4}}},
  'settingsButton': {'x': LEFT, 'y': TOP + 18, 'size': CELL, 'gap': 0, 'corner': 0, 'color': '#dfe9ec', 'background': STRIP, 'selected': {'background': '#2f7fa8'}, 'names': {'size': 21, 'color': '#ffffff'},
    'buttons': [{'does': 'settings', 'image': 'settings.png'}, {'does': 'inputs', 'image': 'inputs.png'}, {'does': 'store', 'image': 'store.png'}, {'does': 'skins', 'image': 'skins.png'}]},
  'menu': {'x': 60, 'y': 180, 'width': 820, 'rowHeight': 78, 'size': 34, 'color': '#e6eef0', 'background': '#112f42f2', 'title': {'x': 78, 'y': 80, 'size': 50, 'weight': 500, 'color': '#ffffff'},
           'preview': {'x': 1000, 'y': 330, 'width': 820, 'border': '#ffffff', 'borderWidth': 3}, 'selected': {'color': '#112f42', 'background': '#ffffff'}},
  'options': {'x': 1260, 'y': 200, 'width': 600, 'background': '#11405af5'},
  'sounds': {'forward': 'forward.wav', 'back': 'back.wav', 'open': 'open.wav'},
  'credits': {'Creator': 'hertn', 'Icons and sounds': 'hertn', 'Photo': 'Denali National Park'}}, open('skin.json', 'w'), indent=2)

# --- sounds: one soft, pure note. The same for every move, a little higher when an app opens ---
R = 44100
def save(f, s, peak):
    s = s / np.abs(s).max() * peak; s[-200:] *= np.linspace(1, 0, 200)
    with wave.open(f, 'wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(R); o.writeframes((s * 32767).astype('<i2').tobytes())
def blip(note, long, rise, fade): t = np.arange(int(R * long)) / R; return np.sin(2 * np.pi * note * t) * np.minimum(t / rise, 1) ** 1.5 * np.exp(-np.maximum(t - rise, 0) / fade)
save('forward.wav', blip(393, .13, .011, .042), .5); save('back.wav', blip(393, .13, .011, .042), .5); save('open.wav', blip(494, .16, .009, .043), .6)
