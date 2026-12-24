# Compare pictures before deciding

Most of the quality of a film comes from putting two pictures beside each other and naming the difference. A picture that looks good alone often fails beside its reference, and a look that passes in a small test can fail at full size. This chapter says what to put beside what, when to do it, and how to decide.

![Storyboard panels on the left, finished frames on the right](../assets/comparisons/reference-and-render.jpg)

Three pairs from the hummingbird film: the storyboard panel on the left, the finished frame on the right. [All nine pairs](../assets/comparisons/nine-panels.jpg) also show where the film leaves its storyboard. The chase is paler and has less rain than its panel, and a blue butterfly stands in front of the valley because the written brief asked for it.

## Turn reference pictures into numbers

1. Decide what each picture is for: a shot, an object or a style. Ask the user if it is not clear. Only a shot gets a second of the film and a camera. For an object, write down proportions, parts and materials. For a style, write down the range from dark to light, the color families, how soft the edges are, and grain or paper, and compare every shot with it.
2. Cut every storyboard into single pictures, one per shot. Give each a short, lasting name and tie it to one second of the film and one test frame. Use the name in files, code and notes.
3. Write one view per shot, as data: camera position and direction, roll, lens, aperture, focus distance, direction of the light, size of the main subject as a share of the frame, what lies in front and behind, what is sharp, and the material cues. "The drop fills 43 percent of the frame height, 3.6 cm from the eye" can be tested. "A big shiny drop" cannot.
4. Where the story allows it, keep one object of known size and place in every shot as a ruler.
5. Say for each picture what has to match. For a shot that is material, color, light and composition, but not exact shapes and pixels. For an object or a style it is only what the user chose the picture for, such as the paper of a lantern.
6. Decide which source wins when picture and text disagree. In the hummingbird film the panels ruled the look and the text ruled timing and physics.
7. Keep a short list of every place where the film leaves the reference, and why. Show it with the final comparison.

A reference steers the look. It never becomes a texture, a backdrop or a stand-in for geometry. Pictures the user supplied stay private unless the user wants them published.

## Work beside the reference

- Let the test render write a second picture by itself: render and reference side by side at the same height. Allow a crop of any part at full detail, and a sheet of six views around an object, so that it is not only right from one side.
- In each round, write down the three most visible differences. Fix only those, render, and compare again. Plan 8 to 25 rounds for a main subject. With a deadline, set the hour at which the rounds end, spend them on the subject of the key moment, and take the best version so far.
- Go from large to small: staging, light, color, material, fine detail.
- If the look is made in the finishing step, such as a print, ink or a tinted photograph, build that step first and pass every test render through it before comparing.
- Return to the reference after every large change, and once more with finished frames at full size. The hummingbird film is seen through the bird's eyes, so its wings reach into the frame. They passed as "close to the storyboard" until new reviewers said that they looked like varnished wood.
- Stop when someone who has not seen the earlier rounds believes material and shape at film size, not when the code runs.

When a color or a brightness feels wrong, measure it. Shrink render and reference to the same small size and compute the same values for both: brightness at 5, 25, 50, 75 and 95 percent, mean red, green and blue, and the hue, saturation and share of the main color family. Change only the value that is off. In one frame the brightness and the share of green were right, and only the hue was not: 63 degrees against 76. Do this for all panels at once, because the errors go in different directions.

## Compare versions of a look

![Two blocks of three versions over three moments](../assets/comparisons/versions.jpg)

Versions in columns, moments in rows. In the left block all three versions show patches with the same outline, so the cause was not the value being tuned. It was the shape of the lens opening. In the right block that is cured. Now the versions differ, and one can choose.

- Keep every adjustable value of a look in one table. A version is then a short list of overrides, not an edit.
- Render three versions that differ in one idea, over three to five moments, from the same saved scene with the same crop, light and samples. Make the steps large enough to see.
- Include the moment where the look is at its worst, not only one where it is fine.
- Write the chosen values and the reason back into the table at once.
- If all versions share a fault, stop tuning that value. Switch off one suspected light, surface or lens effect at a time until the fault goes.
- If a change seems to do nothing, exaggerate it once and make sure that the picture changes. Animation keys, wrong names and cached data can restore the old value.
- Build each sheet from an explicit list of files, never from a name pattern, and refuse to build it while one is missing. Note the order of columns and rows. Check that the crop still contains the place in question.

