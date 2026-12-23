"""Genera le icone PWA per Colora con me (solo a tempo di sviluppo)."""
from PIL import Image, ImageDraw

def icon(size):
    s = size * 4  # supersampling
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # sfondo arrotondato
    d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * 0.22), fill=(255, 107, 107, 255))
    # foglio bianco
    pad = int(s * 0.16)
    d.rounded_rectangle([pad, pad, s - pad, s - pad], radius=int(s * 0.06),
                        fill=(255, 255, 255, 255), outline=(29, 29, 31, 255), width=int(s * 0.022))
    # macchina disegnata a linee nere
    u = s / 100
    def line(pts, w=3.2, fill=(29, 29, 31, 255), joint="curve"):
        d.line([(x * u, y * u) for x, y in pts], fill=fill, width=int(w * u), joint=joint)
    # corpo
    line([(24, 63), (26, 52), (36, 49), (44, 38), (64, 38), (72, 49), (78, 52), (79, 63), (24, 63)], 3.4)
    line([(44, 49), (48, 41), (61, 41), (67, 49), (44, 49)], 3.0)
    # ruote
    for cx in (36, 68):
        r = 7 * u
        d.ellipse([cx * u - r, 64 * u - r, cx * u + r, 64 * u + r],
                  outline=(29, 29, 31, 255), width=int(3.2 * u))
        r2 = 2.6 * u
        d.ellipse([cx * u - r2, 64 * u - r2, cx * u + r2, 64 * u + r2],
                  fill=(255, 209, 102, 255))
    # macchie di colore (pennellate)
    d.ellipse([32 * u, 53 * u, 42 * u, 60 * u], fill=(6, 214, 160, 230))
    d.ellipse([50 * u, 53 * u, 60 * u, 60 * u], fill=(76, 201, 240, 230))
    d.ellipse([65 * u, 53 * u, 74 * u, 60 * u], fill=(255, 209, 102, 230))
    # matita colorata in basso a destra
    line([(62, 84), (85, 61)], w=6, fill=(255, 107, 107, 255))
    line([(62, 84), (70, 86)], w=6, fill=(255, 209, 102, 255))
    line([(62, 84), (67, 81)], w=4, fill=(29, 29, 31, 255))
    return img.resize((size, size), Image.Resampling.LANCZOS)

for sz, name in [(192, "icon-192.png"), (512, "icon-512.png"), (180, "apple-touch-icon.png")]:
    icon(sz).save(f"/Users/simonemarramao/disegni-da-colorare/assets/icons/{name}")
print("icone create")
