#!/usr/bin/env python3
"""Overlay externally annotated landmarks on a source photo; no detection occurs."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def draw_overlay(image, annotation):
    photo=image.convert('RGB')
    w,h=photo.size
    meta=annotation.get('image',{})
    if (meta.get('width'),meta.get('height'))!=(w,h):
        raise ValueError('annotation dimensions must exactly match source image')
    layer=photo.copy(); draw=ImageDraw.Draw(layer)
    points={k:v for k,v in annotation.get('landmarks',{}).items() if v is not None}
    colors={'hairline':'#34c4b7','brow':'#34c4b7','nose_base':'#34c4b7','chin':'#34c4b7',
            'cheek_left':'#ffbb55','cheek_right':'#ffbb55','temple_left':'#ffbb55','temple_right':'#ffbb55',
            'jaw_left':'#ffbb55','jaw_right':'#ffbb55'}
    pairs=[('hairline','chin'),('cheek_left','cheek_right'),('temple_left','temple_right'),('jaw_left','jaw_right')]
    linew=max(2,w//350)
    for a,b in pairs:
        if a in points and b in points:
            draw.line([tuple(points[a]),tuple(points[b])],fill=colors[a],width=linew)
    try:font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',max(11,w//65))
    except OSError:font=ImageFont.load_default()
    for key,v in points.items():
        x,y=v
        rad=max(4,w//170)
        draw.ellipse((x-rad,y-rad,x+rad,y+rad),fill=colors.get(key,'#b9e6ef'),outline='#06131b',width=2)
        dx=10 if 'left' not in key else -(len(key)*11)
        draw.text((x+dx,y+9),key,font=font,fill='#06202c',stroke_width=2,stroke_fill='#ffffff')
    return layer

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--image',required=True);p.add_argument('--landmarks',required=True);p.add_argument('--output',required=True);a=p.parse_args()
    with Image.open(a.image) as source:
        annotated=json.loads(Path(a.landmarks).read_text(encoding='utf-8'))
        result=draw_overlay(source,annotated)
        result.save(a.output)
if __name__=='__main__':main()
