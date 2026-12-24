---
name: hummingbird
description: Direct procedural 3D films, look development and animation for any subject or visual style using Python and Blender Cycles. Use for planning, storyboards, matching reference images, materials, lighting, realistic or stylized rendering, shader selection, motion, preview review, production, rendering on many machines, repairing a finished film, clay and wireframe breakdowns, and the Squirrel View method. Search 1,000 GLSL Studies by effect and translate selected techniques into Cycles or a requested WebGL version. Keep planning, code, previews and final rendering separate.
---

# Hummingbird

## Match the requested stage

For research, concept development or a plan, stay in text. Return the creative decisions, physical or graphic rules, timed beats, reuse plan and open questions. Do not run the scene. For code-only work, write the project without executing it. For a preview, stop at the requested proof. For a finished film, proceed through proofs, revisions, rendering and verification within scope. A question about how the method works does not start production.

Accept a sentence, a reference, an existing Blender project or a creative package. Preserve locked decisions, character or product IDs, reference versions, approved frames, timing, audio constraints and folder structure. If the user wants to workshop, present genuinely different dramatic possibilities and develop the chosen direction. For direct production make reversible assumptions where possible. Ask only when an unresolved choice would materially change the result.

## Find the film in the subject

Express the change in a sentence. Identify the starting state, what drives it, what resists it, what the audience notices first, and the irreversible change or return that ends the shot. Still subjects can reveal a transformation through illumination, scale, occlusion, assembly, erosion, use or a change in the viewer's understanding.

Pick the correct way to describe the subject before designing its movement. Read [subject translation](references/subjects.md) for mechanisms, living bodies, materials, fluids, structures, swarms and abstract motion. Choose dimensional constraints, forces or design rules and the smallest set of values that determine the action. Separate what is staged by the director from what is calculated by geometry, a solver or a simulation.

Choose the observer independently. Use a locked view to prove a mechanism, a moving external camera for scale, a tracked subject for pursuit, a cutaway for hidden relationships or a first-person view for embodied action. State why a camera move or cut improves the read. Use the lens and depth of field that suit that decision. Do not inherit the original subject, viewpoint, fisheye, blink transitions, forest, soundtrack, duration or degree of realism by default.

## Direct the look

For each important surface or effect, describe what the viewer should see change as the subject, light or camera moves. Read [materials](references/materials.md) to choose geometry, scatter, reflection, transmission, coverage and microstructure at the right scale. Read [rendering](references/rendering.md) for lighting, lens, shutter, atmosphere, sampling, compositing and color. Use the smallest set of techniques that explains the cue. Preserve the intended style.

For a distinctive effect, consult [shader adaptation](references/shaders.md) and search the [1,000-study catalog](references/shader-index.md) by phenomenon or material. Use text search or the optional [offline lookup](references/shader_lookup.py). Inspect selected source at the pinned revision before adapting its math. Record the path, controls, credits and verification status. Use native Cycles responses when simpler. Never treat WebGL fragments as Blender materials.

Turn the selected terms into a shot-specific direction with a visible cue, physical or graphic cause, control, and failure test. For planning or keyframes, describe that test without executing it. For requested renders, verify tool and device access first, compare a diagnostic frame and motion window with the approved target, and report any untested assumptions.

When the user brings reference pictures or a storyboard, decide whether each one shows a shot, an object or a style. Turn it into numbers before building, and put every test render beside it. Read [comparing](references/comparing.md) for how to work from a reference, choose between versions, and lock a look. A picture that looks good alone is not approved until it holds beside its reference, at delivery size, in the full scene and in consecutive frames.

## Translate a brief into code

Use [the project contract](assets/film.json) when useful. It is an authoring template for new projects. Upstream does not parse it. Reuse equivalent structures in existing projects. In planning, the same decisions can stay in prose. Give each asset an identity and version, each beat an intention and time interval, and each significant event a cause and observable consequences. Choose one diagnostic moment where bad motion, poor scale or broken contact would be obvious.

