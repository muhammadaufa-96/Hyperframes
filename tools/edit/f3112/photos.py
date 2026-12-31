"""31/12: his 2026 photos -> 1080x1920 stills (story, team) and white-border prints (family/travel pile). Clients' names, company signs and other people's faces in the corporate photos are blurred.
usage: $HEIF photos.py   (Pillow + pillow-heif) f3112/med/raw -> assets/footage/f3112/ph_*.jpg, pr_*.png"""
import glob
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import pillow_heif; pillow_heif.register_heif_opener()
R = "/home/user/Hyperframes/f3112/med/raw/"; O = "/home/user/Hyperframes/assets/footage/f3112/"
FULL = {  # name: (file, crop centre x 0-1, [blur boxes in output px, ellipse], zoom)
    "corp1": ("ef7d030b*", .48, [], 1), "corp2": ("IMG_3972*", .64, [], 1), "ca2": ("IMG_4088*", .4, [], 1), "corp3": ("af6dbaf6*", .76, [], 1),
    "down": ("IMG_5980*", .66, [], 1), "up1": ("IMG_4423*", .5, [], 1.35), "up2": ("IMG_4396*", .37, [], 1), "up3": ("IMG_8051*", .5, [], 1),
    "tim1": ("IMG_7773*", .45, [], 1), "tim2": ("IMG_7589*", .5, [], 1)}
PRINT = {"feb": "f67a2c69*", "mac": "IMG_6485*", "apr": "IMG_7508*", "jul": "IMG_1751*", "ogs1": "IMG_2381*", "nov": "IMG_6148*", "dis1": "IMG_7882*", "dis2": "VZ261212*"}
try: from photoblur import BOX
except ImportError: BOX = {}


def load(p): return ImageOps.exif_transpose(Image.open(glob.glob(R + p)[0])).convert("RGB")


def blur(im, boxes):
    for x0, y0, x1, y1, *k in boxes:
        m = Image.new("L", im.size, 0); d = ImageDraw.Draw(m); (d.rounded_rectangle if k else d.ellipse)((x0, y0, x1, y1), *([14] if k else []), fill=255)
        im = Image.composite(im.filter(ImageFilter.GaussianBlur(26)), im, m.filter(ImageFilter.GaussianBlur(7)))
    return im


if __name__ == "__main__":
    for n, (p, cx, _, z) in FULL.items():
        im = load(p); w, h = im.size; ch = h / z; cw = ch * 9 / 16; x = min(max(0, w * cx - cw / 2), w - cw); y = h - ch if z > 1 else 0
        im = im.crop((int(x), int(y), int(x + cw), int(y + ch))).resize((1080, 1920), Image.LANCZOS); blur(im, BOX.get(n, [])).save(f"{O}ph_{n}.jpg", quality=90)
    for n, p in PRINT.items():
        im = load(p); im.thumbnail((980, 1100) if im.width > im.height else (840, 1120), Image.LANCZOS)
        c = Image.new("RGB", (im.width + 44, im.height + 44), "#f7f4ec"); c.paste(im, (22, 22)); c.save(f"{O}pr_{n}.jpg", quality=90); print(n, c.size)
    im = load("IMG_4077*"); bg = im.resize((2560, 1920)).crop((740, 0, 1820, 1920)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * .5))      # six people: keep the whole width
    im = im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS); bg.paste(im, (0, 800 - im.height // 2)); bg.save(f"{O}ph_ca1.jpg", quality=90)
