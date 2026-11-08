# Hairline, skull and hair feasibility

## Hairline observation
Annotate center hairline, temporal recessions L/R, asymmetry, widow's peak, visibly sparse patches and whether features are blocked by hair. Never infer an underlying medical condition or future baldness. Visual density in a photo is only a visibility-dependent appearance, not a reliable hair count. User preference for highlighting/hiding a hairline is optional, not presumed.

## Skull
Observe forehead slope, temple contour, parietal ridges, occiput prominence or flatness, crown shape, head width at ear level and ear prominence from front, true side and back. Hair occludes the real scalp: assign low confidence unless cut short enough to expose it. High fades expose more, low tapers preserve more. Extremely short buzzcuts remove optical contour correction. Avoid inventing a millimeter skull shape from hair silhouette.

## Texture
Use visibly straight, wavy, curly, coily or unknown. Check frizz, cowlicks, natural part, hair stiffness, current hold/product, and dry usable lengths. Haircuts may be adapted across textures; incompatible texture in the catalog is a soft styling warning unless technically unsupported. A slick back requires adequate front/top length and suitable styling willingness, not a specific ethnicity.

## Length gate details
Use closed intervals `[minimum_observed_possible, maximum_observed_possible]` in centimeters. For direct feasibility require the **lower** bound at or above the style's required minimum in all relevant regions. This is conservative and can be relaxed by an actual ruler measurement, not arbitrary AI optimism. Any required region without a measured/confirmed lower bound is *indeterminate*. Regions not listed in a style's `min_length_cm` are not length-constrained beyond a general scalp/hair assessment. For textures with shrinkage, dry length is the operative measurement; do not multiply by a guessed universal shrinkage factor.

Do not say "you cannot do that hairstyle" when it only needs time to grow. Classify as `grow_out`, describe minimum shortages in cm and approximate grow-out only if user requests it, with growth variability caveat.
