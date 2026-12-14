"""Exercise the real standalone build beneath a project-site subpath."""
import argparse
import json
import pathlib
import time
import urllib.request
from playwright.sync_api import sync_playwright, expect

parser = argparse.ArgumentParser()
parser.add_argument("--device", choices=("desktop", "mobile"))
device = parser.parse_args().device
expect.set_options(timeout=20000)

URL = "http://127.0.0.1:4173/site/"
OUT = pathlib.Path("outputs/browser")
OUT.mkdir(parents=True, exist_ok=True)
for attempt in range(30):
    try:
        with urllib.request.urlopen(URL, timeout=2) as response:
            assert response.status == 200
        break
    except OSError:
        if attempt == 29:
            raise
        time.sleep(1)

with sync_playwright() as pw:
    browser = pw.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    for name, options in [
        ("desktop", {"viewport": {"width": 1024, "height": 640}}),
        ("mobile", {"viewport": {"width": 390, "height": 844}, "is_mobile": True, "has_touch": True}),
    ]:
        if device and device != name:
            continue
        context = browser.new_context(**options)
        context.add_init_script("""localStorage.setItem('bubble-wrap-settings', JSON.stringify({sensitivity: 'invalid', volume: 9, muted: true}))""")
        page = context.new_page()
        page.set_default_timeout(90000)
        activate = (lambda button: button.tap()) if options.get("has_touch") else (lambda button: button.click())
        errors = []
        failed_assets = []
        console_errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("console", lambda message: console_errors.append(message.text)
                if message.type == "error" else None)
        page.on("response", lambda response: failed_assets.append(response.url)
                if response.status >= 400 and response.url.startswith(URL) else None)
        try:
            page.goto(URL, wait_until="domcontentloaded")
            expect(page).to_have_title("PopForge 3D")
            enter = page.get_by_role("button", name="Enter the arena")
            activate(page.get_by_role("button", name="Settings", exact=True))
            expect(page.get_by_role("dialog")).to_be_visible()
            expect(page.get_by_text("1.0×", exact=True)).to_be_visible()
            expect(page.get_by_text("100%", exact=True)).to_be_visible(timeout=90000)
            activate(page.get_by_role("button", name="All good"))
            expect(page.get_by_role("dialog")).to_be_hidden()
            expect(page.locator('[data-slot="dialog-overlay"]')).to_be_hidden()
            expect(enter).to_be_enabled(timeout=120000)
            activate(enter)
            expect(page.get_by_role("button", name="Pause game")).to_be_visible(timeout=30000)
            activate(page.get_by_role("button", name="Pause game"))
            expect(page.get_by_role("button", name="Back to popping")).to_be_visible()
            assert not errors, errors
            assert not failed_assets, failed_assets
            (OUT / f"{name}.json").write_text(json.dumps({
                "url": URL, "viewport": options["viewport"], "touch": options.get("has_touch", False),
                "checks": ["page-loaded", "arena-ready", "settings-normalized", "game-started", "game-paused"],
                "page_errors": errors, "failed_assets": failed_assets,
            }, indent=2) + "\n", encoding="utf-8")
            print(f"{name} smoke passed", flush=True)
        except Exception:
            print(f"{name} smoke failed; page errors={errors}; console errors={console_errors}; failed assets={failed_assets}", flush=True)
            raise
        finally:
            context.close()
    browser.close()