For production, write a dedicated Python implementation against the actual source. Check whether the current Claude environment has access to Blender, Python, FFmpeg and the project files. If local tools are unavailable, deliver the requested plan or reproducible source and identify any outstanding execution steps. Never claim access to a local renderer you cannot reach. Use [the source map and interfaces](references/adapt.md) to locate and inspect the [pinned Squirrel View code](https://github.com/Zambrini/squirrel-view-opus-5-6/tree/fa49103ac98f76af4641946278794ffd9e3a49cf). Use a checkout the user supplies, or read the files on GitHub at that revision. Reuse compatible helpers directly where useful. Record what was imported, what was adapted and what had to be written for this subject. If source access fails, distinguish the design pattern from verified code reuse. Keep source snapshots intact. Use [the reconstruction guide](references/upstream.md) only for the original film or a close variant.

The AI translates intent into a program and critiques its output. The source has no prompt endpoint. Keep the requested procedural workflow in Python and Blender Cycles. Do not add generative media services by default. Use authored assets or physical simulation when they serve the brief. Never treat a photographic reference as a substitute for moving geometry and correct perspective.

## Build one performance

Follow [the production contract](references/production.md). Establish the shared coordinates, units, topology, pivots or support surfaces. Define the timing of each action, then compute a common performance from which geometry, camera, secondary effects and sound can read. Keep world and screen time separate. Derive dependent motion from the primary action. An adjustment to the cause should move the consequences without retiming them by hand.

Concentrate detail where the viewer can test the illusion. Retain unseen geometry when it affects contact, shadows, reflections, refraction or silhouettes. Use seeded variation and instances for repetition. Spend the highest fidelity on the decisive interaction. Know which decisions must remain bespoke.

For requested production, keep one source directory per project, immutable references and separate builds for changed inputs. Parameterize output settings and device selection. Never instantiate the upstream Film or nest builder in an artist's open file. Inspect the critical pose and a contiguous range around the main change. Repair motion, materials or staging before raising samples. Use compatible caches, bounded retries and verified outputs. Deliver only the requested stage. Disclose remaining limits, including any deformation a saved Blender file cannot replay without its driver.

## Work in this order

For a finished film this order saves the most time and money. Leave out what the requested stage does not need.

1. **Numbers from pictures.** Turn the brief and every reference picture into views, sizes, light and timing. Settle where the film will be shown, what it may cost and when it has to be ready. [Comparing](references/comparing.md)
2. **Shared ground.** Write the main light, the common materials, the test scene and one contract that every part follows. [Building](references/building.md)
3. **The whole film with stand-ins.** Bake the timing of all events once, and drive the stand-ins, the camera and a rough sound from it. Judge staging on an unlit sheet of every eighth frame, with a lit gray one where light tells the story. Let someone new judge the story before any surface is refined.
4. **Parts beside their references.** In each round, name the three most visible differences and fix those.
5. **Real parts, one at a time.** After each swap check the path of the light, the aperture and the approved view.
6. **Locked looks.** Approve each look in the full scene, at delivery size and in consecutive frames.
7. **A small draft of every frame.** Measure all frames, have the draft reviewed, and fix what turns up. Final frames start only after this. Read "Before the final render" in [Farm](references/farm.md) now, even if one computer renders everything.
8. **The final render.** Time every shot, cure the slowest one, work out the cost, prove that separate starts give the same picture, then share the frames. Every sixteenth frame comes first, then every eighth, and so on, so that an unfinished render still covers the whole film.
9. **Eyes on finished frames.** Lay them on one sheet while the rest renders. Finish the sound and rehearse the finishing meanwhile.
10. **Delivery that can be changed.** Keep the frames from before the grade, a copy without grain and one file with all settings. When a wish comes, look up in the table at the end of [Production](references/production.md) what has to be made again, and change only that. [Repair](references/repair.md)

When a frame is wrong, ask the scene what is at that place, and look in the [table of faults](references/faults.md) before changing a material.

## Tell the user what they are looking at

Say of every picture whether it is a render, a sketch or a preview, and at what size. Send previews in full color, because a reduced palette shows bands that are not in the film. When something is finished, name the file and its folder first, and say which file is final. If the user wants to publish soon, deliver the fastest usable version, name its limits, and let the full version render beside it. Give times measured on real frames. Say plainly what nobody has checked, such as a sound mix that nobody has listened to, and which faults are left.

## Credits

The way of working comes from [Squirrel View](https://github.com/Zambrini/squirrel-view-opus-5-6) by Zambrini, the shader catalog from [GLSL Studies](https://github.com/gokayfem/glsl-studies) by Gökay Aydoğan. Both are under the MIT License. Keep [their notices](CREDITS.md) with every copy of this skill. The chapters on building, comparing, rendering on many machines, repair and faults were added after making a 20-second film of a hummingbird with it.
