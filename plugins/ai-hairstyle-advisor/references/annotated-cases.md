# Annotated fictional cases / acceptance checks

All examples are invented numeric data for deterministic tests, NOT real portrait measurements, grounded popularity statistics or demonstrated aesthetic outcomes. Use fixtures under `examples/` for reproducible commands; do not generate a personal image from a fixture.

## Case A: high upper third, front hair 6 cm
Evidence: frontal and all relevant views, visible hairline, dry usable forelock 6-8 cm, top 6-8 cm, side 1-2 cm. Aspect ratio 1.42. Expected process: evaluate crops, short cuts and transitions. Curtains, pompadour, wolf cut and most bob-length cuts requiring >8 cm must be labelled `grow_out` (not direct top three). An observed hairline must not become a Norwood diagnosis. Exact rank order can vary with preferences and is a model output, not a clinical ground truth.

## Case B: hair forward obscures temples
Photos: front usable but hairline invisible, left/right, back, crown already present. Intake script must request **only** an extra front shot with hair held back; do not demand the same five photos again. Do not compute upper facial third or recession from the hidden hairline.

## Case C: very short hair, requested curtains
Top 2.0-3.0 cm and front 2.0-3.0 cm. Curtains need at least 9 cm front: immediate haircut veto, irrespective of optical appearance. Short crop, buzz and crew may be technically feasible. List curtains only under "after growing it out".

## Case D: unknown back length
A candidate requiring back length must be `indeterminate` until the lower bound for that region is observed/measured. A style requiring no specific back length can remain length-feasible, but skull/occipital photographic intake still limits a final high-certainty recommendation.

## Case E: no physical 2.25 measurement
If only image pixel landmarks are supplied, R1 must appear unavailable. This must not crash geometry evaluation or be inferred in centimeters. The model can still perform other projected ratios.

## Case F: curly hair shrinkage
If stretched length 10 cm but dry natural wearable front length 5 cm, a 9 cm minimum dry front-length hairstyle fails immediate feasibility. Wet length must not replace dry usable length.

## Included image reference
The assets `synthetic_reference_base.png` and `synthetic_reference_annotated.png` illustrate before/after landmark annotation. They are a **drawn synthetic schematic**, not a photograph, an AI face detection result, or a validation example for a real person. Host vision should annotate real photos before geometry.py is run. `overlay_landmarks.py` can annotate a real image in the user's local workspace when they request a diagnostic overlay.
