# Limestone: notes for AI agents

Blue-grey layered limestone for Blender and Cycles, with thin beds, fossils and smoke stains. There are no models here. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Limestone.blend", link=True, relative=False) as (src, dst):
    dst.materials = ['Limestone', 'Fresh limestone', 'Buff limestone']
material = dst.materials[0]
```

## What to rely on

- **Materials:** **Limestone**, **Fresh limestone**, **Buff limestone**.
- **UVs:** it reads a UV map called `UVMap`, where 1 unit is 1 metre.
- **Optional point attributes, 0 to 1:** `wear`, `cavity`, `grime`, `bed`, `shell`, `damp`, `soot`.
- **Colour:** an RGB node named `Stone colour`. A linked material can't be changed, so append it first.
- **Layers** run along the object's Z axis where `bed` is 0.
- **Variation comes from Object Info > Random,** so every block is slightly different.

## Change it

The script is `limestone/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Look at it close up and from a few metres away.
