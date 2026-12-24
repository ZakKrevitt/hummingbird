# Rebuilding Squirrel View

Use this path for the original squirrel film or a close fork with its full post pipeline. For a new film follow references/adapt.md and references/production.md to author a project-specific driver. The [pinned source](https://github.com/Zambrini/squirrel-view-opus-5-6/tree/fa49103ac98f76af4641946278794ffd9e3a49cf) contains code only. The last geometry revisions can change the settled nest (README.md:37). All Python line references below are relative to src/.

## Preflight

Work in a fresh directory on a volume with space for geometry, textures, hundreds of multilayer EXRs and 900 PNGs. Keep the source snapshot pristine. Start in a directory containing the pinned checkout named upstream, using zsh. Set PY to an absolute Python 3.13 executable with the listed modules. The original targets Blender 5.1 with Metal. Use isolated background processes because scene.py:67 removes all objects and geo_pile.py:8 resets Blender.

```zsh
set -e
run=$(mktemp -d "$PWD/rebuild.XXXXXXXX")
cp -R upstream/src upstream/make.sh "$run/"
cd "$run"
export PATH="/Applications/Blender.app/Contents/MacOS:$PATH"
export PY="${PY:-$(command -v python3.13)}"
export CYCLES_METAL_GROW_PERCENT=0
"$PY" -c 'import numpy, scipy, numba, cv2, skimage, OpenEXR; assert hasattr(OpenEXR,"File")'
blender -b --factory-startup --python-exit-code 1 --python-expr 'import bpy, numpy, OpenImageIO, PyOpenColorIO; p=bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type="METAL"; p.get_devices(); assert any(d.type=="METAL" for d in p.devices)'
ffmpeg -version
ffprobe -version
df -h .
```

For another backend, change bl.py:101–107 in the working copy before testing. Select only a detected device, fall back to CPU and disable GPU denoising when unavailable. Blender's bundled Python and the host PY are separate. The former needs OpenImageIO for render validation and PyOpenColorIO for the LUT.

## Limited picture test

The following zsh commands preserve the pinned build order in make.sh:1–26. The partial script must sit beside make.sh because it locates src/ relative to itself. This still generates all assets, the rigid-body cache, the performance, the AgX lattice and the sun map. Only the picture sequence is reduced. Use separate directories to keep eight-sample tests out of the final cache.

```zsh
sed -n '1,26p' make.sh | sed 's/blender -b /blender -b --python-exit-code 1 /g' > prepare.zsh
zsh prepare.zsh
for asset in track.npz agx.npz sunmap.exr sunmap_axes.npz; do test -s "build/$asset"; done
blender -b --factory-startup --python-exit-code 1 -P src/render.py -- build/test-exr 597 603 1 8
"$PY" src/post.py build/test-exr build/test-png 600 600 1 1
test -s build/test-png/p0600.png
```

Inspect frame 600 for grip, fur, focus and occlusion. Its six neighbors exercise temporal filtering. For a broader check use a comma-separated first argument such as `48,180,330,600,690,840` followed by `0 1 8` in a fresh EXR directory. Post each selected index separately. Sparse previews lack neighboring frames for cleanup. Measure representative times at final samples and bytes per frame before committing disk or compute. The author's M3 Pro estimate was about four hours for 30 seconds (README.md:33).

## Full build and recovery

From the same run root, run the following. This repeats preparation and overwrites squirrel_view.mp4. Check the log for Python exceptions, zero missing frames and a usable audio peak. Expect 900 decoded video frames at 30 fps, 1920 by 1080, with stereo 48 kHz AAC and about 30 seconds of playback.

```zsh
zsh make.sh
"$PY" -c 'from pathlib import Path; assert all(Path(f"build/frames/p{i:04d}.png").stat().st_size for i in range(900))'
ffprobe -v error -count_frames -show_entries stream=codec_name,width,height,r_frame_rate,nb_read_frames,sample_rate,channels,duration -of json squirrel_view.mp4
```

The renderer (render.py:10–42) assigns 26–56 samples by beat and writes atomic half-float EXRs. Step zero covers every fourth frame first, then fills gaps. Closed eyes may skip EXR generation. Exit 3 means more work after 50 frames or a black-pixel failure that discarded this batch. The shell allows 60 launches. Diagnose repeated failures before retrying. The black threshold can reject intentionally dark scenes. The finisher (post.py:208–219) can report missing inputs without failing. Check decoded video and inspect cuts, contact frames and audio sync.

Re-run only an unchanged build in place. The renderer trusts filenames, even after a change to the scene, track, lens, sample count or materials. Use a new run root for changed inputs. For a grade-only change reuse compatible EXRs and write fresh PNGs. For sound-only changes rerun audio.py and mux using make.sh:33–38.

## Adapting the full pipeline

Keep one timebase across film.py:10,156–177, scene.py:6–7, audio.py:7–24 and make.sh:30–38. The motion solver works at 480 Hz and bakes three samples per frame. Keep the centered 0.42-frame shutter within those quarter-frame offsets. Update both cut guards, the world-time channel, per-beat sample windows, prop transitions, level-of-detail swaps and the crumb fix at scene.py:89–95.

Keep the 21 mm equisolid camera on a 36 mm sensor (stage.py:82–84) in sync with post.py:6–10,32–50. The latter hardcodes the principal point at 960,540. Reprojection uses linear Mist times 250 metres and camera pose, then rejects mismatched depth and exposure-adjusted color. Inspect moving objects for ghosting. Apply AgX only once after linear-light work.

Recompute the fixed sun-space depth map in sunmap.py:7–11 after moving the entrance or sun. Revise the hollow bounds, particle ranges and timed wake, exposure and fade effects in post.py:58–90,124–142,191–207. Preserve the same ground and limb definitions for mesh generation and contacts (world.py, geo_consts.py, film.py:29–52). Update anatomy, IK, contact events, head-relative audio and hardcoded sound cues together.
