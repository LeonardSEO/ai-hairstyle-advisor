# Ranking pipeline and evaluation

1. Intake: block final output when hairline, usable lengths, facial geometry or side/back observation is materially missing. Photo annotations are external to deterministic scripts.
2. Hard constraints: compare lower-bound dry length to style `min_length_cm` for each required region. `grow_out` and `indeterminate` never enter immediate top three. No adding hair in previews.
3. For feasible candidates compute provisional components in `[0,1]`: geometry (30%), hairline preference (25%), texture/effort (20%), skull/fade assessment (15%), current-style transition (10%). Subtract documented optional penalties for major contradictions. They are developer-chosen, not validated normative constants.
4. The geometry subscore compares a toy visual aspect ratio to an **illustrative** target ratio of 1.35, plus side/temple balance. This target has **no universal aesthetic validity**. A non-balance goal can change the assessment. Never convey it as a scientific attractiveness optimum.
5. Avoid multiple near-duplicate variations occupying top three; normally prefer distinct style families and mention the strongest variant per family.
6. Apply uncertainty by reporting source quality, missing properties, sensitivity to target/weights and relative score spread; do not create confidence percentages. If top two scores are near-tied, say they are not distinguishable at the available measurement precision.
7. Validate on new consenting people and independent barber assessments; review different textures/densities/face types, stability to camera angle and annotation noise, feasibility after real cuts, and subjective satisfaction. Do not market a score as predictive until prospective testing.

## Failure conditions
- Confident recommendation when hairline invisible under fringe.
- Measuring 5.715 cm with an uncalibrated photo.
- Confidently identifying a hidden, covered skull curve.
- Treating labels (round, oval, heart) as exact numeric hard thresholds.
- Ranking curtains immediately when current front hair has 2 cm usable length but haircut requires 9 cm.
- Rendering an image with more hair length than available.
- Reporting '99% compatibility' as a clinical/scientific fact.

## Future calibration
Collect anonymized feature/variant labels only on informed opt-in. Score inter-rater agreement among barbers; use pairwise ranking loss, holdout by person, and bootstrap ranking stability. Track both objective feasibility and subjective satisfaction. Separate predictive validity of an aesthetic goal from feasibility constraints. Avoid treating any one population's facial proportions as universal.
