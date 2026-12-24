# Squirrel Genius

A skill for Claude that directs procedural 3D films in Blender, from the idea through materials, light and motion to the finished render. Every shape, movement and sound is written as Python code and rendered with Cycles. It does not use generative image or video models unless you ask for them.

## Credits

This skill stands on the work of two people:

- [Squirrel View](https://github.com/Zambrini/squirrel-view-opus-5-6) by [Zambrini](https://github.com/Zambrini), a 30-second film through the eyes of a red squirrel, made entirely with code. The skill's way of working comes from that project.
- [GLSL Studies](https://github.com/gokayfem/glsl-studies) by [Gökay Aydoğan](https://github.com/gokayfem), 1,000 procedural graphics studies. The skill's shader index lists all of them, so Claude can find a fitting one and translate it into a Blender material.

Both are published under the MIT License. Their notices are in [CREDITS.md](skills/cycles-director/CREDITS.md). If you like this skill, give the two originals a star.

## Install

```bash
git clone https://github.com/ZakKrevitt/squirrel-genius
mkdir -p ~/.claude/skills
cp -R squirrel-genius/skills/cycles-director ~/.claude/skills/squirrel-genius
```

Planning, storyboards and code work without anything else. Rendering needs [Blender](https://www.blender.org) and [FFmpeg](https://ffmpeg.org).

## Use

Start it in Claude Code with a sentence, a reference picture or an existing Blender project:

```text
/squirrel-genius a 20-second film through the eyes of a hummingbird, in a cloud forest just after rain
```

Say how far to go: a plan, a storyboard, a preview or the finished film.
