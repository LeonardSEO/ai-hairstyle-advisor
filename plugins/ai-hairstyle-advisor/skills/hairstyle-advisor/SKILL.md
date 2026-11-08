---
name: ai-hairstyle-advisor
description: Analyze user-supplied head and hair photos to recommend feasible men's or women's haircuts, with adaptive requests for missing photo angles, hairline exposure and length measurements, explainable facial proportion formulas, a barber-informed haircut catalog, conservative length constraints, a ranked top three, barber instructions, and optional realistic photo-based image generation. Use when someone asks which haircut suits their face, hairline, head shape, current hair, or asks for a haircut makeover or hairstyle simulation.
---

# AI Hairstyle Advisor

## Mission and evidence boundaries
Produce a personalized, photo-grounded, **immediately achievable** haircut top three. The skill does not diagnose health, divine centimeter measurements from uncalibrated images, identify people, or claim objective beauty predictions. The John Frieda 2.25-inch rule is a styling heuristic, not an objective buzzcut test. The score is an explicitly experimental decision aid, not a validated attractiveness score.

Read [references/evidence-and-formulas.md](../../references/evidence-and-formulas.md) before using formulas or presenting scientific claims. For style alternatives see [references/style-guide.md](../../references/style-guide.md), and for images see [references/image-generation.md](../../references/image-generation.md). The source research document is [assets/AI_Hairstyle_Advisor_Onderzoeksrapport.pdf](../../assets/AI_Hairstyle_Advisor_Onderzoeksrapport.pdf); its speculative thresholds do not override this skill's more conservative rules.

## Runtime capability check (Claude Chat, Cowork, Claude Code)
- In Claude Chat, Cowork, or Claude Code, inspect the tools actually available in this session. Never assume access to a local terminal, Python, a file system, or image generation merely because a skill describes them.
- If a shell/filesystem is available, use `python3` and the bundled deterministic scripts after image annotation. In Claude Chat without shell execution, calculate a limited transparent assessment in the conversation; do not claim the scripts ran or return false precision. If authoritative length evidence is missing, request it before ranking.
- Claude does not natively guarantee an image-generation tool in every surface. Only generate preview images if a working image tool exists and the user supplied their own photos for that task. Otherwise supply the fully specified visualization brief. No external photo uploads by default.
- Model-provided face landmarks are estimates, not detected ground truth. Scripts consume annotated data, not raw portraits.

## 1. Intake: vision first, ask only what is missing
1. Examine available user-provided photos with the vision capability. Do not infer identity or sensitive personal attributes. Assess views and visibility using [references/photo-protocol.md](../../references/photo-protocol.md) and [references/vision-annotation-prompts.md](../../references/vision-annotation-prompts.md). The optional `scripts/photo_quality.py` inspects pixel quality but not face features. Never claim the geometry scripts themselves detect landmarks from pixels.
2. Ask for front, left profile, right profile, back, crown/top and clearly exposed frontal hairline views, *adaptively*. The front photo can double as the hairline photo if visible. When fringe hides hairline, specifically request **a front photo with the hair pulled back**; do not repeat the entire intake. If skull shape or back length is unclear, ask for back or profile only. If crown is hidden, request top view only. Request only necessary missing evidence, in a small group.
3. The three intake fields are **hairline shape**, **current length by region**, and **how hair is currently styled**. Infer all three from photos where reliable; request clarification only for hidden/ambiguous data. For true centimeter lengths or the 2.25-inch physical rule request ruler measurement, a scale reference in the same plane, or conservative user-supplied intervals.
4. Keep a concise state: received views, visible/hidden features, confirmed lengths, open questions. Do not issue a final top three until vital evidence for geometry, hairline, length, texture and back/side design is sufficient. If evidence cannot be obtained, explicitly offer a *provisional* non-ranked explanation instead.
5. Use `python "${CLAUDE_PLUGIN_ROOT}/scripts/intake.py" --input /absolute/path/to/manifest.json --output /absolute/path/to/intake.json` on an annotated photo manifest to identify missing views and questions. Manifest must be created from genuine image inspection, not invented.

## 2. Measure conservatively
1. Annotate 2D landmarks only from a suitably frontal, unfiltered, well-lit image. See `references/measurement-contract.md` for exact landmarks and perspective constraints.
2. Run `python "${CLAUDE_PLUGIN_ROOT}/scripts/geometry.py" --input /absolute/path/to/landmarks.json --output /absolute/path/to/measurements.json` for ratios and diagnostics. Optionally render a visible check layer using `python "${CLAUDE_PLUGIN_ROOT}/scripts/overlay_landmarks.py" --image /absolute/path/to/photo.png --landmarks /absolute/path/to/landmarks.json --output /absolute/path/to/overlay.png` and verify landmark placement before ranking. Report **dimensionless** face ratios from photos, with uncertainty. Never label pixel coordinates as physical centimeters.
3. Carry optional, **externally measured** ear-to-chin distance; 5.715 cm is the 2.25-inch cut point. If no physical measurement, mark R1 "unavailable" instead of estimating from a selfie.
4. Annotate separately visible hairline, temple recession, density *appearance*, natural part, cowlicks, texture, crown, ear exposure and skull contour. Use "unobservable" for features covered by hair or camera angle. Do not infer a medical stage of hair loss.