## Lock a look only after four checks

![A whole frame made smaller, and its pool cropped at full size](../assets/comparisons/small-and-full-size.jpg)

One frame, seen two ways. On the left the whole frame is shrunk, and the highlights are easy to overlook. On the right its pool is cropped at full size, and they look like scraps of torn paper.

1. **The full scene.** Search for a look in a light test scene, but approve it in the complete one, with the final light and lens and enough samples that noise hides nothing. Anything shiny or clear shows its surroundings, so missing surroundings change the result. Look once more when the final samples are chosen.
2. **A crop at delivery size,** pixel for pixel, beside the last approved picture.
3. **Frames in a row.** Five to nine consecutive frames of the same crop, at every place where the look occurs. Reject patches that jump or change shape, even if every single picture is beautiful.
4. **The whole frame,** to see whether the look pulls the eye away from the story.

Take the test frames from the list of events: one at every contact, one shortly after it, one in the calm between. Frames picked by eye miss the contact itself.

## Look at every finished frame

![One crop from 21 consecutive frames](../assets/comparisons/frames-in-a-row.jpg)

The same crop from 21 consecutive frames, in order. The white patch in the first picture of the last row lives for a single frame. The chosen test stills had missed it.

Lay finished frames on one sheet in order while the rest still renders. Then let a script go through all of them.

## Put a number beside the eye

| Question | How to measure it |
|---|---|
| Does something switch on or off? | For every pixel, measure how far it lies outside the range of the same pixel in the frame before and after. Average that over tiles, 40 pixels wide at a frame width of 1920, and list the worst tiles. Print the camera movement beside it. |
| Does a highlight flash? | Find the largest connected bright patch in each frame. Flag it if it is large and neither neighboring frame has a patch of at least a quarter of its size near that place. |
| Do highlights hold still? | Mark them with a soft brightness threshold. Divide the summed change between two frames by the mean of the two sums. At 0 they stand still, at 2 nothing stayed in place. |
| Is a repair invisible? | Compare with the old picture, both without grain, in blocks of 8 by 8 pixels: outside the change, on its soft edge, and inside. Report the worst block, and look for one even offset. |
| Does every start of the renderer agree? | Compare finished frames with small versions from a fresh start, tile by tile. |
| Are there bands? | Count the steps in a smooth gradient after packing, not before. |
| Are the samples enough? | Compare finished frames with half and with double the samples at full size. |

- Measure small places. In an average over the whole frame, a leaf that switches between light and dark disappears.
- Try every new measure on a film that is already approved and on a known fault. If it flags the good film or misses the fault, correct the measure.
- A flagged frame is a question, not a verdict. Look at it with its neighbors. Fast moves and turning points raise the numbers without any fault.
- Take the limit from an approved film, or from a stretch of the draft that you have looked at and found clean. Do not start the final render until the numbers pass.
- Numbers also clear a suspicion. A clay version looked darker beside its preview, but the brightness was the same to half a step of 255. Only a color tag was missing.

## Compare a repair

![A petal edge before and after](../assets/comparisons/before-and-after.jpg)

Before above, after below, two frames each at full size. The dark ticks along the edge are gone. A small dark fold at the lower edge of the lower left picture is still there, and the sheet shows it.

Use the same crop and the same frames, old above new, in more than one frame. [Repair](repair.md) covers how to lay the new area into the finished film.

## Ask someone who has not seen the work

- Do it with the draft, before the final render starts, and again with finished frames.
- Give reviewers the frames, the brief and the reference pictures, and nothing about how anything was made. If agents do it, start fresh ones.
- Give each reviewer one question: story and pace, match with the reference, motion and continuity, or belief in the materials. Split a longer film by time as well.
- Every finding names a frame, a place, how bad it is and how visible. Check each one yourself before acting on it, because a reviewer can be wrong too.
- Do not let the maker of a surface be the only one who approves it.
