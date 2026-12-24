# Direct a material by the light it returns

Start with the most revealing change in the shot. What should the audience see when the object turns, bends, gets wet, breaks or moves across the light? Choose a material from that observation. Apply these recipes selectively to plausible, stylized or invented subjects. Omit effects with no visible job.

## Specify one testable response

For each important surface record its physical size, substrate, finish, distinguishing feature, source of variation, controlling nodes, and a view that could expose a mistake. In a concept brief, describe the visible result in plain language. In production, turn the same decision into node connections and named controls. Run tests only within the requested scope.

**Example direction.** A nick in the lacquer should interrupt a moving white reflection and expose dull wood. A painted brown dot would retain the uninterrupted reflection. Use the chip boundary to remove the coat, expose wood grain and raise a broken lip. Track the highlight across that exact point.

## Build at the right scale

| Observation | Representation | Verification |
|---|---|---|
| A contour changes, casts a shadow or catches another object | Model the shape. Give important edges measured bevels. Use real displacement with enough subdivision for continuous relief. | Inspect the silhouette and contact at a grazing angle. A normal map alone cannot move either. |
| A groove changes a highlight but leaves the contour intact | Feed a scalar height map into Bump. For a tangent normal map, use Normal Map with the corresponding UV set. Feed its normal into Bump when layering finer relief. | Rotate the key. Check that grooves stay recessed, the green channel follows the source convention and UV seams stay quiet. |
| Detail falls below a pixel | Filter the pattern, reduce bump amplitude and approximate the distribution of surface slopes with roughness. | Watch the farthest and fastest views for crawling glints or a sudden change of gloss. |

Convert dimensions to scene units. A 0.2 mm ridge spans 0.0002 units when one unit equals one metre. Give height a defined range and midpoint. Keep low frequencies in shape, medium frequencies in relief and fine structure in reflectance. Avoid applying the same height twice.

Use the texture's declared color space for pigment. Read masks, height, normals, roughness and metalness as Non-Color data. Invert a gloss map only if its encoding warrants it. Anchor patterns to UVs or a stored rest position on deforming geometry. Use a stable instance attribute for variation. Reserve world coordinates for phenomena the subject moves through. Compare two poses to catch sliding textures.

## Choose how light travels

Use Principled BSDF as a starting point. Connect the surface shader to Material Output → Surface. Inspect socket names on the installed Blender version before wiring Python. Prefer named inputs over slot numbers. Preserve a working fallback if an optional feature is missing.

| Visible evidence | Cycles construction | Failure test |
|---|---|---|
| A soft shadow spreads inside a solid, as in wax, fruit or skin | Use subsurface scattering. For Random Walk, check closed geometry, outward normals and internal intersections. Set Subsurface Radius per RGB channel, then Subsurface Scale in scene units. Weight blends the scattering contribution. | Backlight a thin and a thick section. If fine creases disappear everywhere, reduce the scatter distance or check scale. |
| Light glows through a thin sheet, as in paper, petals or a sail | Mix Principled BSDF and Translucent BSDF with Mix Shader. Drive the mix with a thickness proxy. Make dense veins, seams and folds transmit less diffuse light. | Move a dark shape behind it. Expect soft occlusion and transmitted color. A sharp image through the sheet suggests the wrong light path. |
| The background bends through a clear object | Use Glass BSDF or Principled with Metallic 0 and Transmission Weight near 1. Model entry and exit surfaces. Choose IOR for the medium. Use Volume Absorption at Material Output → Volume for color that deepens with distance. | Put a striped card behind the object. Check bending, thickness, internal reflections and edge darkening. Inspect normals and transmission bounce limits before brightening a black interior. |
| There is an actual hole or a cutout | Model important gaps. For distant perforations, mix Transparent BSDF with the surface using the coverage mask. | Inspect stacked layers and their shadows. Check transparent bounce limits if distant layers turn black. |

### Calibrate from the original

