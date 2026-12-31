# Wall paint

Eggshell wall paint for Blender and Cycles, smooth, or thick over rough concrete blocks.

This repository has materials only, with no models.

![Four painted block walls: cream, white, pale blue and pale yellow](images/preview.jpg)

## Files

| File | Textures |
|---|---|
| `Wall paint.blend` | None. It works at any distance |

## How to use it

1. Link or append the material you want:

| Material | For |
|---|---|
| **Cream**, **White**, **Pale blue** and **Pale yellow wall paint** | Smooth plaster and board |
| **Cream**, **White**, **Pale blue** and **Pale yellow painted block** | Concrete blocks, with pores that show through |

2. Your model needs a UV map called `UVMap`, where 1 unit is 1 metre.

### Optional: wear and dirt

If your model has these point attributes, from 0 to 1, the material responds to them.

| Attribute | Shows |
|---|---|
| `wear` | Rubbed or scuffed edges |
| `cavity` | Dirt in hollows |
| `grime` | Dirt that is spread out |

**To change it,** append the material and change the settings on its **Wall paint** node: colour, shine, how rough the wall is, scuffs, dirt and tape marks.

Made and tested in Blender 5.3 with Cycles. Older versions haven't been tested.

## Where the look comes from

Paint over concrete block is common in student halls. New York's [residence hall guidelines](https://www.dasny.org/sites/default/files/inline-files/DASNY_College_and_University_Residence_Hall_Design_Guidelines.pdf) recommend it, in semi-gloss or gloss paint. The look was made by eye.

## Changing the design

You don't need any scripts to use this. The one that makes the Blender file is in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring), with those for our other assets.

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None. Nothing here uses any image files.

The picture uses [Block wall](https://github.com/StoryUniverseStudio/block-wall).

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.1:** the script has moved to [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). The materials are the same
- **1.0.0:** first version