## 3. Candidate generation and length gate
1. Load `../../data/styles.json`, with 20 men's core cuts and 10 women's core cuts. Multiple variations of each style may be evaluated using `../../data/variants.json`. See [references/style-guide.md](../../references/style-guide.md).
2. Apply the **hard length gate FIRST**. Cutting only subtracts length. For every relevant scalp region `r`, require `available_min_cm[r] >= required_cm[k][r]`; this uses the lower bound of the current length estimate, never a point guess or optimistic upper bound. If a value for a required region is unknown, mark the style `indeterminate` and ask for that measurement before final selection. Shrinkage in curly hair is handled through natural dry, usable length, not wet/stretched length.
3. Also respect technical constraints such as natural part, density, scalp exposure, curl pattern and visible crown, without treating an aesthetic preference as a medical diagnosis. Styles needing more hair are allowed only under separate "after growing it out" suggestions, never in the immediately achievable top three.
4. Run `python "${CLAUDE_PLUGIN_ROOT}/scripts/rank.py" --input /absolute/path/to/profile.json --catalog "${CLAUDE_PLUGIN_ROOT}/data/styles.json" --output /absolute/path/to/ranking.json`. This produces explicit `direct`, `grow_out` and `indeterminate` groups, evidence caveats and partial score components. The ranking is not a replacement for photographic assessment.

## 4. Select and report
1. Check [references/ranking-and-calibration.md](../../references/ranking-and-calibration.md). Use the score as a provisional comparative heuristic, not a percentage of predicted attractiveness.
2. Rank **three distinct, feasible** haircut variants; if fewer than three are feasible, honestly return fewer. A fade alone is a technique, not necessarily a distinct style; avoid presenting the same cut under three names.
3. For each: haircut name and variant, decision factors (face ratios, hairline, skull/back, texture, length gate), score and uncertainty, exact pragmatic barber instructions (top/front/sides/back/transition and styling), maintenance notes, and reasons alternatives were rejected. State any objectively measurable limitations separately from stylistic choices.
4. Never assert that strong jawlines, high foreheads, specific face shapes or hair-loss patterns objectively require correction. Default goal is proportional balance; allow user goals such as stronger angularity, minimal styling, concealment, or deliberate hairline exposure.
5. Use the output structure in [references/report-format.md](../../references/report-format.md) and examples in [references/annotated-cases.md](../../references/annotated-cases.md). Answer in the user's language.

## 5. Image generation as the final step
After the ranking is complete, read [references/image-generation.md](../../references/image-generation.md). When the user has provided usable personal photos and the Claude runtime exposes an actual image-generation or image-editing tool, **invoke that image-generation tool**, referencing the user's actual photos. Generate an accurate, same-person, three-panel top-three hairstyle comparison plus a legible adjacent analysis panel with face shape (qualified), ratios, hairline notes, scores and haircut names. Use only physically attainable lengths. Label the result an illustrative visualization, not a guaranteed haircut outcome. Do not alter identity-defining features. If an image tool is absent, give the finished image-generation brief generated by `python "${CLAUDE_PLUGIN_ROOT}/scripts/image_brief.py" --input /absolute/path/to/ranking.json`; do not pretend an image was generated. Never trigger image generation from a generic example fixture or a photograph that the user did not supply for the task.

## Safety, privacy, quality gates
- Never transmit user portraits to outside services without clear user intent/permission and an appropriate tool. Avoid keeping photos in the skill archive, logs, or example files.
- If a view is obstructed, ask a targeted photo request rather than manufacture a measurement. No precise centimeter estimates from uncalibrated single photos.
- Distinguish measured, inferred and unknown properties. Report photo quality and uncertainty.
- Do not promise exact identity preservation or exact cut results from generative models; inspect the generated comparison if possible and correct unrealistic extra length.
- Use the packaged tests and examples for regression: `cd "${CLAUDE_PLUGIN_ROOT}" && python -m unittest discover -s tests -v`.

## Resource index
- [Photo request protocol](../../references/photo-protocol.md)
- [Vision annotation protocol](../../references/vision-annotation-prompts.md)
- [Measurement JSON contract](../../references/measurement-contract.md)
- [Evidence and nine formula families](../../references/evidence-and-formulas.md)
- [Hairline, skull and texture assessment](../../references/hairline-skull-texture.md)
- [20 men's cuts plus women's extension](../../references/style-guide.md)
- [Ranking, hard constraints and uncertainty](../../references/ranking-and-calibration.md)
- [Output and barber brief](../../references/report-format.md)
- [Annotated examples and failures](../../references/annotated-cases.md)
- [Image generation protocol](../../references/image-generation.md)
- [Privacy and image-use boundaries](../../references/privacy.md)
- [Claude runtime and capability constraints](../../references/claude-runtime.md)
- [Schema and script commands](../../references/measurement-contract.md)
