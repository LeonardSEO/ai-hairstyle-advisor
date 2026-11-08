# External multimodal vision annotation protocol

## Boundary
The scripts in this skill do not detect landmarks or hairline directly from raw image pixels. Use the host's actual image-reading vision capability for semantically locating landmarks and visible hair characteristics. Make the host explicitly document each uncertain or occluded feature; uncertain eye/ear/neck/cheek boundaries must not receive fabricated precise coordinates. Optional pixel quality inspection is provided by `scripts/photo_quality.py`, which DOES NOT recognize face parts.

## Step A - inventory and visibility
For each real photo, output: actual view (`front`, `left`, `right`, `back`, `crown`, `hairline`, `unknown`); usability; crop (forehead/ears/chin/crown included); angle not frontal if noticeably yawed/tilted; whether hairline and both temple corners are exposed; whether crown/back contour are visible; whether hair is dry and natural; uncertainty/occlusion notes.

Do not guess current lengths in centimeters. A rough appearance-based range may aid a question, but physical centimeter values require a ruler measurement or scale in the same plane. Do not classify medical hair loss stage.

## Step B - semantic annotations
On the best near-frontal photo, provide only landmarks visible with reasonable confidence: `hairline` central anterior hairline; `brow` central glabella/brow line; `nose_base` subnasale; `chin` lowest visible point of chin; left/right cheekbone extrema at similar vertical level; left/right temporal forehead widths; left/right widest jaw corners. Coordinate system `(x,y)` from top-left of original image. If hair is in front of the hairline, **exclude** the hairline coordinate and flag `visibility.hairline=false`.

Example schema: `examples/landmarks_example.json`. The source photo pixel dimensions must match the coordinates. Use `scripts/overlay_landmarks.py` to inspect the overlay against the REAL image, correct annotation outliers, then `scripts/geometry.py`. Projected 2D ratios are approximate and cannot replace 3D craniofacial assessment.

## Step C - current-hair annotations
Assess current visible direction (forward/back/center/side), straight/wavy/curly/coily texture, whether crown swirl visible, approximate density *appearance*, shape of exposed hairline and temple corners, and head/ear contour. Distinguish observation from inference. If hairline is covered, ask only for a hair-pulled-back front image. Ask the user for natural dry length by region or a ruler photo; do not convert face-pixel proportion into hair centimeters without scale.

## Step D - profile creation
Create `rank.py` profile using observed or user-measured values and explicitly record status. `review_complete` may be true only when image evidence is sufficient; never set it true to suppress a request. If user cannot provide a required photo, provide a preliminary unranked description with limitations instead. Make no attractiveness or identity claims.
