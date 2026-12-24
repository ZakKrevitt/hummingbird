# Direct the image in Cycles

For each important beat, specify the visible cue, the physical or graphic cause, the control that produces it and a way to judge success. In planning, describe the test. Run it only when the requested stage includes rendering. A useful direction is “At the turn, a narrow reflection crosses the engraved date. Move a long white card until the lettering reads for a quarter second.” Skip effects without a job.

## Establish space and focus

Anchor the scale with a known dimension. Check camera height, subject distance, lens clipping, emitter dimensions and atmospheric depth against it. For an abstract world, pick a working scale and preserve the ratios. Establish a near occluder, a readable action plane and a distant plane when parallax matters. For diagrams or graphic animation, consider an orthographic projection with deliberate overlap and clean spacing.

Place the camera to establish perspective, then frame with focal length and sensor fit. For a rectilinear lens with horizontal fit, horizontal field of view is `2 × atan(sensor width / (2 × focal length))`. Hold position while testing framing. Move closer only if the foreground should grow relative to the background. For architecture, try lens shift with a level camera to preserve verticals.

Choose the sharp plane at the instant of recognition. Track a contact point or an eye and give focus pulls explicit start and end times. A higher f-number deepens focus. Blade count and aperture ratio shape defocused highlights. Inspect both sides of a macro contact before accepting shallow focus. Add lens breathing only when a small change of framing during a focus pull is intentional.

## Shape light around what moves

Start with a motivated source and a neutral view of the subject. Lock exposure while comparing light changes. Judge intermediate poses as well as the final pose.

| Desired cue | Intervention | Check |
|---|---|---|
| Weight and relief | Rake the key across the surface. Use a larger apparent light source for a wider penumbra. Allow bounced fill from the ground. | The shadow meets the object where it bears weight and softens as the object lifts. |
| Polished curvature | Arrange broad luminous strips and dark flags in the reflection. Vary their shape before changing surface roughness. | The highlight travels continuously across the bevel as the object turns. |
| Thin backlit detail | Place the sun or area key behind the edge. Block stray light with real gaps or flags. Preserve a darker background. | The edge transmits light and its internal pattern remains visible. |
| Graphic silhouette | Separate subject and background values. Use controlled rim light, flat fills or a stylized shadow shape. | The action reads at thumbnail scale and in grayscale. Retain any intentionally hidden shapes. |

For example, reveal a brushed steel turbine by starting with stationary blades and moving a strip reflection across them. On spin-up, hold the strip still. The moving glint now belongs to the rotor. Keep a fixed housing mark in view to establish rotation even when blades merge into a disc.

## Put light in the air

Use a bounded scattering volume for a shaft that passes in front of moving objects. Give the source an opening and a real blocker. Set density over a known path. In a homogeneous medium with extinction coefficient σ per metre, direct transmittance after d metres is `exp(−σd)`. Doubling scene size at the same target attenuation halves σ. Scattering also adds light along the ray. Positive anisotropy favors forward scattering, useful looking toward the source. Check the reverse angle.

For distant haze without local shadows, a calibrated Mist pass can drive a depth blend. Avoid applying a second full veil to already rendered fog. Treat Mist as a mapped distance cue. A single depth value cannot describe multiple surfaces seen through glass.

## Resolve fast action inside the shutter

For output rate F and shutter angle A, set Cycles shutter duration in frames to `A / 360`. A centered shutter covers screen times `t ± A / (720 F)`. Map each sample through the shot’s world clock before evaluating motion. For constant frequency f, use phase `2π f τ + initial phase` at world time τ. Integrate frequency over world time if it changes.

For a hypothetical 48 Hz hummingbird hover at 30 fps with a 180° shutter, each exposure spans 1/60 second, or 0.8 wing cycles. At one tenth speed it spans 0.08 cycles. Drive shoulder sweep, wrist twist and feather flex continuously. Hold gaze independently. The fast view should resolve a soft arc with denser reversals. In slow motion, separate the feathers using the same rig.

Check whether the rig actually evaluates between frames. A mesh written once per frame can stay frozen through the shutter. For stable topology, enable deformation blur where needed and increase motion steps until curved paths converge. More pixel samples alone cannot restore a missing arc. A shorter shutter may sharpen individual poses while increasing strobing.

For a custom evaluator, changing topology or moving lights, compare against explicit subframe integration. Disable native blur for that test. For a uniform shutter, divide each exposure into eight equal intervals, evaluate the whole scene at each midpoint, and average premultiplied scene-linear color and alpha before grading. Double the interval count and compare. For a shaped shutter, normalize the weights by their sum. Avoid crossing a cut.

## Spend rays where they change the image

Compare the same crop against a higher-quality reference under the same display transform. Inspect full delivery pixel density for hair, caustics and highlights. Change one variable at a time. [Faults](faults.md) lists more symptoms with their causes, from highlights like torn paper to light that blinks between frames.

| Symptom | Isolation and correction |
|---|---|
| Black glass core or dark leafy stack | Check face normals and overlapping shells. Test total and transmission bounces for refractive interfaces, transparent bounces for alpha cutouts. |
| Flat interior or missing reflected detail | Isolate diffuse indirect and glossy passes. Raise the relevant bounce limit and check the total cap. Check what the surface can actually see. |
| Sparkles or crawling shafts | Inspect noisy glossy, transmission and volume passes. Test adaptive noise threshold, sample ceiling or volume step size separately. Compare indirect clamping against unclamped highlights before accepting lost energy. |
| Waxy texture or drifting edges | Compare noisy and denoised frames with denoising albedo and normal guides. Check texture attachment and motion data. Reject temporal history on disocclusion. |

## Finish without hiding the action

Use false color to inspect exposure and Cryptomatte for selective corrections. Check premultiplied edges over light and dark backgrounds. Test AgX for highlight roll-off, then compare saturated colors against the approved palette. A graphic brief may demand exact display colors. Verify those after the output transform. Apply glare or subtle halation only around plausible bright sources. Check any chromatic aberration, vignette and grain at playback size with a bypass comparison. Retain the simplest treatment that preserves the intended moment.
