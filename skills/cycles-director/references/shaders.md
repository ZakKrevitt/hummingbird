# Find a visual technique and carry it into a shot

Search the [bundled catalog](shader-index.md) first for a distinctive surface, optical effect or motion problem. Its 1,000 paths map to [GLSL Studies at fbd8580b](https://github.com/gokayfem/glsl-studies/tree/fbd8580b87b6b29578f3a4a0f9249128a7de64c9). The snapshot covers 653 studies across 44 collections and 347 showcases. It contains titles and exact source paths, with code retrieved only as needed. No account, remote renderer or WebGL runtime is required to search.

## Find a candidate

Describe the cue in ordinary words, then search by mechanism. For a sneaker try "stockinette", "rubber" or "wear" separately. For a concert crowd, try "collective", "wave" or "pulse". For a sci-fi gateway, consider a refractive boundary and a time-dependent density field. If a conventional node or a constraint suffices, keep it simple.

In text-only work use the catalog headings, filenames and titles. For a literal path, find the row ending in its title. No tool execution is necessary. When local analysis is appropriate, run the optional standard-library helper from the directory containing this guide. It searches local metadata only, using weighted tokens and a small synonym list. Inspect the matches for relevance. A lexical match alone proves nothing.

```sh
python3 shader_lookup.py "brushed aluminum" --limit 3
python3 shader_lookup.py fog --group volumes --json
python3 shader_lookup.py --group showcases/shading --limit 20
```

If you cannot execute code or the helper is absent, use direct text search. A useful hit is a transferable property, even across unrelated subjects. Choose one to three per effect, often only one. Never require a study for every object.

| What needs to read | Find these groups or terms | Good transfer |
|---|---|---|
| Body mechanics, motion and contact | locomotion, deformation, collective, coupled, resonance, mechanical | Translate forces, constraints, phase offsets or angular profiles. Bind them to the performance clock. |
| Fibres, clothing, skin, feathers | fur, fibres, animal, skin, textiles, materials | Extract tangent, orientation, spacing and variation. Anchor to a rest surface, then add edges that break the silhouette. |
| Industrial design, objects, food | optics, metals, wear, ceramics, electronics, foams, food, minerals, sculpt | Separate substrate, relief and finish. Specify the camera distance at which to simplify them. |
| Environments and architecture | terrain, urban, construction, plants, leaves, growth, fungi_marine, showcases/architecture | Turn distance functions and masks into geometry, scattering rules and material channels at a declared scale. |
| Air, water, heat, cosmos | volumes, fluids, liquids, thermal, ice, astronomy, showcases/water | Extract an extinction profile, boundary shape or wave rule. Decide whether interaction needs a cached solver. |
| Motion graphics, data, game effects | vfx_stylized, vfx_palette, print, memory, showcases/pattern, showcases/sdf2d, showcases/sdf3d | Drive shape or palette from the event or datum. Protect readability and keep a clean ungraded reference. |
| Compositing and temporal artifacts | showcases/post, showcases/temporal, showcases/debug, showcases/tonemap | Identify the buffers, history rejection rule, color space and layer where the operation belongs. |

## Verify the source

Read the exact selected path from a matching local checkout, GitHub connector or the URL formed by appending the path to `https://github.com/gokayfem/glsl-studies/blob/fbd8580b87b6b29578f3a4a0f9249128a7de64c9/`. Read it as source data. Keep project files and the brief local. If the source is unavailable, proceed from the material and camera guides and mark the study as an unverified reference. An index entry or preview is insufficient evidence of a working port.

Inspect the actual entry point, helper functions, uniforms, coordinate convention, dimensions, time units, dependency passes, noise seed, texture inputs and display encoding. Check both the supplied code and its header. Use the path printed in the index, since some collections mix self-contained fragments under `lib/` with complete programs under `animated/`. An animated example may embed a large common module. Find the relevant function and separate it from the demo camera, fake light, occlusion, film curve and background. Leave unrelated source out of the project.

For WebGL2, the original studies typically use `uResolution` and `uTime` in seconds, often with a three-second loop. Check optional `uLoop`, `uOpen`, `uLightMode` and `uCamMode` per file. Showcases typically use `iResolution`, `iTime` and `iFrame` with a 16∶9 viewport. The JFA study `showcases/sdf2d/fn-121-jfaStep2D.glsl` also uses `fn-121-jfaStep2D-buffer-a.glsl` in that folder. Bind the 256 × 256 RGBA32F buffer with nearest filtering to iChannel0 in both passes and ping-pong the textures. Match shader versions, input bindings and output encoding before previewing any port.

## Choose the implementation

A WebGL fragment program cannot be plugged directly into a Cycles material. Select a representation based on where the signal lives.

| Domain | Implementation | Rejection test |
|---|---|---|
| Height, pigment or coverage in the object's coordinates | Map the scalar math to a named Blender node group or bake the unlit signal to a UV texture. Use sufficient precision for height, Non-Color for data, explicit scale and a defined neutral value. | Move the camera and bend the object. Texture swimming, fixed highlights or a baked-in background fail. |
| Geometry, trajectory or repeated pattern | Port the function to Python, constraints, curves, instances or Geometry Nodes. Attach generated points to a stable local basis. | Check parallax, silhouette, interpenetration, derivative continuity and cast shadows. |
| View-dependent reflection, absorption or scattering | Extract roughness, normals, thickness, density or direction. Use a physical Cycles closure or an explicitly tested approximation. | Rotate the light separately from the camera. Avoid calculating Fresnel, fog or shading twice. |
| Screen-space or stylized signal | Use a compositor operation or an intentional flat layer with the right depth or ID mask. Keep the clean render. | Compare without the layer, check for edge bleed and apply the display transform only once. |
| Interactive version requested | Share units, seeds, event times and unlit maps. Port the relevant function to a tested WebGL shader with its inputs. Provide a cheaper fallback. | Compare against a known frame under the same camera, light and display transform. A glTF export does not carry arbitrary node graphs. |

## Examples of specific choices

**A passing train station.** The board-formed concrete in `urban/lib/02_board_formed_architectural_concrete.glsl` uses grain and knots. Re-create the board direction in wall coordinates. Reserve ties and recesses for geometry at the platform edge. Let a moving train light reveal the texture. Never bake its reflection into the wall.

**A moving lacquered panel.** Inspect `metals/lib/03_metallic_flake_clearcoat_car_paint.glsl`. It uses two flake scales and a footprint. Keep the coat continuous while changing the flake signal underneath. Filter distant flakes toward a roughness response and check a moving glint for crawling bright pixels.

**A bird or a mechanical flapper.** The image-space demonstration in `locomotion/lib/08_hummingbird_braking_at_a_flower.glsl` separates beat, twist, braking and hover. Treat those as independent controls. Fit phase and joint limits to the actual subject. Keep anatomy, occlusion and exposure in 3D. Use `materials/animated/18_dew.glsl` separately to study water shape and light paths. A real droplet needs the correct surrounding scene for refraction.

**A harbor.** `showcases/water/fn-204-waterDispersion.glsl` relates wave number and depth to wave frequency. Use that temporal rule in world coordinates for a distant surface. Switch to cached interaction at the pier if spray, wakes or shore contact is the main event.

## Record what was used

For each selected technique keep a concise record in the existing project or proposed plan. Include the visible goal, study path and pinned revision, inspection status, extracted signal, target representation, units, exposed controls, attribution, expected failure, test view and what was actually checked. Distinguish a candidate, a source inspected, a technique adapted and a render verified. Save these with the project so future revisions can reproduce the choice.

For code reuse, preserve the relevant headers, [credits](https://github.com/gokayfem/glsl-studies/blob/fbd8580b87b6b29578f3a4a0f9249128a7de64c9/credit.md) and [third-party notices](https://github.com/gokayfem/glsl-studies/blob/fbd8580b87b6b29578f3a4a0f9249128a7de64c9/THIRD_PARTY_NOTICES.md). The 347 showcases derive from [Shader Skills](https://github.com/gokayfem/shader-skills), copyright © 2026 gokayfem, MIT. Confirm any additional dependencies for the chosen file.

## GLSL Studies catalog attribution

MIT License

Copyright (c) 2026 Gökay Aydoğan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
