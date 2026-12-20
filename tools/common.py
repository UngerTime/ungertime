"""Shared helpers for the profile's SVG generators."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAND = os.path.join(ROOT, "assets", "brand")

# System font stacks only: SVGs shown through <img> on GitHub cannot load web fonts.
SANS = "'Segoe UI Variable Display','Segoe UI',-apple-system,BlinkMacSystemFont,'Inter','Helvetica Neue',Arial,sans-serif"
PLAIN = "'Figtree','Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"
MONO = "'IBM Plex Mono',ui-monospace,'Cascadia Code','SF Mono',Menlo,Consolas,monospace"

# Yellow Sun Software tokens (Steel palette, dark scheme) from yss-web/src/styles/tokens.css.
YSS = {
    "primary": "#9ccaff",
    "primary_container": "#00497b",
    "secondary": "#bac8db",
    "tertiary": "#fabd00",
    "success": "#74d9b3",
    "error": "#ffb2b7",
    "surface": "#15181c",
    "on_surface": "#e6e8ee",
    "on_surface_variant": "#c6ccd7",
    "surface_lowest": "#0e1115",
    "surface_low": "#1d2024",
    "surface_container": "#23262a",
    "surface_high": "#2d3135",
    "surface_highest": "#36393e",
    "outline": "#9096a1",
    "outline_variant": "#414750",
    "steel": "#205A8C",
    "sun": "#FFC425",
    "sun_light": "#FFD34A",
    "red": "#8B0C03",
    "ink": "#231F20",
}

REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def inline_svg(name, x, y, height=None, width=None, prefix="b", extra=""):
    """Inline a brand SVG as a nested <svg>, so it renders inside an <img>-embedded SVG."""
    with open(os.path.join(BRAND, name), encoding="utf-8") as f:
        src = f.read()
    vb = re.search(r'viewBox="([^"]+)"', src).group(1)
    vx, vy, vw, vh = (float(v) for v in vb.split())
    inner = src[src.index(">", src.index("<svg")) + 1 : src.rindex("</svg>")]
    inner = re.sub(r"<title[^>]*>.*?</title>", "", inner, flags=re.S)
    inner = re.sub(r'id="([^"]+)"', lambda m: f'id="{prefix}-{m.group(1)}"', inner)
    inner = re.sub(r"url\(#([^)]+)\)", lambda m: f"url(#{prefix}-{m.group(1)})", inner)
    if height is not None:
        width = height * vw / vh
    else:
        height = width * vh / vw
    return (
        f'<svg x="{x:.1f}" y="{y:.1f}" width="{width:.1f}" height="{height:.1f}" '
        f'viewBox="{vb}" overflow="visible" {extra}>{inner}</svg>'
    )


def write(rel, content):
    path = os.path.join(ROOT, "assets", rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", rel, len(content), "bytes")
