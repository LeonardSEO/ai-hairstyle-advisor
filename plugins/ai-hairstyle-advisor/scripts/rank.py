#!/usr/bin/env python3
"""Conservative length-gated stylistic candidate ranking (experimental weights)."""
import argparse
import json
import math
from pathlib import Path

from intake import assess as assess_photo_manifest

WEIGHTS={'geometry':.30,'hairline':.25,'texture_effort':.20,'skull':.15,'transition':.10}
EFFORT={'low':0,'medium':1,'high':2}
REGIONS=('front','top','temples','sides','crown','back','nape')

def clamp(x,lo=0.,hi=1.):return max(lo,min(hi,x))

def _minval(raw):
    if isinstance(raw,(float,int)) and not isinstance(raw,bool): v=float(raw)
    elif isinstance(raw,dict) and 'min' in raw:
        v=float(raw['min'])
        if 'max' in raw and (not math.isfinite(float(raw['max'])) or float(raw['max'])<v):
            raise ValueError('invalid dry length range: max must be >= min')
    else:return None
    if not math.isfinite(v) or v<0: raise ValueError('invalid dry length lower bound')
    return v

def feasibility(requirements, available):
    deficits={}; unknown=[]; sufficient={}
    for region, required in requirements.items():
        if region not in REGIONS: raise ValueError('unknown scalp region '+region)
        current=_minval(available.get(region))
        if current is None:unknown.append(region)
        elif current+1e-9<float(required): deficits[region]=round(float(required)-current,2)
        else:sufficient[region]={'available_min_cm':current,'required_cm':float(required)}
    status='grow_out' if deficits else ('indeterminate' if unknown else 'direct')
    return dict(status=status,deficits_cm=deficits,unknown_regions=unknown,verified_regions=sufficient)

def add_variant(style, spec, variant_id):
    s=json.loads(json.dumps(style))
    if spec:
        for r,v in spec['requirements_add_cm'].items():
            s['min_length_cm'][r]=round(s['min_length_cm'].get(r,0)+v,2)
        for key,adj in (('height','height_adjust'),('side_volume_each','side_volume_adjust'),('fringe_cover','fringe_adjust')):
            s['silhouette'][key]=max(0,s['silhouette'][key]+spec[adj])
        s['hairline_exposure']=clamp(s['hairline_exposure']+spec['exposure_adjust'])
        s['skull_exposure']=clamp(s['skull_exposure']+spec['skull_exposure_adjust'])
    s['variant']=variant_id or 'standard'
    s['display_name']=s['name']+((' ('+spec['label']+')') if spec else '')
    return s

def _score(style, profile):
    geom=profile['geometry']; hair=profile['hair']; skull=profile.get('skull',{}); prefs=profile.get('preferences',{})
    ratio=float(geom['face_length_to_cheek_width'])
    if not (0.6<ratio<3.0):raise ValueError('implausible face length-to-width ratio')
    target=float(prefs.get('target_visual_ratio',1.35))
    if not (0.6<target<3):raise ValueError('invalid target_visual_ratio')
    h=style['silhouette']; visual=(ratio+h['height']-h['fringe_cover'])/(1+2*h['side_volume_each'])
    aspect=clamp(1-abs(visual-target)/.65)
    t=geom.get('temple_to_cheek_width'); j=geom.get('jaw_to_cheek_width')
    width=clamp(1-abs(float(t)+2*h['side_volume_each']-float(j))/.65) if t is not None and j is not None else .65
    geometry=.76*aspect+.24*width
    recess=clamp(float(hair.get('hairline_recession',0)))
    hide=clamp(float(prefs.get('hide_hairline',0)))
    hairline=clamp(1-1.2*recess*hide*style['hairline_exposure'])
    tex=hair.get('texture','unknown')
    texture_score=1 if tex in style.get('preferred_textures',[]) else (.7 if tex=='unknown' else .55)
    effort=EFFORT.get(prefs.get('styling_effort','medium'),1)
    effort_score=1 if EFFORT[style['styling_effort']]<=effort else (.75 if EFFORT[style['styling_effort']]-effort==1 else .45)
    texture_effort=.7*texture_score+.3*effort_score
    flat=clamp(float(skull.get('flat_back',0)))
    prominent=clamp(float(skull.get('prominent_occiput',0)))
    skull_score=clamp(1-(.5*flat+.5*prominent)*style['skull_exposure'])
    transition=1 if prefs.get('currently_style_id')==style['id'] else .9
    components={'geometry':geometry,'hairline':hairline,'texture_effort':texture_effort,'skull':skull_score,'transition':transition}
    score=round(100*sum(WEIGHTS[k]*v for k,v in components.items()),1)
    return score,{k:round(v,3) for k,v in components.items()},round(visual,3)

