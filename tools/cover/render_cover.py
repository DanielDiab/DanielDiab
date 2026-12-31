"""Renders cover.html into assets/: the animated cover, a lighter one for phones and a still for reduced motion.
Needs: pip install playwright pillow && playwright install chromium.  Run: python tools/cover/render_cover.py"""
import io, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent.parent / "assets"
SIZE, FRAMES, MS, STILL = (1280, 1150), 240, 60, 130

with sync_playwright() as p:
    browser = p.chromium.launch(args=["--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width": SIZE[0], "height": SIZE[1]})
    page.goto((HERE / "cover.html").as_uri() + "?render")
    page.wait_for_function("window.ready")
    frames = []
    for i in range(FRAMES):
        page.evaluate(f"draw({i}/{FRAMES})")
        frames.append(Image.open(io.BytesIO(page.screenshot())).convert("RGB"))
    browser.close()

frames[STILL].save(OUT / "cover-still.webp", quality=90)
for name, width, step, quality in (("cover", 960, 1, 26), ("cover-small", 640, 2, 28)):
    f = [x.resize((width, width * SIZE[1] // SIZE[0]), Image.LANCZOS) for x in frames[::step]]
    f[0].save(OUT / f"{name}.webp", save_all=True, append_images=f[1:], duration=MS * step, loop=0, quality=quality, method=6)
