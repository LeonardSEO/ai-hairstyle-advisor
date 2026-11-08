# Evidence and formula register (R1-R9)

**Three evidence classes:** A = geometric/anatomical definitions, B = professional styling heuristics, C = prototype algorithms needing calibration. Equations labelled C must NEVER be described as established hairstyle science. Few haircut-specific decision formulas are externally validated.

## R1 | 2.25-inch John Frieda rule (B)
A widely circulated short-hair vs long-hair styling rule. Hold a pencil horizontally beneath chin; measure vertical ruler distance from earlobe to pencil. Threshold 2.25 inches = 5.715 cm. Small distance supposedly favors shorter hair; large favors longer. It does not diagnose buzzcut suitability. Do NOT infer centimeters from uncalibrated photos. Treat as low-weight context, never a veto. Attribution is commonly made to stylist Giles Robinson/John Frieda; distinguish attribution from published controlled validation.

## R2 | Projected face length / cheekbone width (A; suitability interpretation B)
`R_LW = face_length / cheekbone_width`. Use same frontal projection and landmark frame. Neither `1.33` nor `[1.25,1.45]` is an empirically validated universal aesthetic optimum. Longer proportion may be optically shortened with fringe or increased side volume, shorter with more vertical volume, subject to user aesthetic intent.

## R3 | Transverse proportions (A; corrections B)
`R_TC = temple_width / cheekbone_width`, `R_JC = jaw_width / cheekbone_width`, `R_TJ = temple_width / jaw_width`. Interpret continuously rather than deterministic head shape boundaries. Hairstyle width can modify appearance; avoid measuring scalp width at cheekbone height as if it were actual skull width.

## R4 | Facial thirds (A for measured ratios, B for aesthetic reference)
`U = brow_y - visible_hairline_y`; `M = nose_base_y - brow_y`; `D = chin_y - nose_base_y`, under frontal image with positive y down. Classical reference `U:M:D ~= 1:1:1`; actual human variability is high. `E_thirds=(|U-M|+|M-D|+|D-U|)/(2*(U+M+D))`. Hairline hidden => U unavailable. Landmarks differ across traditions; apply definitions consistently.

## R5 | Hairstyle silhouette (C)
`R_visual(k)=(L + added_height_k - covered_forehead_k)/(W + 2*side_volume_k)`; units on all variables MUST match. In practice normalized relative pixel/face-width units are preferable, because hair height/side width are not physical centimeter measurements. The model approximates appearance, not craniofacial geometry. Parameters in catalog are dimensionless fractions of face width (height, cover, per-side volume); do not mix centimeters and ratios.

## R6 | Fringe proposed cover (C)
`cover_suggested = max(0, U - (M+D)/2)` in compatible units. For visual reasoning only; not a literal exact cut line. Thin/translucent bangs provide partial optical coverage, not full masking.

## R7 | Hairline exposure (C with qualitative expert input)
`R_temples = mean(recession_left / U, recession_right / U)` when visible. `hairline_risk = exposure_k * R_temples * user_preference_to_hide` is an OPTIONAL penalty. A receding hairline does not automatically mean poor fit for an exposed haircut. Do not output Norwood stage/medical diagnosis from ordinary photos.

## R8 | Immediate haircut feasibility (logical constraint)
For every required region `r`, `dry_available_lower_bound_cm[r] >= minimum_required_cm[k][r]`. If missing, indeterminate. If fail, `grow_out` only. The fact hair can be cut shorter but not cut longer is a genuine hard constraint. For curls use dry, natural, usable length. An estimate without calibrated scale must be converted into a cautious range or clarified with user.

## R9 | Skull / cut contour (B and C)
Top, side and occipital curvature, flatness and prominent points are inspected from profile/rear. A severe high fade may expose rather than compensate a prominent contour; longer occipital hair can fill a flat silhouette. `skull_contour_error = mean(abs(predicted_contour - chosen_target_contour))` requires calibrated or registered contour points and is NOT available from a standard picture without annotation. Default to qualitative evaluation with uncertainty.

## Not established
There is no universal best face ratio, face shape cutoff, buzzcut eligibility score, exact two-point-five-inch predictive validity, biological gender-specific perfect formula, or single ranking score certified by scientific research. The developer-chosen weights in `rank.py` exist to create an auditable baseline only.

## Research starting points (verify live when making fresh claims)
- Allure, "The Simple Trick to Figure Out If Short Hair Will Suit You" (2015): https://www.allure.com/story/short-hair-trick
- John Frieda short hair ruler heuristic, see also discussion: https://www.hairfinder.com/hair5/2-25-inch-rule.htm
- Haircut catalogs in the accompanying source PDF. The 2025-2026 top twenty is a curated collection, NOT a measured worldwide popularity ranking.
- Human craniofacial measurement literature and controlled 2D vs 3D measurement comparisons should be consulted for deployment-grade geometric validity. No invented numeric precision is allowed.
