#!/usr/bin/env python3
"""Check pixel dimensions, brightness and edge detail; not a face/landmark detector."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageFilter, ImageStat


def quality(path):
    with Image.open(path) as img:
        img=img.convert('L')
        width,height=img.size
        img.thumbnail((800,800))
        st=ImageStat.Stat(img)
        mean=round(st.mean[0],2);contrast=round(st.stddev[0],2)
        edge=ImageStat.Stat(img.filter(ImageFilter.FIND_EDGES))
        edge_contrast=round(edge.stddev[0],2)
        warnings=[]
        if min(width,height)<700:warnings.append('image resolution may be insufficient for precise annotations')
        if mean<55:warnings.append('image is dark; request even lighting if landmarks are unclear')
        if mean>220:warnings.append('image is very bright; possible clipping')
        if contrast<26:warnings.append('low luminance contrast may conceal hairline/hair detail')
        if edge_contrast<15:warnings.append('low edge-detail score; may be blurred or have little texture')
        return dict(width_px=width,height_px=height,brightness_mean=mean,contrast_std=contrast,
                    edge_detail_proxy=edge_contrast,heuristic_warnings=warnings,
                    caveat='Pixel quality hints only; this is NOT pose detection, face detection, scalp segmentation or calibrated blur measurement.')


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--image',required=True);p.add_argument('--output');a=p.parse_args()
    result=quality(a.image);s=json.dumps(result,indent=2)
    if a.output:Path(a.output).write_text(s+'\n',encoding='utf-8')
    else:print(s)
if __name__=='__main__':main()
