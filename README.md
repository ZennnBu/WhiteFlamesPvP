# White Flames PvP

A white-and-silver Minecraft Java resource-pack project.

## Included
- White/silver Netherite armor texture generation for the standard armor layers.
- Existing white enchantment-glint texture assets.
- GitHub Actions ZIP packaging, with the armor recolor generated from the selected vanilla client version.

## Armor style
- Preserve the original vanilla Netherite armor UV layout, shading, and transparency.
- Shift the armor palette to dark graphite shadows, cool silver midtones, and bright white highlights.
- Keep the texture pixelated and compatible with the source texture dimensions.

## Build
Every push to `main` runs the packaging workflow. GitHub Actions:
1. Downloads the selected Minecraft Java client assets.
2. Generates the white/silver Netherite armor textures.
3. Packages `pack.mcmeta` and `assets/` into `WhiteFlamesPvP.zip`.
4. Uploads the ZIP as the `WhiteFlamesPvP` workflow artifact.

To choose a Minecraft version manually, open **Actions → Package Resource Pack → Run workflow** and enter the version (default: `26.1`).

## Notes
- The armor generator uses Mojang's version manifest and client download at build time; no local PC is required.
- The white glint texture is included, but its exact in-game color should still be checked in the target Minecraft client because rendering shaders can affect the visible tint.
