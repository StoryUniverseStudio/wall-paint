# Wall paint: notes for AI agents

Eggshell wall paint for Blender and Cycles, smooth, or thick over rough concrete blocks. There are no models here. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Wall paint.blend", link=True, relative=False) as (src, dst):
    dst.materials = ['Cream wall paint', 'White wall paint', 'Pale blue wall paint', 'Pale yellow wall paint', 'Cream painted block', 'White painted block', 'Pale blue painted block', 'Pale yellow painted block']
material = dst.materials[0]
```

## What to rely on

- **Materials:** **Cream wall paint**, **White wall paint**, **Pale blue wall paint**, **Pale yellow wall paint**, **Cream painted block**, **White painted block**, **Pale blue painted block**, **Pale yellow painted block**.
- **UVs:** `UVMap`, where 1 unit is 1 metre.
- **Optional point attributes, 0 to 1:** `wear`, `cavity`, `grime`.

## Change it

The script is `wall-paint/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Look at it close up and from a few metres away.
