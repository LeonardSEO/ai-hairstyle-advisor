#!/usr/bin/env python3
"""Adaptive photo-manifest gap analysis; DOES NOT inspect image bytes."""
import argparse
import json
from pathlib import Path

PHOTO_REQUESTS={
 'front':'Send a neutral straight-on front photo with full forehead, ears and chin visible.',
 'left':'Send a true left side-profile photo at head height.',
 'right':'Send a true right side-profile photo at head height.',
 'back':'Send a photo directly behind your head showing the entire back and neckline.',
 'crown':'Send a photo from above showing the crown and natural hair growth pattern.',
 'hairline':'Send an additional straight-on photo holding your hair back so the full front hairline and both temple corners are visible.',
}

def assess(data):
    photos=data.get('photos',[])
    if not isinstance(photos,list): raise ValueError('photos must be a list')
    observed=data.get('observations',{})
    good={p.get('view'):p for p in photos if isinstance(p,dict) and p.get('usable') is True}
    requests=[]
    for view in ('front','left','right','back','crown'):
        if view not in good: requests.append({'type':'photo','view':view,'request':PHOTO_REQUESTS[view]})
    if not (('front' in good and good['front'].get('hairline_visible') is True) or
            ('hairline' in good and good['hairline'].get('hairline_visible') is True)):
        requests.append({'type':'photo','view':'hairline','request':PHOTO_REQUESTS['hairline']})
    if observed.get('lengths_known') is not True:
        requests.append({'type':'measurement','field':'dry_lengths','request':'Please provide conservative natural DRY hair lengths by region (front, top, sides, crown and back), or send a clear ruler-in-frame photo; include minimum observed lengths rather than optimistic guesses.'})
    if observed.get('current_styling_known') is not True:
        requests.append({'type':'question','field':'current_styling','request':'How do you normally style your hair, and do you use styling products?'})
    if observed.get('texture_known') is not True:
        requests.append({'type':'photo','field':'natural_texture','request':'Send one dry unstyled hair photo so the natural texture is visible.'})
    if observed.get('back_contour_known') is not True and 'back' in good:
        requests.append({'type':'observation','field':'back_contour','request':'Rear contour is still obscured: take a rear photo in even lighting or mark occipital shape unknown.'})
    # Hairline self-classification is OPTIONAL once hairline can be visually observed.
    if observed.get('hairline_known') is not True and any(r.get('view')=='hairline' for r in requests):
        pass  # already requested the actual photo; avoid redundant question
    elif observed.get('hairline_known') is not True:
        requests.append({'type':'observation','field':'hairline','request':'Inspect the visible hairline and both temples; if still ambiguous ask only for a closer exposed hairline image.'})
    return {'ready_for_full_review':len(requests)==0,'missing_requests':requests,
      'missing_photo_views':[r['view'] for r in requests if r.get('type')=='photo' and 'view' in r],
      'accepted_photo_views':sorted(good.keys()),
      'note':'Photo quality and visibility must be assessed by a vision model or human first; this script reads annotations only.'}


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--input',required=True); p.add_argument('--output'); a=p.parse_args()
    result=assess(json.loads(Path(a.input).read_text(encoding='utf-8')))
    s=json.dumps(result,indent=2,ensure_ascii=False)
    if a.output:Path(a.output).write_text(s+'\n',encoding='utf-8')
    else:print(s)
if __name__=='__main__':main()
