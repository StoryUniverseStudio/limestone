# Limestone

Blue-grey layered limestone for Blender and Cycles, with thin beds, fossils and smoke stains.

This repository has materials only, with no models.

![Close-up of a block and a slab with fossils](images/preview.jpg)

## Files

| File | Textures |
|---|---|
| `Limestone.blend` | None. It works at any distance |

## How to use it

1. Link or append the material you want:

| Material | For |
|---|---|
| **Limestone** | Weathered, pale blue-grey |
| **Fresh limestone** | Newly split, darker and bluer |
| **Buff limestone** | Warmer and browner |

2. Give your model a UV map called `UVMap`, scaled so that 1 UV unit is 1 metre.

It's made for [Limestone block](https://github.com/StoryUniverseStudio/limestone-block), which tells it where the layers and shells are. On other models it still works, without those.

![All three colours](images/blocks.jpg)

### Optional: wear and dirt

If your model has these point attributes, from 0 to 1, the material responds to them. Without them, it looks clean.

| Attribute | Shows |
|---|---|
| `wear` | Rubbed places |
| `cavity` | Dark cracks and joints |
| `grime` | Dirt |
| `bed` | 1 on the flat top and underside, 0 on the layered sides |
| `shell` | Fossil shells |
| `damp` | Darker, wetter stone |
| `soot` | Smoke stains. The stone still shows through |

**To change its colour,** append it and change the node labelled **Stone colour**.

Made and tested in Blender 5.3 with Cycles. Older versions haven't been tested.

## Changing the design

You don't need any scripts to use this. The one that makes the Blender file is in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring), with those for our other assets.

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None. No images or other people's work were used. Everything is made with Blender's own noise and patterns.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.1:** the script has moved to [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). The materials are the same
- **1.0.0:** first version