The [paw skin](https://github.com/Zambrini/squirrel-view-opus-5-6/blob/fa49103ac98f76af4641946278794ffd9e3a49cf/src/rig.py#L15-L20) uses two small bump scales, Subsurface Weight 0.12, Scale 0.0012 and RGB Radius (1, 0.35, 0.2). The nominal red distance is 1.2 mm at metre scale. The [leaf](https://github.com/Zambrini/squirrel-view-opus-5-6/blob/fa49103ac98f76af4641946278794ffd9e3a49cf/src/mats.py#L21-L31) uses the same vein map to change relief and transmitted color. Geometry → Backfacing reverses vein relief on the underside. Transfer the reasoning and recalibrate for the new subject's thickness.

## Shape the highlight

Set the light size before judging roughness. Move a long bright card across the surface beside a dark flag. Reflection width reveals roughness. The reflected line's path reveals curvature. A second, sharper reflection may indicate a coating. Principled already accounts for Fresnel reflection. Leave Specular IOR Level at its neutral 0.5 unless there is a reason to adjust it.

| Subject | Construction and meaningful variation | Decisive check |
|---|---|---|
| Machined metal, foil, jewelry | Use Metallic 1 for exposed metal. Set Base Color from its reflected tint. For brushing, drive specular anisotropy with a Tangent aligned to the machining direction. Add fine grooves only where resolved. | Roll the object. A cut highlight should follow the local tool path even around a curved rim. |
| Paint, glaze, polished polymer | Use a dielectric base with Metallic 0. Separate Coat Weight, Coat Roughness and Coat Normal from the base. Use a smoother coat over pigment or subtle orange peel over polished enamel. | Sweep the reflection across a decal. A buried decal shares the coat. A raised sticker interrupts it. |
| Rubber, molded plastic, matte ceramic | Match bevel radius, seam and molded texture before adding wear. Let repeated handling flatten grain and narrow the highlight locally. Keep brittle chips distinct from soft compression. | A grip should read from a grazing light even with pigment held constant. |
| Concrete, stone, brick, timber | Set board widths, courses, joints and exposed aggregate to scale. Use grain or bedding direction, pores and localized mineral deposits. Change patterns across cut faces. | View an inside corner and a cut edge. Reject repeated stains, continuous mortar across openings and end grain running sideways. |
| Wear, grime, corrosion | Use contact history for polish, impact for chips, drainage for streaks and sheltered recesses for dust. Mix complete substrates where a coating is lost. Treat rust as dielectric over exposed metal. | Mask out the wear and compare. Every prominent mark should have a plausible cause. |

## Build living and changing surfaces

**Wetness and droplets.** Drive darkening on porous material and a smoother outer reflection from related moisture masks. Preserve islands of dry grain. Approximate a thin wet film with a coat. Model visible beads separately with curved contact edges, refraction and water IOR around 1.333 in air. A bead should distort the environment as the observer moves. For a deliberate reflection, include the off-camera subject and light it. Verify the image at the real camera angle.

**Leaves, flowers and powder.** Curl petal edges in geometry. Branch veins from a stable root and let thickness modulate backlight. Give a waxy upper surface its own roughness response. Cluster pollen on anthers, then use the contact event to move grains into the recipient's local coordinates. At distance, transition to a density mask. Check that pickup reduces the source and that the deposit persists after separation.

**Fur and cloth.** Bind tapered hair curves to the deforming surface. Use Principled Hair BSDF with the Chiang model for separate longitudinal and radial roughness. Vary pigment and clumping across regions. For velvet or fabric, try Principled Sheen over a weave aligned to the garment. Add actual fibers at visible edges. Check backlit gaps, root attachment and folds.

**Feathers and structural color.** Form the shaft, overlapping vanes and major separations in geometry. Align finer barb detail and directional reflection with each vane. For iridescence, test Principled Thin Film with locally varied thickness in nanometres and an IOR distinct from the substrate. This approximates interference in a single layer. Complex feather structures may need a measured angular response or an art-directed color ramp masked to specific patches. Turn the bird and light independently. Color should flash over a limited angle and recede into darker pigment. Keep it attached through wing deformation.

## Design exceptions deliberately

**Emission.** Separate a luminous element from its housing. Use Emission Color and Strength or an Emission shader controlled by the event signal. Check the surrounding material for spill before adding glare. Preserve the shape of the source through exposure changes.

**Graphic and impossible materials.** Define the invariant and the intentional violation. For a porcelain city with ink shadows, retain hard contact and chipped glaze while quantizing a light pass in compositing. For a moving field of color, drive a Color Ramp with a named phase attribute. State whether the field sticks to the object or travels through space. Check continuity across cuts.

Record the settings that pass the chosen test, the approximation that remains and what to simplify in distant shots. Consult Blender's [Principled BSDF](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html) and [Principled Hair BSDF](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/hair_principled.html) for the target release.
