# Source map for new films

## Resolve the source before coding

The baseline is [Zambrini/squirrel-view-opus-5-6 at fa49103](https://github.com/Zambrini/squirrel-view-opus-5-6/tree/fa49103ac98f76af4641946278794ffd9e3a49cf). Read README.md and make.sh first. The published tree has one film, no general prompt parser, no platform-independent launcher and no checked-in frames. Inspect the actual Python before calling helpers. For read-only inspection use a local checkout, GitHub file tools available in Claude or public source links pinned to the full revision. For production use a project-local source checkout at that revision when available. Preserve folder names. Keep provenance. The reviewed tree predates its license file. The author published the project under the MIT License on 23 December 2026, in commit 58a137cf. Do not bundle the upstream source into a public template by default.

## Choose how much of the original to retain

| Need | Where to look under src/ | Dependency or constraint |
|---|---|---|
| Quads, curved surfaces, limbs, vegetation | meshlib.py, leafshape.py | NumPy. Load both even if only using tubes. |
| Position and orientation for an articulated body | pawpose.py | unit, frame and rotm are general. Bone dimensions, IK, digit layout, reach and grip are squirrel-specific. |
| Surface functions | world.py, geo_consts.py, geo_hero.py | Z up, metres. Hero centre lines have duplicated formulas. Consolidate them before changing the route. |
| Texture and displacement | noise.py, tex_bark.py, tex_leaf.py | noise imports SciPy. Texture scripts use OpenCV and arguments at import. Preserve shared UV and height conventions. |
| Asset builders | geo_trees.py, geo_floor.py, geo_hero.py, geo_paw.py | Treat as host Python entry points. Confirm actual build products. The litter job also writes carpet.npz. Paw construction uses scikit-image. |
| Pile physics | geo_pile.py | Blender resets to an empty scene. Collision proxies at 20×, then offsets and units converted back. Reuse the baked rigid transforms. |
| Mesh upload, attributes, instancing and materials | bl.py, mats.py | Blender, NumPy and mathutils. Data root comes from bl.py's path. Many shaders require specific texture files. |
| Camera, sky and spatial layout | stage.py, air.py | Stage imports bl, mats, world, geo_consts, meshlib and indirectly leafshape. Camera and light helpers can be used without the forest. Haze modifies existing materials and assumes a specific sun. |
| Closest soil, dressing and occluders | floor.py, soil.py, extras.py | Read contact data and scene-specific NPZs. Build the high-detail patch after baking poses. |
| Motion generation | film.py | Reads geometry even at import. Rebuild the shot functions for a new story. Reuse the timing principles and data layout. |
| Per-frame assembly | scene.py, rig.py | scene reads track.npz on import. Film removes all Blender objects. Separate setup, keyframed motion and per-frame mutation. |
| Picture and finish | render.py, sunmap.py, lut.py, post.py | Sample scheduling, depth, reprojection and tone mapping are coupled to the film. |
| Sound | audio.py | Host Python, 48 kHz stereo. Reads the original track and allocates a fixed-duration mix at import. |

## Three integration patterns

**Asset generation outside Blender.** Put the absolute upstream src path first on the Python module search path for that isolated process. Import meshlib. Pass an N by 3 centreline and a radius per station to tube. Use frame transport to keep the cross section from spinning. For branching forms, merge mesh dictionaries of a common face width. Each dictionary carries v, f, uv and c. For oak foliage, leaf and place_leaves share a planform with the vein painter. For another species author a distinct planform and coordinate system. Save a named part with meshlib.save(str(destination), hero=part). Inspect the resulting hero_v, hero_f, hero_uv and hero_c arrays. The save function expects a path string.

**World assembly in Blender.** Use a fresh background scene. Read the archive by explicit path when build/ is outside the original root. The following are interface examples for a new driver, not a complete movie.

```python
from pathlib import Path
import sys, numpy as np
sys.path.insert(0, str(Path(source_root).resolve() / "src"))
import bl, stage, mats
with np.load(archive, allow_pickle=False) as d:
    material = mats.green("sprout", (.01, .04, .008), (.13, .23, .035))
    data = bl.mesh("sprout", d["hero_v"], d["hero_f"], d["hero_uv"],
                   {"c": d["hero_c"]}, material)
plant = bl.obj(data, "sprout")
camera = stage.camera(lens=21.0, fstop=8.0)
stage.aim(camera, eye_m, gaze_m, roll_rad, focus_m, fstop)
```

Use bl.scatter(name, meshes, pos, eul, scl, idx) for many copies. Provide positions and XYZ Euler angles in radians as arrays shaped N by 3, scales as N or N by 3, and integer mesh indices as N. Keep children in index order. bl.part, bl.npz and NT.img use hardwired GEO and TEX roots with in-process caches. For a relocated project set those roots before first use or use explicit paths as above. bl.device forces Metal. Configure Cycles using the available backend instead. stage.aim sets a pose, not keyframes. Animate the transform and focus or evaluate every frame explicitly.

**Retain the complete squirrel.** Preserve the original build layout, dimensions and signals when the same anatomy and set are actually needed. Change one subsystem at a time. A new action on the same branch may require only motion, hand trajectories, sound and finishing changes. A new animal generally needs new geometry, joints and contact modes. Do not carry squirrel finger angles into feet, talons or antennae. A wholly new environment can still reuse meshlib, bl.mesh, bl.scatter and compatible camera functions. Keep any omitted components explicit in the handoff.

## Distinguish authored choices from calculations

The route, acting and reveal times are authored. The solver finds plausible heights, rotations, limb articulation and in-between states. It does not decide where to go or what to see. For each new shot decide the intention in plain language, identify its geometry and timing constraints, then calculate the animation. If the camera watches another character instead of being the character, give it an independent reason to move and keep both performances on the same clock.
