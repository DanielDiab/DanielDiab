"""Renders sculpture.html to an animated WebP and a still for people who prefer reduced motion.
Needs: pip install playwright pillow && playwright install chromium.  Run: python render.py"""
import io, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
FRAMES, MS, WIDTH, QUALITY, STILL = 240, 60, 880, 30, 130

with sync_playwright() as p:
    browser = p.chromium.launch(args=["--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width": 1200, "height": 560})
    page.goto((HERE / "sculpture.html").as_uri() + "?render")
    page.wait_for_function("window.ready")
    frames = []
    for i in range(FRAMES):
        page.evaluate(f"draw({i}/{FRAMES})")
        frames.append(Image.open(io.BytesIO(page.screenshot())).convert("RGB"))
    browser.close()

frames[STILL].save(HERE / "sculpture-still.webp", quality=88)
small = [f.resize((WIDTH, WIDTH * 560 // 1200), Image.LANCZOS) for f in frames]
small[0].save(HERE / "sculpture.webp", save_all=True, append_images=small[1:], duration=MS, loop=0, quality=QUALITY, method=6)
