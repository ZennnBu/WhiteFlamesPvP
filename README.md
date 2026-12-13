# White Flames PvP

A white-and-silver Minecraft Java PvP resource-pack project.

## Included in this foundation
- Resource-pack metadata for the Java 26.1 target.
- A GitHub Actions workflow that packages the repository as a ZIP artifact.
- Asset folders reserved for white/silver Netherite armor and PvP item textures.

## Design brief
- Keep the vanilla Netherite sword texture unchanged.
- White enchantment glint is a planned client-compatible visual feature.
- White flame aura around held weapons is a planned feature; a true aura around a held item may need OptiFine/CIT or a client mod because a vanilla resource pack cannot freely render a 3D animated aura around an item.
- Netherite armor should use a white/silver palette.

## Build
GitHub Actions runs on pushes and packages the pack into a downloadable ZIP.
