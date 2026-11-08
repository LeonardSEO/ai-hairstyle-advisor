#!/usr/bin/env python3
"""Create a prompt for a host image tool; never calls image generation itself."""
import argparse
import json
from pathlib import Path

def make_brief(result):
    if result.get('status') != 'final' or not result.get('top3'):
        raise ValueError('final vetted ranking is required before image generation')
    chosen=result['top3']
    analysis=result.get('analysis',{})
    summary='Known analysis labels (do NOT invent missing values): face shape '+str(analysis.get('face_shape','unclassified'))+'; projected face length/cheek width '+str(analysis.get('face_length_to_cheek_width','unknown'))+'; temple/cheek '+str(analysis.get('temple_to_cheek_width','unknown'))+'; jaw/cheek '+str(analysis.get('jaw_to_cheek_width','unknown'))+'; facial thirds '+str(analysis.get('facial_thirds','unknown'))+'; hairline '+str(analysis.get('hairline','unknown'))+'; texture '+str(analysis.get('texture','unknown'))+'.'
    panels=[]
    for i,item in enumerate(chosen,1):
        req=', '.join(f'{k} at least {v:g} cm' for k,v in item['min_length_cm'].items())
        panels.append(f'Panel {i}: {item["name"]}; preserve original dry hair length ceiling in every region. Haircut minimum-length check passed. Approximate requirements: {req}. Model score: {item["experimental_score"]}/100 (prototype heuristic). Barber description: {item["barber_brief"]}')
    return '\n'.join([
        'Use the actual consenting user portrait photographs attached to the current conversation as identity references. Do not invent a new face or use fictional test images.',
        'Create ONE clean photorealistic same-person three-panel hairstyle comparison, matched front-three-quarter angle, expression, lighting and image scale; realistic professional barbershop editorial aesthetic.',
        'Only haircuts change: keep facial structure, hairline recessions, visible scalp density, apparent age, skin, ears, jaw, nose and eyes identical. NO wig, extensions, new hair, false hairline, fabricated extra length or face beautification.',
        'Hair in every scalp region may be shortened but NEVER longer than the person currently has. Use user-provided photos to maintain texture and natural growth patterns; back/nape length physically consistent.',
        *panels,
        'Provide adjacent legible infographic-style analysis strip with exactly these known values; mark unknown as unknown: '+summary,
        'Add footer: "Illustrative AI visualization. Not a guaranteed haircut outcome. Scores are experimental, not attractiveness probabilities."',
        'If an image model cannot print accurate numbers/text, generate only portraits and put the analysis as separate human-readable companion text.'
    ])

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--input',required=True);p.add_argument('--output');a=p.parse_args()
    result=json.loads(Path(a.input).read_text(encoding='utf-8'));s=make_brief(result)
    if a.output:Path(a.output).write_text(s+'\n',encoding='utf-8')
    else:print(s)
if __name__=='__main__':main()
