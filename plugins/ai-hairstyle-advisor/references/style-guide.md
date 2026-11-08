# Hairstyle catalog interpretation

The machine catalog is `data/styles.json`, with 20 curated male styles and 10 female styles, each with minimum **dry usable lengths** by scalp region, silhouette transforms and image-generation details. Source document `assets/AI_Hairstyle_Advisor_Onderzoeksrapport.pdf` contains the prior narrative. These 2025-2026 names represent a broad set of contemporary barber options, NOT a globally verified top-20 sales ranking. Distinct fade placements (`data/variants.json`) are variants within the hairstyle family; never confuse a fade technique with an entire cut.

## Men's twenty
1 Low taper textured top; 2 Textured crop; 3 Modern buzz; 4 French crop; 5 Curtains; 6 Soft mullet; 7 Korean two-block; 8 Soft wolf cut; 9 Textured quiff; 10 Ivy League/side part; 11 Crew cut; 12 Caesar; 13 Messy textured fringe; 14 Curly burst fade; 15 Slick back; 16 Short back and sides; 17 Bro flow; 18 Edgar/blunt fringe; 19 Pompadour; 20 Korean comma hair.

## Women's ten
Pixie, bixie, blunt bob, lob, curtain bangs, full fringe, butterfly cut, shag/wolf, long layers and curly bob. This is not a set of exhaustive gender-limited choices; all cuts can be evaluated for any consenting adult and catalog choice reflects styling intent.

## Region meanings and lengths
`top`=upper mid-scalp, `front`=forelock, `temples`=lateral frontal hairline, `sides`=parietal/ear region, `crown`=vertex, `back`=occipital hair, `nape`=lower rear hairline. Requirements specify MINIMUM lengths needed for a representative cut, NOT target trim lengths. Values are editorial approximate heuristics and must be adjusted for curl pattern, cut variants and hair growth direction. Do not treat these numbers as hairdressing standards.

## Variant modeling
A `variant` modifies height, side-volume and fringe visibility and may add minimum regional lengths. Low taper generally preserves more side hair than high skin fade, while high skin fade may expose more skull. A variant never decreases a hairstyle's own minimum requirement unless an explicitly validated alternative haircut is defined. Keep every candidate's requested styling details in the top-three response: top length, front length, fade height, occipital handling, styling product and natural part.
