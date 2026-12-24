"""Search the bundled GLSL Studies snapshot. Standard library only. No downloads or rendering."""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
INDEX = next((p for p in (HERE / "shader-index.md", HERE.parent / "references" / "shader-index.md") if p.is_file()), None)
SOURCE = "https://github.com/gokayfem/glsl-studies/blob/"
GROUPS = """
iridescent iridescence interference dichroic anodized
feather feathers plumage barbule barbules
fur fuzz fibre fiber strands fibres fibers
brushed machined lathe turned
metal metalwork metals metallic
powder pollen dust granular
water rain raindrop droplets droplet dew
splash ripples ripple waves
cloth fabric textile textiles weave knit
flower petals bloom petal blossom
plant plants foliage leaf leaves
concrete architecture architectural facade construction
smoke fog haze mist shaft
flock flocking murmuration swarm
gear gears gearwheel meshing
rust corrosion weathering
neon plasma glow
motion locomotion
refraction glass dielectric refract
scattering scatter translucency translucent
backlit backlight translucency translucent
rotor blades iris
crowd collective swarm
clockwork clock gear watch
"""

def tokens(value):
    value = re.sub(r"([a-z])([A-Z])", r"\1 \2", value)
    return re.findall(r"[a-z]+|[0-9]+", value.lower())

def records():
    if INDEX is None:
        raise SystemExit("Missing shader-index.md. Keep the catalog and helper together.")
    body = INDEX.read_text(encoding="utf-8")
    rev = re.search(r"Revision .([0-9a-f]{40}).", body)
    rows = [line.split("\t", 1) for line in body.splitlines() if ".glsl\t" in line]
    if not rev or len(rows) != 1000 or len({p for p, _ in rows}) != 1000:
        raise SystemExit("Incomplete or changed index. Check the snapshot before relying on its results.")
    if any(not re.fullmatch(r"[\w/-]+\.glsl", p) or p.startswith("/") for p, _ in rows):
        raise SystemExit("Unexpected study path.")
    return rev[1], rows

def lookup(query, group="", limit=6):
    revision, rows = records()
    terms = list(dict.fromkeys(tokens(query)))
    families = [set(line.split()) for line in GROUPS.splitlines()]
    alternatives = {t: set().union(*(s for s in families if t in s)) for t in terms}
    candidates = []
    for path, title in rows:
        if group and not path.startswith(group.rstrip("/") + "/"):
            continue
        words = set(tokens(title + " " + Path(path).stem))
        section = set(tokens(str(Path(path).parent)))
        points = sum(10 if t in words else 4 if alternatives[t] & words else
                     3 if t in section else 1 if alternatives[t] & section else 0 for t in terms)
        if terms and not points:
            continue
        if query and query.casefold() in path.casefold().split("/")[:-1]:
            points += 50
        if terms and " ".join(terms) in " ".join(tokens(title)):
            points += 20
        if query and (query.casefold() == title.casefold() or query == path):
            points += 100
        candidates.append((-points, path, title))
    for _, path, title in sorted(candidates)[:limit]:
        items = [path]
        if path == "showcases/sdf2d/fn-121-jfaStep2D.glsl":
            items.append(path[:-5] + "-buffer-a.glsl")
        yield dict(title=title, path=path, revision=revision,
                   sources=[SOURCE + revision + "/" + quote(item) for item in items])

if __name__ == "__main__":
    cmd = argparse.ArgumentParser(description=__doc__)
    cmd.add_argument("keywords", nargs="*")
    cmd.add_argument("--group", default="", help="Path prefix such as metals or showcases/shading")
    cmd.add_argument("--limit", type=int, default=6)
    cmd.add_argument("--json", action="store_true")
    args = cmd.parse_args()
    if not (args.keywords or args.group) or not 1 <= args.limit <= 1000:
        cmd.error("Provide keywords or --group and a limit between 1 and 1000.")
    hits = list(lookup(" ".join(args.keywords), args.group, args.limit))
    if args.json:
        print(json.dumps(hits, ensure_ascii=False, indent=2))
    elif hits:
        for hit in hits:
            print(hit["title"], hit["path"], *hit["sources"], sep="\n  ")
    else:
        print("No matches. Try a material, optical behavior or mechanism.", file=sys.stderr)
