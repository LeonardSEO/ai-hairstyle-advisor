# Measurement contract and scripts

## Why annotations are necessary
The bundle does NOT implement a camera model, face landmark neural network or automatic scalp segmentation. The host vision model or human annotator must examine the photo and provide coordinates and visibility. Python scripts do deterministic computation on those **real** observations. Never invent landmarks, sizes or photos to run scripts. A straight-on 2D view provides approximate *projected ratios*, not true 3D anatomical measurements.

## `geometry.py` input
JSON object with `{ "image": {"width":1200,"height":1600,"view":"front","frontal":true,"calibrated_cm_per_pixel":null}, "landmarks": {...}, "visibility":{"hairline":true,...}, "coordinate_uncertainty_px": 4 }`. Landmarks are `[x,y]` points named `hairline`, `brow`, `nose_base`, `chin`, `cheek_left`, `cheek_right`, `temple_left`, `temple_right`, `jaw_left`, `jaw_right`. Coordinates refer to the **same image**. Optional `earlobe` only for locating a ruler, not self-calibrating. Missing/occluded points are omitted or `null`. Checks: frontal, nonzero width, correct vertical order, plausible in-image coordinates, hairline must be visible to infer upper third. This script does not diagnose head shape from one ratio.

CLI:
```
python scripts/geometry.py --input examples/landmarks_example.json --output measurements.json
python scripts/photo_quality.py --image path/source.png --output path/photo_quality.json
python scripts/overlay_landmarks.py --image path/source.png --landmarks path/landmarks.json --output path/landmarks_overlay.png
python scripts/intake.py --input examples/manifest_example.json --output intake.json
python scripts/rank.py --input examples/profile_example.json --catalog data/styles.json --output ranking.json
python scripts/image_brief.py --input ranking.json --output brief.txt
python -m unittest discover -s tests -v
```

## `intake.py` input
`{"photos":[{"view":"front","usable":true,"hairline_visible":false,...}],"observations":{"hairline_known":false,"lengths_known":false,"current_styling_known":true,"texture_known":true,"back_contour_known":false}}`.
Views: `front`, `left`, `right`, `back`, `crown`, `hairline`. `hairline` may be satisfied by visible front. The output lists specific missing requests and a `ready_for_full_review` flag. This is a photo manifest with human/vision annotations, not image recognition.

## `rank.py` profile input
`{"catalog":"men", "geometry":{"face_length_to_cheek_width":1.42,"temple_to_cheek_width":0.94,"jaw_to_cheek_width":0.83,"facial_thirds":{"upper":0.34,"middle":0.33,"lower":0.33}},"hair":{"dry_available_cm":{"top":{"min":6,"max":8},"front":{"min":6,"max":8},"sides":{"min":1,"max":2},"temples":{"min":1,"max":2},"crown":{"min":5,"max":7},"back":{"min":1,"max":2},"nape":{"min":0.5,"max":1}},"texture":"straight","density":"medium","hairline_recession":0.2,"hairline_visibility":"observed","growth_pattern":"normal"},"skull":{"flat_back":0.2,"prominent_occiput":0.1,"observed":true},"preferences":{"goal":"balance","hide_hairline":0.5,"styling_effort":"medium"}}`.
Minimum length intervals use dry usable lengths, **not** ratios from an uncalibrated image. Mandatory regions depend on each candidate; unknowns are indeterminate, not feasible. Set `review_complete` true only after photographic intake; false or omitted allows a technical demonstration but `rank.py` marks recommendation status `provisional`.

## Error and uncertainty treatment
Geometry uses a simple conservative pixel perturbation estimate, not a statistical confidence interval. It may return `ratio_range` intervals; state they are measurement sensitivity bounds. No claim of 95% confidence without calibrated data. Require quality inspection and ensure front view is really frontal before calculating.
