#!/usr/bin/env python3
"""Geometry from manually/vision-annotated 2D frontal landmarks (not photo recognition)."""
import argparse
import json
import math
from pathlib import Path


def _point(v, width, height):
    if not isinstance(v, (list, tuple)) or len(v) != 2:
        raise ValueError('landmark must be [x,y]')
    x, y = map(float, v)
    if not all(math.isfinite(q) for q in (x, y)) or not (0 <= x <= width and 0 <= y <= height):
        raise ValueError('landmark outside image or nonfinite')
    return x, y


def _ratio_bound(n, d, sigma):
    # Conservative independent 2D coordinate perturbation, not statistical CI.
    sn, sd = 2 * sigma, 2 * sigma
    if d <= sd:
        return None
    return [round(max(0.0, n-sn)/(d+sd), 4), round((n+sn)/(d-sd), 4)]


def analyze(data):
    image = data.get('image', {})
    width, height = float(image.get('width', 0)), float(image.get('height', 0))
    if width <= 0 or height <= 0:
        raise ValueError('positive image width/height are required')
    if image.get('view') != 'front' or image.get('frontal') is not True:
        raise ValueError('front image verified frontal is required')
    lm = {k: _point(v, width, height) for k, v in data.get('landmarks', {}).items() if v is not None}
    sigma = float(data.get('coordinate_uncertainty_px', 4))
    if not 0 <= sigma <= min(width, height) / 10:
        raise ValueError('coordinate_uncertainty_px must be nonnegative and plausible')
    visible_hairline = bool(data.get('visibility', {}).get('hairline', False))
    def ydiff(a, b):
        return lm[b][1] - lm[a][1] if a in lm and b in lm else None
    def xdiff(a, b):
        return abs(lm[b][0] - lm[a][0]) if a in lm and b in lm else None
    cheek = xdiff('cheek_left', 'cheek_right')
    temple = xdiff('temple_left', 'temple_right')
    jaw = xdiff('jaw_left', 'jaw_right')
    if cheek is None or cheek <= 4 * sigma:
        raise ValueError('reliable left/right cheek landmarks required')
    U = ydiff('hairline', 'brow') if visible_hairline else None
    M = ydiff('brow', 'nose_base')
    D = ydiff('nose_base', 'chin')
    full = ydiff('hairline','chin') if visible_hairline else None
    if any(v is not None and v <= 0 for v in (U, M, D, full)):
        raise ValueError('vertical landmark order is inconsistent')
    out = {'unit':'projected pixel ratios only','status':'partial' if U is None else 'measured_2d',
       'coordinate_uncertainty_px':sigma,'ratios':{},'ratio_sensitivity_bounds':{},'warnings':[],
       'physical_ear_chin_cm':None,'john_frieda_short_hair_heuristic':None}
    if full is not None:
        out['ratios']['face_length_to_cheek_width'] = round(full/cheek,4)
        out['ratio_sensitivity_bounds']['face_length_to_cheek_width']=_ratio_bound(full,cheek,sigma)
    else:
        out['warnings'].append('hairline hidden/missing: full face length and upper third unavailable')
    for k, v in (('temple_to_cheek_width', temple),('jaw_to_cheek_width', jaw)):
        if v is not None:
            out['ratios'][k] = round(v/cheek,4)
            out['ratio_sensitivity_bounds'][k] = _ratio_bound(v,cheek,sigma)
    if all(v is not None for v in (U,M,D)):
        tot = U+M+D
        out['facial_thirds'] = {k:round(v/tot,4) for k,v in (('upper',U),('middle',M),('lower',D))}
        out['facial_thirds_error'] = round((abs(U-M)+abs(M-D)+abs(D-U))/(2*tot),4)
        out['suggested_fringe_cover_px_experimental'] = round(max(0,U-(M+D)/2),2)
    elif M is not None and D is not None:
        out['mid_lower_ratio'] = round(M/D,4)
    if cheek is not None and 'cheek_left' in lm and 'cheek_right' in lm and 'chin' in lm:
        midx = lm['chin'][0]
        left_dist=abs(midx-lm['cheek_left'][0]); right_dist=abs(lm['cheek_right'][0]-midx)
        out['projected_cheek_asymmetry'] = round(abs(left_dist-right_dist)/cheek,4)
        out['warnings'].append('apparent 2D symmetry is highly sensitive to pose and camera perspective')
    physical=data.get('physical_ear_chin_cm')
    if physical is not None:
        physical=float(physical)
        if not 0 < physical < 20:
            raise ValueError('implausible physical_ear_chin_cm')
        out['physical_ear_chin_cm']=physical
        out['john_frieda_short_hair_heuristic']='short-side' if physical<5.715 else ('long-side' if physical>5.715 else 'boundary')
        out['warnings'].append('2.25-inch rule is a nonvalidated styling heuristic, not a buzzcut test')
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',required=True); p.add_argument('--output')
    a=p.parse_args()
    result=analyze(json.loads(Path(a.input).read_text(encoding='utf-8')))
    s=json.dumps(result,ensure_ascii=False,indent=2)
    if a.output: Path(a.output).write_text(s+'\n',encoding='utf-8')
    else: print(s)

if __name__=='__main__': main()
