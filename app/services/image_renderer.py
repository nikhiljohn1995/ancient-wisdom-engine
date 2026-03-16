from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import uuid

OUTPUT_DIR = Path("app/generated")


class ImageRenderer:
    def render(self, text):
        img = Image.new("RGB", (1080, 1080), color=(20, 20, 20))
        draw = ImageDraw.Draw(img)

        try:
            font = ImageFont.truetype("arial.ttf", 50)
        except Exception:
            font = ImageFont.load_default()

        draw.text((100, 400), text[:200], fill=(255, 255, 255), font=font)

        filename = f"{uuid.uuid4().hex}.png"
        path = OUTPUT_DIR / filename
        img.save(path)

        return str(path)