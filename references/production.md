# From a brief to a repeatable film

## Contract before implementation

Treat assets/film.json as a proposed control file for a new project. Copy it into that project and write the adapters the particular film needs. No original upstream function accepts this file. If a rich brief exists, map its character IDs, world references, approved boards, locked dialogue and timings to these fields without replacing the brief. Preserve relative paths and versions. Carry unresolved aesthetic choices as open decisions in planning. Resolve every value a stage will consume before invoking that stage.

Use one logical film timeline. Frame indices start at zero. Intervals include the first frame and exclude the end. Set N to duration × fps, resolving any non-integral frame count once. Cover [0,N) with ordered, non-overlapping segments. A beat can occur within a continuous shot. Mark a cut only where adjacent poses must be discontinuous. Choose a projection, lens, shutter, sound mode and timebase that support the film. For a locked camera, a hold can be absolutely still. If gaze and focus shift, let them change independently.

For each event specify a stable id, beat_id, screen time t_s, kind, source, dependents and strength. For a contact add the effector, target, point in target-local metres, material and release time when applicable. For example a landing contact can cause a foot plant, flex the surface, dip the body, scatter debris and place an audio transient. Compute this as one event with multiple consumers. Derive world position and sound panning from the moving target. Time offsets for reaction and propagation should be deliberate. A time change should propagate without searching for repeated frame numbers in code.

## Choose the simulation boundary

For a controlled transformation, author driver curves and compute the rest as functions of time, including velocities where needed. For history-dependent motion such as fluids or cloth, solve forward with pre-roll, preserve simulation caches and sample those for arbitrary picture frames. Set its forces from real quantities, not from free factors, and tie them to the shared events. Run it once in a case with a known answer, such as waves in a round pool, and compare shape, speed and volume. Count how many frames one swing takes: with only two or three it flickers, so slow the clock of the simulation or raise the damping. Look at the bare shape in gray before it gets a material. Use a separate edit and time map so slowing playback does not change the simulated forces. For a nonphysical design, define continuity, rhythm and geometry constraints and build one parameterized system. For a static subject let light, occlusion or the camera carry the event.

## Apply these motion patterns when relevant

Use metres, seconds, radians and Z up internally. Separate the root trajectory, body frame, head frame, optical axis and focus distance. Smooth the root on a coarse surface, sample the true contact mesh for extremities, and solve joints back from contact anchors. During stance, measure drift in the moving surface's own coordinates. During swing, clear obstacles and prepare the next pose before touch. For prop pickup, blend from the resting transform to a held transform while deriving both hands from the same prop. Transfer ownership explicitly on release.

Parameterize gait phase by distance traveled divided by stride length. Set contact windows and left/right offsets for the species. Use shape-preserving interpolation for constrained positions. Use minimum-jerk progress 10u³ − 15u⁴ + 6u⁵ for finite glances with quiet endpoints. Keep small secondary movement correlated with breathing, acceleration or impulse. Avoid a uniform procedural camera shake layer.

For a ballistic interval of world duration T, solve v₀ = (p₁ − p₀)/T − gT/2 with g = (0,0,−9.81) in Earth gravity. Evaluate p(τ) = p₀ + v₀τ + gτ²/2 on the retimed clock. Integrate the nonnegative world-rate curve over screen time and normalize its integral to T. Use that same clock for suspended particles, moving backgrounds, limb follow-through and corresponding sound sources. A bending support can use a damped response −A exp(−kd) sin(ωd) for d seconds after impact. Transform attached objects around the support pivot and apply the resulting contact displacement once to the body. Distinguish stylized slow motion from lowered gravity.

## Bake a shared performance

Use film.py as a data reference. Choose only the channels the subject needs and add its native state, such as joint angles, surface IDs, material fields or simulation cache indices. The original solves at 480 Hz and samples each output frame at offsets −0.25, 0 and +0.25. Choose the segment from the central frame first, then sample within that segment, using handles or clamping at a cut. Use the centre for focus and other values that are updated once per frame. For shutter spans beyond half a frame widen the sample coverage. Keep unit quaternions on the same hemisphere across consecutive poses within a shot. Use Blender's scalar-first order and camera local −Z forward, +Y up.

| Signal | Upstream interpretation | New-film requirement |
|---|---|---|
| eye, R, quat | Position, camera-to-world matrix and quaternion | N × 3 samples, with 3, 3×3 or 4 components respectively |
| foc, fst, ev, lid | Focus metres, f-number, exposure stops and closure | Positive focus and aperture. Apply exposure once. Use lid only for an appropriate observer. |
| fb, ub | Body forward and up | Keep independent of what the eyes follow |
| seg, slow, tau | Segment per frame, world rate and accumulated world seconds | Track cut boundaries and retime dependent effects |
| w, R, e, f, s, h with L or R suffix | Wrist position, wrist basis, elbow, flexion, splay, shoulder | Preserve names and shapes when retaining rig.py. Replace for another anatomy. |
| ac, r1, r2, tip, sag | Prop motion and branch displacement | Replace with actual prop and support transforms |
| steps | Screen seconds and material code per touch | Retain for audio.py compatibility. Add a richer event record for new films. |

