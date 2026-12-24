# Faults and their causes

Look here first when a frame is wrong. Two habits save the most time:

- **Ask the scene what is there.** Build a small tool that takes a frame and a place in the picture and names every object along that line of sight, including those the camera does not see. Then hide the named objects one by one. Do not change materials on a guess.
- **Check that a test took effect.** Set the value to an extreme once, or subtract the test from the original. Animation keys, cached data and drivers can overwrite a setting. If nothing visible changed, the test is invalid until proven otherwise. If a strong change leaves the fault in the same shape, the cause is somewhere else.

## Light and surface

| What you see | Likely cause | Cure |
|---|---|---|
| Highlights on a liquid like scraps of torn paper | The mirrored light is far brighter than white, so its soft edge is cut off | Judge its strength after exposure. Make it just brighter than white, and wider. |
| Highlights keep the same outline however small the light is | The lens opening is seen in the reflection of far light | Work out part of the reflection from the middle of the lens |
| One large white patch for one to three frames | A flat piece of a wave mirrors the whole light at once | Find such frames by script and dim that light in them, more for larger patches |
| A closed bright ring where something touches a liquid | The mirrored light comes from all sides | Light it from one side, so that the raised edge shows a crescent |
| Corners in a calm liquid | Its surface comes from noise on a grid | Use a few long sine waves |
| Dark ragged patches in a clear liquid or glass | The surface faces away from the viewer | Turn the normals and check both sides |
| Wet leaves turn milky | One bright reflection was added for all surfaces | Compute the mirror direction, put a soft light there that only reflections see, and link it to the wet objects alone |
| One leaf or patch switches between lit and dark | Cycles 5.2 can lose a lamp that several light linking groups share, differently at every start | Give every group its own lamps |
| A trimmed test scene is far too bright | A lamp that lit only certain objects lights everything once those are gone | Remove such lamps with their objects |
| The glow in a petal or a sunbeam is gone after a model was swapped | The new model stands in the light, or no longer gives shade | Trace what lies between light and subject before and after |
| Feathers or fibers look like varnished wood | Long motion blur smears the strands, a strong warm lamp behind turns them gold, and random dents and splits draw torn lines | Shorten the blur of that part, weaken the lamp, even the outline, lower the relief, and let the background show through |

The first four cures made the liquid in the hummingbird film better, not perfect. In the finished film about a third of the highlight area in one flower, and a quarter in the other, still lives for a single frame.

## Shape and motion

| What you see | Likely cause | Cure |
|---|---|---|
| A stem or branch ends in the air | It was built for another view | Let it run on out of the picture |
| A round trunk or stem has corners | Too few segments for its closest distance | Refine only what comes close |
| A subject that should impress is a blur | It crosses the frame without stopping | Let it arrive, stop, act and leave |
| Wings or wheels seem to stand still | The rate is close to a whole number of cycles per frame | Change the rate |
| Everything near the lens dissolves | An f-stop meant for full scale is used in a miniature | Set it from the nearest thing that must read |
| Ripples flicker | One swing lasts only two or three frames | Slow the clock of the simulation or raise the damping |

## Files and sound

| What you see or hear | Likely cause | Cure |
|---|---|---|
| Bands in a smooth sky | The preview has too few colors | Look at the film itself before changing it |
| The same film looks paler or darker in one player | A color tag is missing | Compare the decoded values, then set the tag |
| Crackle in slow motion | Short sounds kept their normal length | Stretch and soften each sound with the clock |
| Clicks although the mix looks right | A hard edge in a single layer | Search each layer on its own |
