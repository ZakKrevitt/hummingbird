# Hummingbird

A skill for Claude that directs procedural 3D films in Blender, from the idea through materials, light and motion to the finished render. Every shape, movement and sound is written as Python code and rendered with Cycles. It does not use generative image or video models unless you ask for them.

## What's inside

**The instructions:** [SKILL.md](SKILL.md) is what Claude follows, from reading your brief to delivering the film.

**The detailed chapters:**

- [Subjects](references/subjects.md): turn a subject into a moving system, with worked examples
- [Materials](references/materials.md): choose a surface by the light it returns
- [Rendering](references/rendering.md): light, lens, shutter, mist, sampling and color in Cycles
- [Production](references/production.md): go from a brief to a film you can rebuild, test and revise
- [Shaders](references/shaders.md): find a visual technique and carry it into a shot
- [New films from Squirrel View](references/adapt.md): which parts of the original code to reuse, and how
- [Rebuilding Squirrel View](references/upstream.md): render the original film yourself

**The shader library:** the [shader index](references/shader-index.md) lists 1,000 studies by subject, from feathers and dew to rust and smoke. The [search script](references/shader_lookup.py) finds them by effect. The shader code itself lives in [GLSL Studies](https://github.com/gokayfem/glsl-studies), and every result links to its source there.

**A project template:** [film.json](assets/film.json) holds the brief, the timing and the delivery settings of one film.

## Install

```bash
git clone https://github.com/ZakKrevitt/hummingbird ~/.claude/skills/hummingbird
```

Planning, storyboards and code work without anything else. Rendering needs [Blender](https://www.blender.org) and [FFmpeg](https://ffmpeg.org).

## Use

Start it in Claude Code with a sentence, a reference picture or an existing Blender project:

```text
/hummingbird a 20-second film through the eyes of a hummingbird, in a cloud forest just after rain
```

Say how far to go: a plan, a storyboard, a preview or the finished film.

Search the shader library yourself:

```bash
python3 ~/.claude/skills/hummingbird/references/shader_lookup.py "wet leaf"
```

## Credits

This skill stands on the work of two people:

- [Squirrel View](https://github.com/Zambrini/squirrel-view-opus-5-6) by [Zambrini](https://github.com/Zambrini), a 30-second film through the eyes of a red squirrel, made entirely with code. The skill's way of working comes from that project.
- [GLSL Studies](https://github.com/gokayfem/glsl-studies) by [Gökay Aydoğan](https://github.com/gokayfem), 1,000 procedural graphics studies. The shader index lists all of them, so Claude can find a fitting one and translate it into a Blender material.

Both are published under the MIT License. Their notices are in [CREDITS.md](CREDITS.md). If you like this skill, give the two originals a star.
