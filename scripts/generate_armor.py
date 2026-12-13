#!/usr/bin/env python3
"""Generate a white/silver Netherite armor palette from the selected vanilla client JAR."""
import argparse
import io
import json
import urllib.request
import zipfile
from pathlib import Path

MANIFEST_URL = "https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"
OUTPUT = Path("assets/minecraft/textures/models/armor")
ARMOR_FILES = ("netherite_layer_1.png", "netherite_layer_2.png")


def fetch_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": "WhiteFlamesPvP-build/1.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def fetch_bytes(url):
    request = urllib.request.Request(url, headers={"User-Agent": "WhiteFlamesPvP-build/1.0"})
    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read()


def recolor_png(source, destination):
    try:
        from PIL import Image, ImageOps
    except ImportError as exc:
        raise SystemExit("Pillow is required. Install it with: python -m pip install Pillow") from exc

    image = Image.open(io.BytesIO(source)).convert("RGBA")
    alpha = image.getchannel("A")
    luminance = ImageOps.grayscale(image.convert("RGB"))
    # Preserve vanilla shading and transparency while shifting the palette to silver.
    silver = ImageOps.colorize(
        luminance,
        black="#252B34",
        white="#F4F7FA",
        blackpoint=0,
        whitepoint=255,
    ).convert("RGBA")
    silver.putalpha(alpha)
    destination.parent.mkdir(parents=True, exist_ok=True)
    silver.save(destination, format="PNG")
    print(f"Generated {destination} ({image.width}x{image.height})")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", default="26.1", help="Minecraft Java version (default: 26.1)")
    args = parser.parse_args()

    manifest = fetch_json(MANIFEST_URL)
    version = next((entry for entry in manifest["versions"] if entry["id"] == args.version), None)
    if version is None:
        raise SystemExit(f"Minecraft Java {args.version} was not found in Mojang's version manifest.")

    version_data = fetch_json(version["url"])
    client_jar = fetch_bytes(version_data["downloads"]["client"]["url"])

    with zipfile.ZipFile(io.BytesIO(client_jar)) as jar:
        names = set(jar.namelist())
        for filename in ARMOR_FILES:
            path = f"assets/minecraft/textures/models/armor/{filename}"
            if path not in names:
                raise SystemExit(f"Vanilla armor texture not found in {args.version}: {path}")
            recolor_png(jar.read(path), OUTPUT / filename)

    print(f"White/silver Netherite armor generated from Minecraft Java {args.version}.")


if __name__ == "__main__":
    main()
