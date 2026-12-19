"""Link-preview image for X and LinkedIn: fig09_forecast_vs_structure_rank.png padded with white to 1.91:1.

The post's figure is wider or taller than the 1.91:1 frame X uses for large link cards,
and X crops to fit. Padding keeps the whole figure visible. Nothing is redrawn.

Usage:
    python make_social_card.py      # writes social_card.png next to the post
"""
from pathlib import Path

from PIL import Image

POST = Path(__file__).resolve().parent.parent
RATIO = 1.91

src = Image.open(POST / "fig09_forecast_vs_structure_rank.png").convert("RGB")
w, h = src.size
if w / h > RATIO:
    W, H = w, round(w / RATIO)
else:
    W, H = round(h * RATIO), h
card = Image.new("RGB", (W, H), "white")
card.paste(src, ((W - w) // 2, (H - h) // 2))
card.save(POST / "social_card.png")
print(f"social_card.png {W}x{H}")
