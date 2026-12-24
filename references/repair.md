# Change, join and take apart a finished film

A finished film rarely needs a new render. This chapter covers small changes, joining films, and the breakdown that shows how a film is built.

## What to keep at first delivery

- The final frames from before the grade, with depth or mist, copied home before the machines are removed. A new grade or tint starts from them.
- A copy of the film without grain and corner falloff, in 12 bits and full color. A repair in a small area starts from it.
- One settings file: light settings from the scene, samples and noise limits per frame range, the finishing recipe, the seeds of the grain, and the encoder settings. In the hummingbird film the sample counts had to be dug out of the session record.
- The saved scene, and a note of which frames came from which version of it.

## Change a small area

1. List every frame in which the changed thing can be seen. Put the joins at a cut, where it is out of sight, or in strong motion blur. If the repair moves an outline, replace the whole shot, or the outline jumps. In a film without cuts, tell the user the price before rendering a long range again.
2. Render one new frame with the old settings and compare it with the old one outside the changed area. Use the same Blender version, seed, samples and denoiser. Averaged over blocks of 8 by 8 pixels and without grain, they should agree to within a fraction of one step of 255. Single pixels may differ by noise.
3. Render only the area that changes, plus a margin.
4. Lay it into the grain-free copy with a soft mask, where both pictures show the same thing. Measure the small difference in glow around the edge and cancel it.
5. Put corner falloff and grain back with the old seeds.
6. Compare the difference outside, on the seam and inside. Then look at the seam at full size, at every join and at the loop.

Rendering sixty-four small areas took about 45 minutes of card time this way, without the packing. Three reviewers could not find the splice.

## Put new frames into a packed film

- Compare the encoder parameter sets of old and new, byte for byte, before cutting. A newer encoder can drop a color tag without a word, so set color tags in the filter chain and check that they arrive.
- Force a key frame at every join, in every size. Whole groups between key frames are packed again. All others can stay as they are: prove that they are bit for bit the old ones.
- Test the splice with stand-in frames before the real ones exist.

## Play films one after another

1. Pack all parts with the same settings.
2. Copy the packed pictures into one file without sound.
3. Join the uncompressed sound and pack it once.
4. Put the two finished streams together. Check that both start at zero, that the length is exact, and that the pictures are the old ones.

Joining pictures and sound in one step shifted the pictures by 21 milliseconds.

## Show how it was built

A breakdown that slices between the film, a clay version and a wireframe proves that a film is a 3D scene.

- Render all versions from the same scene, camera and motion, so that they line up to the pixel. Keep the sound and the timeline of the film.
- Treat clay and wireframe as looks of their own. Clay needs a key light that travels with the camera, a weak sky, and a lamp inside closed spaces. Wireframe needs no lens blur, a short shutter, lines that thin with distance, and dense small parts left out. Say what was left out.
- Add one cheap helper pass that stores distance, the main subject and the viewer's own body. The borders between the versions can then travel through the depth of the scene or stop at a figure.
- Give each shot one readable idea, and keep the hero constant while the world changes. Lay every fourth frame of the whole edit out in order before polishing it: good stills can still make a chaotic sequence.
- Finish the edit on small previews, then let the edit program list which frames of each version it uses. Render only those at full size. The hummingbird cut needed 313 wireframe and 235 clay frames instead of 960.
