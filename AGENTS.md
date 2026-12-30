# Wall paint: notes for AI agents

Eggshell wall paint for Blender and Cycles, smooth, or thick over rough concrete blocks. There are no models here. `README.md` explains it to people. This file covers what you need to use or change it.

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

1. Edit `LOOKS` or the node group in `source/build.py`. It makes the `.blend` file, so don't edit that by hand.
2. Rebuild:
   ```
   blender -b --factory-startup --python-exit-code 1 -P source/build.py
   ```
3. Look at it close up and from a few metres away.

- Keep the material and attribute names the same, because other scenes use them by name.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
