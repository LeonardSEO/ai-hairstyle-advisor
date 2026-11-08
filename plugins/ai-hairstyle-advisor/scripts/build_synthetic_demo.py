#!/usr/bin/env python3
"""Create an obviously synthetic landmark diagram, not a photo of a person."""
import argparse
from PIL import Image,ImageDraw,ImageFont


def make_demo(width=1200,height=1600):
    im=Image.new('RGB',(width,height),'#f1f5f7')
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((70,70,1130,1530),radius=60,fill='#ffffff',outline='#ccd8dd',width=4)
    d.ellipse((330,300,870,1130),fill='#e5bb9c',outline='#c68a6a',width=5)
    d.polygon([(330,645),(350,880),(440,1010),(600,1095),(760,1010),(850,880),(870,645)],fill='#e5bb9c')
    d.pieslice((328,228,870,770),180,355,fill='#203e4d')
    d.ellipse((440,592,515,606),fill='#334451');d.ellipse((685,592,760,606),fill='#334451')
    d.arc((535,630,663,825),0,180,fill='#bc795d',width=6)
    d.arc((525,832,680,894),0,180,fill='#995c58',width=6)
    d.line((600,240,600,1015),fill='#3aa7a7',width=5)
    try:font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',42)
    except OSError:font=ImageFont.load_default()
    d.text((125,125),'SYNTHETIC ANNOTATION EXAMPLE',fill='#172d3a',font=font)
    d.text((180,1260),'Not a real portrait or measured person.',fill='#364e59',font=font)
    return im

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True);a=p.parse_args()
    make_demo().save(a.output)
if __name__=='__main__':main()