def rank(profile,catalog,variants=None):
    if variants is None:variants={'variants':{}}
    hair=profile.get('hair',{}); available=hair.get('dry_available_cm',{})
    allowed=profile.get('catalog','men')
    if allowed not in ('men','women','all'):raise ValueError('catalog must be men/women/all')
    if 'face_length_to_cheek_width' not in profile.get('geometry',{}):
        raise ValueError('face_length_to_cheek_width missing; request better frontal/hairline photo')
    if not isinstance(available,dict):raise ValueError('dry_available_cm must be an object')
    full=profile.get('review_complete') is True
    blockers=[]
    if not full: blockers.append('full photographic review not confirmed')
    if not isinstance(profile.get('photo_manifest'),dict):
        blockers.append('photo evidence manifest absent; inspect actual user photographs')
    else:
        manifest_result=assess_photo_manifest(profile['photo_manifest'])
        if not manifest_result['ready_for_full_review']:
            blockers.append('photo intake incomplete: '+', '.join(r.get('view',r.get('field','unknown')) for r in manifest_result['missing_requests']))
    if hair.get('hairline_visibility') not in ('observed','user_measured'):
        blockers.append('hairline not reliably visible/verified')
    if profile.get('skull',{}).get('observed') is not True:
        blockers.append('rear/side skull contour not reliably observed')
    if hair.get('texture','unknown')=='unknown':blockers.append('hair texture not assessed')
    if hair.get('dry_length_source') not in ('user_measured','ruler_calibrated','reference_scale_calibrated'):
        blockers.append('absolute dry lengths not user-measured or scale-calibrated')
    direct=[];future=[];indeterminate=[]
    for base in catalog['styles']:
        if allowed!='all' and base['audience']!=allowed:continue
        for variant in [None]+base.get('allowed_variants',[]):
            spec=variants.get('variants',{}).get(variant) if variant else None
            if variant and spec is None:raise ValueError('unknown variant '+variant)
            style=add_variant(base,spec,variant)
            f=feasibility(style['min_length_cm'],available)
            item={'id':style['id'],'name':style['display_name'],'variant':style['variant'],
                  'audience':style['audience'],'silhouette_group':style['silhouette_group'],'length_gate':f,'min_length_cm':style['min_length_cm'],
                  'barber_brief':style['barber_brief'],'style_notes':style['notes']}
            if f['status']=='direct':
                item['barber_length_windows_cm']={r:{'minimum_for_style':float(req),'maximum_safe_without_growing':_minval(available[r])} for r,req in style['min_length_cm'].items()}
                item['barber_length_note']='Each window is a conservative cuttable range, not an exact guard number or final styling target.'
            if f['status']=='direct':
                score,components,vis=_score(style,profile)
                item.update(experimental_score=score,components=components,experimental_visual_ratio=vis)
                direct.append(item)
            elif f['status']=='grow_out':future.append(item)
            else:indeterminate.append(item)
    direct.sort(key=lambda x:(-x['experimental_score'],x['name']))
    # A family cannot take multiple top-3 spots; variant comparison takes highest scoring variant.
    best_per_family=[];seen=set()
    for item in direct:
        if item['silhouette_group'] not in seen:best_per_family.append(item);seen.add(item['silhouette_group'])
    state='final' if not blockers else 'needs_more_evidence'
    result={'status':state,'blockers':blockers,'analysis':{'face_shape':profile.get('face_shape_description','not reliably classified'), 'face_length_to_cheek_width':profile['geometry'].get('face_length_to_cheek_width'), 'temple_to_cheek_width':profile['geometry'].get('temple_to_cheek_width'), 'jaw_to_cheek_width':profile['geometry'].get('jaw_to_cheek_width'), 'facial_thirds':profile['geometry'].get('facial_thirds'), 'hairline':hair.get('hairline_description','not described'), 'texture':hair.get('texture','unknown'), 'dry_length_basis':'verified conservative natural dry cm'},'method':'prototype 30/25/20/15/10 weighting; not validated attractiveness prediction',
            'score_weights':WEIGHTS,'user_goal':profile.get('preferences',{}).get('goal','balance'),
            'total_direct_variants':len(direct),'total_grow_out_variants':len(future),
            'top3':best_per_family[:3] if state=='final' else [],
            'provisional_top3':best_per_family[:3] if state!='final' else [],
            'direct_families':best_per_family,
            'grow_out':sorted(future,key=lambda x:(-max(x['length_gate']['deficits_cm'].values() or [0]),x['name'])),
            'indeterminate':indeterminate,
            'warnings':['All centimeter lengths must originate from real user measurements or conservatively verified dry-length ranges.',
                        'Scores are provisional editorial rules, not probabilities or objectively proven attractiveness.']}
    if state=='final' and len(result['top3'])>=2:
        gap=result['top3'][0]['experimental_score']-result['top3'][1]['experimental_score']
        if gap<5:result['warnings'].append('Top recommendations are near-tied; order may change under small model/input adjustments.')
    if len(best_per_family)<3:result['warnings'].append('Fewer than three distinct directly feasible cuts were found; do not pad the top three.')
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--input',required=True);p.add_argument('--catalog',default=str(Path(__file__).resolve().parent.parent/'data/styles.json'))
    p.add_argument('--variants',default=str(Path(__file__).resolve().parent.parent/'data/variants.json'));p.add_argument('--output');a=p.parse_args()
    profile=json.loads(Path(a.input).read_text(encoding='utf-8'));catalog=json.loads(Path(a.catalog).read_text(encoding='utf-8'))
    variants=json.loads(Path(a.variants).read_text(encoding='utf-8'))
    result=rank(profile,catalog,variants)
    s=json.dumps(result,ensure_ascii=False,indent=2)
    if a.output:Path(a.output).write_text(s+'\n',encoding='utf-8')
    else:print(s)
if __name__=='__main__':main()
