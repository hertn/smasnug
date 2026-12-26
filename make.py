"""Draws the pictures and writes skin.json: uv run --no-project --with pillow --with resvg-py python make.py"""
import json, io, resvg_py
from PIL import Image
def svg(w, h, body): return Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>')))).convert('RGBA')

STRIP, LOW, TOP, END = '#11405a', '#112f42', 902, 1055   # the strip with the apps, and what is under it
FADE = 600                                              # where the picture starts to get darker
CELL, LEFT = 96, 24                                     # the flat buttons at the left of the strip
RIGHT = LEFT + 4 * CELL
# The strip lies over the artwork of the chosen app, which gets darker towards it
svg(1920, 1080 - FADE, f'''<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{LOW}" stop-opacity="0"/><stop offset=".5" stop-color="{LOW}" stop-opacity=".4"/><stop offset="1" stop-color="{LOW}" stop-opacity=".8"/></linearGradient></defs>
<g transform="translate(0 {-FADE})"><rect y="{FADE}" width="1920" height="{TOP-FADE}" fill="url(#g)"/><rect y="{TOP}" width="1920" height="{END-TOP}" fill="{STRIP}"/><rect x="{RIGHT+6}" y="{TOP+26}" width="2" height="{END-TOP-52}" fill="#8fb0c0"/><rect y="{END}" width="1920" height="{1080-END}" fill="{LOW}"/></g>''').save('strip.png')
# flat icons, a little low in their square: that puts them in the middle of the strip
for f in ('inputs', 'store', 'skins'):
    i = Image.open(f'source/{f}.png').convert('RGBA').resize((176, 176), Image.LANCZOS); o = Image.new('RGBA', (200, 200)); o.paste(i, (12, 32)); o.save(f + '.png')
teeth = ''.join(f'<rect x="92" y="78" width="16" height="16" rx="3" transform="rotate({a} 100 120)"/>' for a in range(0, 360, 45))
svg(200, 200, f'<g fill="#fff">{teeth}</g><circle cx="100" cy="120" r="27" fill="none" stroke="#fff" stroke-width="9"/><circle cx="100" cy="120" r="9" fill="#fff"/>').save('settings.png')

json.dump({'name': 'Smasnug', 'version': '1.4', 'background': {'color': LOW}, 'effects': {'smooth': True}, 'animations': {'move': 'smooth', 'moveSpeed': 1.6, 'background': 'fade'},
  'clock': {'x': 1860, 'y': 56, 'size': 42, 'weight': 500, 'color': '#ffffff', 'align': 'right', 'shadow': '#00000080'},
  'decorations': [{'image': 'strip.png', 'x': 0, 'y': FADE, 'width': 1920}],
  'apps': {'layout': 'grid', 'columns': 12, 'x': RIGHT + 26, 'y': TOP + 21, 'width': 110, 'shape': 1, 'gap': 10, 'rowGap': 60, 'selected': {'grow': 1.39, 'shadow': .5}, 'name': {'show': 'never'}},
  'shelf': {'title': {'x': 60, 'y': 737, 'size': 34, 'weight': 500, 'color': '#ffffff'}, 'width': 1400,
            'posters': {'x': 60, 'bottom': 850, 'height': 300, 'gap': 10, 'headingSize': 28, 'color': '#ffffff', 'selected': {'grow': 1.06, 'border': '#ffffff', 'borderWidth': 4}}},
  'settingsButton': {'x': LEFT, 'y': TOP + 18, 'size': CELL, 'gap': 0, 'corner': 0, 'color': '#dfe9ec', 'background': STRIP, 'selected': {'background': '#2f7fa8'}, 'names': {'size': 21, 'color': '#ffffff'},
    'buttons': [{'does': 'settings', 'image': 'settings.png'}, {'does': 'inputs', 'image': 'inputs.png'}, {'does': 'store', 'image': 'store.png'}, {'does': 'skins', 'image': 'skins.png'}]},
  'menu': {'x': 60, 'y': 180, 'width': 820, 'rowHeight': 78, 'size': 34, 'color': '#e6eef0', 'background': '#112f42f2', 'title': {'x': 78, 'y': 80, 'size': 50, 'weight': 500, 'color': '#ffffff'},
           'preview': {'x': 1000, 'y': 330, 'width': 820, 'border': '#ffffff', 'borderWidth': 3}, 'selected': {'color': '#112f42', 'background': '#ffffff'}},
  'options': {'x': 1260, 'y': 200, 'width': 600, 'background': '#11405af5'},
  # the control center: a bar along the right side, one line for each thing
  'controlCenter': {'x': 1330, 'y': 0, 'width': 590, 'height': 1080, 'background': STRIP, 'backgroundEnd': LOW, 'dim': .35, 'open': 'slide',
    'clock': {'x': 1380, 'y': 64, 'size': 72, 'weight': 500, 'color': '#ffffff'}, 'date': {'x': 1382, 'y': 156, 'size': 28, 'color': '#b9cbd3'},
    'buttons': {'columns': 1, 'x': 1350, 'y': 232, 'width': 550, 'height': 82, 'gap': 4, 'size': 29, 'weight': 500, 'color': '#e6eef0', 'iconSize': 36, 'iconX': 24, 'textX': 84, 'selected': {'color': '#112f42', 'background': '#ffffff'}},
    'note': {'y': 946, 'size': 26}},
  'credits': {'Creator': 'hertn', 'Icons': 'hertn'}}, open('skin.json', 'w'), indent=2)
