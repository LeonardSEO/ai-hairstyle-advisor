# Image generation after ranking

## Mandatory order
Only begin after usable photos, complete photo intake, conservative regional dry-length constraints and final ranking. Invoke the *host's available image generation tool* when present and when using genuinely user-provided face photos. Tool availability is determined at runtime, not assumed. Scripts here generate a prompt, not an image or API call. Never run web searches for some different person's photo to stand in for the user.

## Visual deliverable
A single polished editorial comparison graphic with four columns where practical: identity-reference inset (optional) + three equal-size haircuts, consistent camera angle, same adult subject and same lighting. Beside or below panels, a legible small analysis strip: likely face shape (may be mixed), projected face L/W ratio, facial thirds if visible, hairline observation, major hair texture/length constraints, hairstyle name and 1-3 score values explicitly labelled "experimental". If text rendering by image model is imperfect, place the exact written analysis adjacent in normal conversation or programmatically overlay text separately; do not pretend tiny illegible AI letters are accurate measurements.

## Identity/physics constraints
Preserve genuine facial identity, structure, eyes, nose, ears, skin, proportions and apparent age. Change only haircut and permissible hairstyle grooming. Maintain actual hairline including recessions, density and curl type. Require each hairstyle to be shorter or equal in every scalp region than the user's current **dry** usable hair length; do not add extensions, hair transplants, filler, false hairlines, wigs or length at nape/back. Avoid retouching facial features or slimming the jaw. Label "Artist's visualization - not a guaranteed salon outcome."

## Quality verification
Cross-check three ranked style names, left-to-right order, front/top/temple/back length requirements, hairline fidelity, face shape notes and numbers. If image violates length/identity constraints, regenerate or explain limitation. The illustrative image cannot prove that a hairstyle is objectively preferable.

## Prompt generator
`python scripts/image_brief.py --input ranking.json --output visualization_prompt.txt` produces a ready-to-use prompt. The host model must attach the actual user's portrait images to its image-generation call; text-only scripts cannot attach pictures or automatically identify subjects.
