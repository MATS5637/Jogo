from pathlib import Path
from collections import deque
import wave

import numpy as np
from PIL import Image, ImageFilter


ROOT = Path(__file__).resolve().parents[1]
DOWNLOADS = Path.home() / "Downloads"
OUT = ROOT / "game" / "images" / "phone"
OUT.mkdir(parents=True, exist_ok=True)

scene_path = DOWNLOADS / "Celular em Quarto Aconchegante ao Entardecer.png"
kit_path = DOWNLOADS / "Kit UI de Smartphone em Tons Sombrios.png"

scene = Image.open(scene_path).convert("RGB")
pixels = np.asarray(scene)
magenta = ((pixels[..., 0] > 200) & (pixels[..., 1] < 90) & (pixels[..., 2] > 200))
ys, xs = np.where(magenta)
if not len(xs):
    raise RuntimeError("Não encontrei a área magenta da tela do celular.")
x0, x1 = int(xs.min()), int(xs.max()) + 1
y0, y1 = int(ys.min()), int(ys.max()) + 1

# Apaga a franja violeta aderida às laterais da tela sem recortar o restante da arte.
yy, xx = np.indices(magenta.shape)
fringe = (pixels[..., 1] < 35) & (pixels[..., 0] > 20) & (pixels[..., 2] > 40) & (pixels[..., 2] > pixels[..., 0] * 1.25)
edge_zone = (((xx >= x0 - 10) & (xx < x0)) | ((xx >= x1) & (xx < x1 + 10))) & (yy >= y0 + 8) & (yy < y1 - 8)
magenta |= fringe & edge_zone

mask = Image.fromarray((magenta * 255).astype(np.uint8), "L")
screen_hole = mask.filter(ImageFilter.MaxFilter(7))
alpha = screen_hole.filter(ImageFilter.GaussianBlur(1))
front = scene.convert("RGBA")
front.putalpha(Image.eval(alpha, lambda a: 255 - a))
front.save(OUT / "phone_scene_front.png", optimize=True)

back = scene.copy()
screen_fill = Image.new("RGB", scene.size, (12, 14, 24))
back.paste(screen_fill, (0, 0), mask.filter(ImageFilter.GaussianBlur(0.6)))
back.save(OUT / "phone_scene_back.png", optimize=True)

kit = Image.open(kit_path).convert("RGB")
kit.crop((201, 819, 741, 1638)).save(OUT / "phone_wallpaper.png", optimize=True)

# Ícones do kit: quatro do dock na primeira linha, seguidos pelos doze decorativos.
columns = [(384, 504), (522, 642), (660, 780), (797, 917)]
rows = [(147, 267), (318, 438), (468, 588), (620, 740)]
names = ["icon_messages.png", "icon_music.png", "icon_gallery.png", "icon_count.png"]
names += [f"icon_deco_{i:02}.png" for i in range(1, 13)]
index = 0
for y0_icon, y1_icon in rows:
    for x0_icon, x1_icon in columns:
        icon = kit.crop((x0_icon, y0_icon, x1_icon, y1_icon)).convert("RGBA")
        data = np.asarray(icon).copy()
        rgb = data[..., :3]
        near_white = (rgb.min(axis=2) > 230) & ((rgb.max(axis=2) - rgb.min(axis=2)) < 26)
        connected = np.zeros(near_white.shape, dtype=bool)
        queue = deque()
        h, w = near_white.shape
        for xx in range(w):
            if near_white[0, xx]: queue.append((0, xx))
            if near_white[h - 1, xx]: queue.append((h - 1, xx))
        for yy in range(1, h - 1):
            if near_white[yy, 0]: queue.append((yy, 0))
            if near_white[yy, w - 1]: queue.append((yy, w - 1))
        while queue:
            yy, xx = queue.popleft()
            if connected[yy, xx]:
                continue
            connected[yy, xx] = True
            for ny, nx in ((yy - 1, xx), (yy + 1, xx), (yy, xx - 1), (yy, xx + 1)):
                if 0 <= ny < h and 0 <= nx < w and near_white[ny, nx] and not connected[ny, nx]:
                    queue.append((ny, nx))
        gray = rgb.mean(axis=2)
        data[..., 3] = 255
        data[..., 3][connected] = np.clip((245.0 - gray[connected]) * 17.0, 0, 255).astype(np.uint8)
        Image.fromarray(data).save(OUT / names[index], optimize=True)
        index += 1

audio_dir = ROOT / "game" / "audio"
audio_dir.mkdir(parents=True, exist_ok=True)
rate = 44100
duration = 0.055
t = np.arange(int(rate * duration), dtype=np.float64) / rate
envelope = np.exp(-t * 75.0)
tone = np.sin(2 * np.pi * (1050 - 500 * t / duration) * t)
click = (tone * envelope * 0.12 * 32767).astype("<i2")
with wave.open(str(audio_dir / "phone_tap.wav"), "wb") as audio:
    audio.setnchannels(1)
    audio.setsampwidth(2)
    audio.setframerate(rate)
    audio.writeframes(click.tobytes())

yy, xx = np.mgrid[0:scene.height, 0:scene.width]
glow_alpha = np.zeros((scene.height, scene.width), dtype=np.float64)
for cx, cy, radius in ((490, 735, 210), (1190, 735, 210)):
    distance = np.sqrt(((xx - cx) / radius) ** 2 + ((yy - cy) / (radius * 1.25)) ** 2)
    glow_alpha = np.maximum(glow_alpha, np.clip((1.0 - distance) * 32.0, 0, 32))
glow = np.zeros((scene.height, scene.width, 4), dtype=np.uint8)
glow[..., :3] = (116, 146, 255)
glow[..., 3] = glow_alpha.astype(np.uint8)
Image.fromarray(glow, "RGBA").save(OUT / "phone_hand_glow.png", optimize=True)

print(f"Tela: {x0}, {y0}, {x1-x0}, {y1-y0} de {scene.width}, {scene.height}")