Keep seeds local to the subsystem they control. Author the route and coarse support geometry, bake the actions, refine surfaces at contacts, then verify again against final geometry. Validate finite values, consistent dimensions, valid indices, monotonic world time, plausible speed and reach, eye clearance and screen coverage of the narrative target. Exclude cuts from velocity estimates. Nearest-vertex distance is a warning heuristic. Use triangle-level checks at narrow openings.

## Build and inspect only within the requested scope

For a new production implement a project entry point with explicit stages for assets, bake, picture, finish, sound and mux. Use plain Python for NumPy processing and Blender Python for bpy work. Pass the project root and frame selection explicitly. Expose a cheap single-frame path and a contiguous frame range. Make the command reproducible from the project root. The exact filenames belong to the project. Do not imply an upstream command accepts the film brief.

Keep the source separate from each build. A practical layout uses film.json, src/, references/, and build/<revision>/ containing tex/, geo/, track.npz, events.json, exr/, frames/, sound/ and checks/. Keep requested deliverables in exports/. Record the source revision, project code and config fingerprints, dependency versions, seeds, device, samples and frame ranges. Pin the toolchain for repeat work. Set camera projection and post math from the same calibration.

For new films write a setup function and a deterministic set_frame(i) that works in arbitrary order. Choose a detected Cycles backend and configure a compatible denoiser. Use physical lights, calibrated geometry scale, limited shadow proxies and instanced distant detail. Separate direct camera visibility, shadows and reflections intentionally. Bake deformation, velocities or cache files where a standalone editable Blender scene must replay all channels. A saved camera action alone cannot replay Python-driven meshes.

For previews, select the establishing pose, one close contact, the maximum velocity, a silhouette at the apex or turn, the landing and a quiet recovery as applicable. Include consecutive frames around a critical event and each cut. Review frames in motion as well as stills. Check the read of the action at delivery speed, eye collision, foot sliding, prop grip, focus breathing, shadow consistency, sharpness, flicker, noise and temporal trails. Report fixes against the same frame IDs. [Comparing](comparing.md) says how to pick test frames from the events and how to judge them. Time frames from every shot and check disk headroom before scaling. [Farm](farm.md) covers this, for one computer as well as for many.

For final picture, write atomic frames and verify size, channels and content before marking each complete. Keep preview and final runs separate. Process scene-linear light before the display transform. Keep the final frames as linear EXR with depth or mist. Never apply a second AgX transform to already display-encoded PNGs. With another projection, implement the correct inverse ray mapping or omit the original reprojection. Do not blend across cuts. Prefer quiet stable midtones over heavy glare or grain. Together with the film, keep one copy without grain and corner falloff and one file with every setting, as [repair](repair.md) explains.

When sound is requested or appropriate, synthesize or place each requested cue at round(t_s × sample_rate). Use world time for sources affected by time dilation, screen time for editorial beats and the head frame for spatialization. Verify every key transient against picture. Respect requests for silence, original audio or separate stems. In slow motion make the single sounds longer and softer as well, or they crackle. Search every layer on its own for hard edges, not only the mix. Before staging, settle where the film will be shown, and with that the aspect ratio, resolution and frame rate. If the user does not say, ask, because the framing depends on it. For posting, deliver an MP4 with H.264 video in yuv420p, BT.709 color tags, AAC sound at 48 kHz and the index at the front, and check the current limits of the platform. Derive frame count, PCM length and mux duration from the same timeline. Verify the decoded video count, dimensions, frame rate, audio stream and duration, then inspect the beginning, contact, cut and end.

## Iterate without mixing revisions

| Change | Reuse | Rebuild or recheck |
|---|---|---|
| Foley or dialogue placement | Verified images | Audio mix and mux |
| Display grade or grain | Compatible linear EXRs | Post and mux |
| Lens or framing | Compatible meshes and performance | Framing, samples, depth, projection math and post |
| Impact time, body motion or retiming | Unaffected world assets | Performance, affected contact dressing, picture including neighboring post windows, audio and mux |
| A small area in a few frames | All other frames, the copy without grain, the settings file | The new area, its seam, the frames on both sides of every join, the loop and every delivery format |
| Support shape or hero scale | Unrelated materials and props | Surface queries, contact solve, set dressing and all dependent stages |

Interrupt on repeated identical errors. Resume only validated matching frames. Distinguish estimated versus measured cost, planned versus inspected output, and design work versus an actual render.
