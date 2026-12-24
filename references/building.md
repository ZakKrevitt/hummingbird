# Build the parts so they fit

Read this chapter for every finished film. It keeps parts that were made separately consistent, and it lets the whole film exist from the first hour. With one main object and one builder, keep the contract to a few lines and skip what is said about helpers. The examples come from a 20-second film seen through the eyes of a hummingbird, made with this skill.

## Lay the shared ground first

Write and test these before anyone starts a part:

- Scene setup, the main light, one model for each material that several parts share, copying with variation, a world clock, and a test scene that shows any part under the film's own light. In a forest where every leaf and petal is seen against the sun, all of them share one model of transmission.
- The air, if the film has haze or visible beams. Render one small scene three times: without haze, with a real volume, and with scattering computed inside the surface shaders from a baked depth map of the sun. Choose by picture, noise and time. Keep haze thin and colored, and judge light only in the complete set, because a half-filled one is brighter.
- One launcher that runs Blender in the background with a private profile, its own build folder, and a queue for the graphics card. Never call a factory reset from a script in the artist's own profile. In the hummingbird film that deleted a module of an installed add-on, which had to be restored.

Parts then agree in light and material without being matched afterwards.

## Write one contract

Every builder reads the same file before starting. It fixes:

| Subject | What to write down |
|---|---|
| Scale | Unit, up axis, and real sizes of every part |
| Light | Direction and height of the main light, what fills the shade |
| Lens | Focal length, sensor, and what an f-stop means at this scale |
| Place of a part | Origin, facing axis, attachment points with the clearance they need |
| Interface | Function name, quality setting, returned objects by name, a light version for background copies |
| Motion | What may be animated and how, so that the saved file plays without a script: transforms, shape keys, node values |
| Budget | Triangles, texture size, build time |
| Names | One prefix per part, so nothing collides |
| Files | The one file this builder may change. Faults in shared files are reported, not edited. |
| Target | The reference picture, and the test view that has to match it |
| Known failures | Plastic highlights, one flat color, perfect symmetry, identical copies, veins that look printed on, black shade, noise instead of structure |

## Assemble the whole film with stand-ins

Give every missing part a simple stand-in with the same functions, inputs and attachment points. Build the complete film around them: camera, light, weather, sound, rendering and joining. Swap the real parts in one at a time and compare that beat again. A stand-in that lacks an input the real part must have shows the fault in the interface before the real part arrives.

Give each helper a private copy of the project, one part, the film's real pose as its test view and a time limit. Ask for a picture before and after, and for notes on what the film must change. Merge only after the helper has reported, compare its files once more after merging, then rebuild the whole scene.

## Settle staging and story before surfaces

1. Render every eighth frame small and unlit with Blender's Workbench engine and lay them out as one sheet. The sixty frames of the hummingbird film took four seconds. The sheet showed a character sliding through a flower, a cropped subject, a trunk across the exit and rain that was too dense at speed. If light or shadow carries a beat, add a second sheet of those shots in Cycles with gray materials, the real lamps and few samples.
2. For every passing subject, contact and turn, compute per frame where it is in the picture, how much of the width it fills, how far away it is, and how far the camera turned since the last frame. Require each key subject to be large and still enough to read. If something has to impress, let it arrive, stop, act and leave. A butterfly that crossed 30 cm in 0.6 seconds close to the lens was pure blur. Restaged to stop and snap open, it filled 80 percent of the width.
3. Show this draft to someone new and ask only about story and pace: how long is each key view free to see, does the conflict read, where does nothing new happen. Path and timing come first, because light, props, sound and other actors depend on them.

## Place each hero by the camera it was judged from

Let every part declare the test camera from which it was approved. In the film, compute the part's position so that this camera falls on the film camera at the chosen second: `root = film camera × inverse(test camera) × placement in the test`. The approved view then arrives in the shot unchanged.

After every swap check three things again:

- **The path of the light.** Cast rays from each hero spot and each planned shaft towards the light, sampling large leaves or panels along their whole length. List what is in the way and keep these windows open by rule. A new model changes what blocks light and also what gives shade.
- **The aperture.** Blur on the sensor grows with aperture diameter × |1/distance − 1/focus|. Work it out for everything that must read, starting with the nearest thing in the frame, and set the f-stop per shot. In a miniature the usual shallow setting dissolves near objects and backgrounds alike.
- **The build itself.** When a picture changes without an obvious reason, build the same files twice and compare all objects by number. If both agree, the cause is in the scene.

## Move what is faster than the frame rate

- Choose a rate for wings, wheels or blades that does not land near a whole number of cycles per frame, or they seem to stand still. In a loop, adjust it so that the film holds a whole number of cycles.
- If a very fast part turns into a brown smear although its structure should still read, replace it in that shot with seven to nine faint, sharp copies spread over the exposure, with thin brighter edges. Hide the solid original after all other visibility settings. Allow for the extra render time.
