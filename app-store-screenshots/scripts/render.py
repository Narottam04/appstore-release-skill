#!/usr/bin/env python3
"""Render App Store / Google Play screenshot sets from a JSON spec.

Usage:
  python3 render.py spec.json --out out_dir [--targets iphone-6.9,play-phone] [--only 1,3]

Each slide is composed as HTML (background, caption, device frame drawn in CSS,
optional loupe / lift / testimonial / second device) and captured with Playwright
at the exact store pixel size. See ../references/spec-format.md for every field.
"""
import argparse, base64, html, json, mimetypes, os, sys
from pathlib import Path

TARGETS = {
    # name: (width, height, device)
    "iphone-6.9": (1320, 2868, "iphone"),
    "iphone-6.5": (1284, 2778, "iphone"),
    "ipad-13": (2064, 2752, "ipad"),
    "play-phone": (1080, 1920, "android"),
    "play-tablet-10": (1600, 2560, "tablet"),
}
LOGICAL_W = 440  # design width in CSS px; scaled up by device_scale_factor

def data_uri(path, base):
    if not path:
        return None
    p = Path(path)
    if not p.is_absolute():
        p = (base / p).resolve()
    if not p.exists():
        sys.exit(f"Missing file: {p}")
    mime = mimetypes.guess_type(str(p))[0] or "image/png"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def crop_uri(path, base, x, y, w, h, square=False):
    """Crop a fractional region of an image and return it as a data URI."""
    from PIL import Image
    import io
    p = Path(path)
    if not p.is_absolute():
        p = (base / p).resolve()
    im = Image.open(p).convert("RGB")
    W, H = im.size
    if square:  # x,y = centre fractions, w = half-size as a fraction of image width
        cx, cy, half = x * W, y * H, w * W
        box = [max(0, cx - half), max(0, cy - half), min(W, cx + half), min(H, cy + half)]
    else:
        box = [max(0, x) * W, max(0, y) * H, min(1, x + w) * W, min(1, y + h) * H]
    c = im.crop(tuple(int(v) for v in box))
    buf = io.BytesIO(); c.save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()

def esc(s):
    return html.escape(s or "")

def mark(text, accent):
    """Allow ==highlight== and **accent** inline markup in captions."""
    t = esc(text)
    import re
    t = re.sub(r"==(.+?)==", r'<span class="hl">\1</span>', t)
    t = re.sub(r"\*\*(.+?)\*\*", rf'<span style="color:{accent}">\1</span>', t)
    return t.replace("\n", "<br>")

GRAIN = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'>"
         "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter>"
         "<rect width='100%' height='100%' filter='url(%23n)' opacity='.5'/></svg>")

def device_html(kind, shot, w, cls="", style=""):
    """CSS-drawn device. w = logical width in px."""
    if kind in ("ipad", "tablet"):
        r, bez, ratio, island = w * 0.06, w * 0.035, 4 / 3, ""
    elif kind == "android":
        r, bez, ratio = w * 0.11, w * 0.03, 2.1
        island = f'<div class="punch" style="width:{w*.05}px;height:{w*.05}px;top:{bez+w*.03}px"></div>'
    else:
        r, bez, ratio = w * 0.16, w * 0.035, 2.17
        island = (f'<div class="island" style="width:{w*.3}px;height:{w*.085}px;'
                  f'top:{bez+w*.03}px;border-radius:{w*.05}px"></div>')
    h = w * ratio
    img = f'<img src="{shot}">' if shot else '<div class="ph"></div>'
    return (f'<div class="device {cls}" style="width:{w}px;height:{h}px;border-radius:{r}px;'
            f'padding:{bez}px;{style}"><div class="screen" style="border-radius:{r-bez}px">'
            f'{img}</div>{island}</div>')

def slide_html(s, g, base, W, H, kind):
    lw, lh = LOGICAL_W, LOGICAL_W * H / W
    accent = s.get("accent", g.get("accent", "#2459E0"))
    ink = s.get("ink", g.get("ink", "#14161F"))
    font = s.get("font", g.get("font", "'Newsreader', Georgia, serif"))
    body_font = g.get("body_font", "-apple-system, 'Inter', 'Helvetica Neue', Arial, sans-serif")
    bg = s.get("background", g.get("background", {"type": "gradient", "value": "linear-gradient(180deg,#EDE9FF,#FFF4EC)"}))
    if bg.get("type") == "image":
        bg_css = f"background:url('{data_uri(bg['value'], base)}') center/cover"
    elif bg.get("type") == "solid":
        bg_css = f"background:{bg['value']}"
    else:
        bg_css = f"background:{bg['value']}"
    finish = bg.get("finish", "")
    filt = {"blur": "blur(14px) saturate(1.1)", "soft": "blur(4px)", "mono": "grayscale(1) contrast(1.1)",
            "warm": "sepia(.35) saturate(1.2)", "cinematic": "contrast(1.15) saturate(.85) brightness(.95)"}.get(finish, "")
    grain = bg.get("grain", False)
    layout = s.get("layout", "device-bottom")
    shot = data_uri(s.get("screenshot"), base)
    shot2 = data_uri(s.get("screenshot2"), base)
    dev = s.get("device", kind)
    caption = mark(s.get("caption", ""), accent)
    sub = mark(s.get("subcaption", ""), accent)
    align = s.get("align", "center")
    cap_size = s.get("caption_size", 34)

    dw = s.get("device_width", 330 if dev not in ("ipad", "tablet") else 380)
    if layout == "device-bottom":       # device rises from bottom, bleeding off edge
        dev_block = device_html(dev, shot, dw, style=f"position:absolute;left:{(lw-dw)/2}px;top:{lh*s.get('device_top',0.29)}px")
    elif layout == "device-center":     # whole device, centered below caption
        dw = s.get("device_width", 250)
        dev_block = device_html(dev, shot, dw, style=f"position:absolute;left:{(lw-dw)/2}px;top:{lh*0.27}px")
    elif layout == "tilted":
        dev_block = device_html(dev, shot, dw, style=f"position:absolute;left:{(lw-dw)/2+20}px;top:{lh*0.31}px;transform:rotate(-8deg)")
    elif layout == "two-devices":
        w2 = dw * 0.82
        dev_block = (device_html(dev, shot2 or shot, w2, style=f"position:absolute;left:{lw*0.02}px;top:{lh*0.38}px;transform:rotate(-6deg);filter:blur(.6px) brightness(.97)") +
                     device_html(dev, shot, w2, style=f"position:absolute;right:{lw*0.02}px;top:{lh*0.31}px;transform:rotate(5deg)"))
    elif layout == "caption-only":      # big statement, no device (hero/brand slide)
        dev_block = ""
    else:
        sys.exit(f"Unknown layout {layout}")

    extras = ""
    # Lift: crop a region of the screenshot and float it, larger, over the dimmed device.
    if s.get("lift") and s.get("screenshot"):
        L = s["lift"]  # {x,y,w,h} fractions of the screenshot; top fraction of canvas; width fraction
        crop = crop_uri(s["screenshot"], base, L["x"], L["y"], L["w"], L["h"])
        cw = lw * L.get("width", 0.88)
        extras += (f'<div class="dim"></div><img class="lift" src="{crop}" '
                   f'style="width:{cw}px;left:{(lw-cw)/2}px;top:{lh*L.get("top",0.55)}px">')
    # Loupe: circular magnifier showing a square crop around a point.
    if s.get("loupe") and s.get("screenshot"):
        P = s["loupe"]  # {x,y} centre fractions; r = crop half-size fraction of width; size px; left/top fractions
        r = P.get("r", 0.12)
        crop = crop_uri(s["screenshot"], base, P["x"], P["y"], r, 0, square=True)
        size = P.get("size", 150)
        extras += (f'<img class="loupe" src="{crop}" style="width:{size}px;height:{size}px;'
                   f'left:{lw*P.get("left",0.58)}px;top:{lh*P.get("top",0.55)}px">')
    if s.get("testimonial"):
        T = s["testimonial"]
        extras += (f'<div class="quote" style="top:{lh*T.get("top",0.80)}px">'
                   f'<div class="stars">{"★"*int(T.get("stars",5))}</div>'
                   f'<div class="qt">“{esc(T["text"])}”</div><div class="qa">{esc(T.get("author",""))}</div></div>')
    if s.get("badge"):
        extras += f'<div class="badge">{esc(s["badge"])}</div>'
    mascot = data_uri(s.get("mascot"), base)
    if mascot:
        m = s.get("mascot_pos", {"left": 0.70, "top": 0.22, "w": 90})
        extras += f'<img class="mascot" src="{mascot}" style="left:{lw*m["left"]}px;top:{lh*m["top"]}px;width:{m["w"]}px">'
    # objects: generated assets (characters, props, stickers) placed freely to break the frame.
    # [{"src": "assets/coin.png", "left": 0.6, "top": 0.5, "w": 120, "rotate": -12, "behind": false, "shadow": true}]
    behind = ""
    for o in s.get("objects", []):
        uri = data_uri(o.get("src"), base)
        if not uri:
            continue
        shadow = "filter:drop-shadow(0 14px 22px rgba(20,22,40,.25));" if o.get("shadow", True) else ""
        tag = (f'<img class="mascot" src="{uri}" style="left:{lw*o.get("left", 0.5)}px;top:{lh*o.get("top", 0.5)}px;'
               f'width:{o.get("w", 100)}px;transform:rotate({o.get("rotate", 0)}deg);{shadow}">')
        if o.get("behind"):
            behind += tag
        else:
            extras += tag

    faces = ""
    for f in g.get("font_files", []):  # local fonts: [{"family": "Fraunces", "path": "fonts/Fraunces.ttf", "weight": 500}]
        faces += (f"@font-face{{font-family:'{f['family']}';src:url('{data_uri(f['path'], base)}');"
                  f"font-weight:{f.get('weight', 400)};font-display:block}}\n")
    return f"""<!doctype html><html><head><meta charset="utf-8">
<style>
{faces}
@import url('https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,500&family=Inter:wght@400;500;600&display=swap');
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{lw}px;height:{lh}px;overflow:hidden}}
.canvas{{position:relative;width:{lw}px;height:{lh}px;overflow:hidden;color:{ink}}}
.bg{{position:absolute;inset:-30px;{bg_css};filter:{filt}}}
.grain{{position:absolute;inset:0;background:url("{GRAIN}");opacity:.18;mix-blend-mode:multiply}}
.cap{{position:absolute;left:28px;right:28px;top:{lh*0.07}px;text-align:{align};font-family:{font};
     font-size:{cap_size}px;line-height:1.08;letter-spacing:-.5px;font-weight:500}}
.sub{{margin-top:10px;font-family:{body_font};font-size:14px;line-height:1.35;opacity:.7;font-weight:400;letter-spacing:0}}
.hl{{background:linear-gradient(transparent 55%,#FFE76A 55%,#FFE76A 92%,transparent 92%);padding:0 2px}}
.device{{background:#0E0F12;box-shadow:0 30px 60px rgba(20,22,40,.28),0 0 0 1.5px #3a3c44 inset;position:absolute}}
.screen{{width:100%;height:100%;overflow:hidden;background:#fff}}
.screen img{{width:100%;height:100%;object-fit:cover;object-position:top;display:block}}
.ph{{width:100%;height:100%;background:linear-gradient(#f4f4f7,#e7e8ee)}}
.island,.punch{{position:absolute;left:50%;transform:translateX(-50%);background:#000;border-radius:50%}}
.dim{{position:absolute;inset:0;background:rgba(15,16,30,.18)}}\n.lift{{position:absolute;border-radius:14px;height:auto;
      box-shadow:0 18px 40px rgba(20,22,40,.25);outline:1px solid rgba(0,0,0,.05)}}
.loupe{{position:absolute;border-radius:50%;object-fit:cover;
       box-shadow:0 14px 34px rgba(0,0,0,.28),0 0 0 5px rgba(255,255,255,.9),0 0 0 6px rgba(0,0,0,.08)}}
.quote{{position:absolute;left:34px;right:34px;background:rgba(255,255,255,.92);border-radius:18px;padding:14px 16px;
       font-family:{body_font};box-shadow:0 10px 30px rgba(0,0,0,.12)}}
.stars{{color:#F5A623;font-size:13px;letter-spacing:2px}} .qt{{font-size:14px;line-height:1.35;margin-top:4px}}
.qa{{font-size:12px;opacity:.6;margin-top:6px}}
.badge{{position:absolute;top:{lh*0.025}px;left:50%;transform:translateX(-50%);font-family:{body_font};font-size:11px;
       font-weight:600;letter-spacing:.8px;text-transform:uppercase;opacity:.65}}
.mascot{{position:absolute}}
</style></head><body><div class="canvas"><div class="bg"></div>{'<div class="grain"></div>' if grain else ''}
<div class="cap">{caption}{f'<div class="sub">{sub}</div>' if sub else ''}</div>
{behind}{dev_block}{extras}</div></body></html>"""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec"); ap.add_argument("--out", default="screenshots_out")
    ap.add_argument("--targets", default=None); ap.add_argument("--only", default=None)
    ap.add_argument("--html-only", action="store_true", help="write HTML files without rendering")
    a = ap.parse_args()
    spec_path = Path(a.spec).resolve(); base = spec_path.parent
    spec = json.loads(spec_path.read_text())
    g = spec.get("global", {})
    targets = (a.targets or ",".join(spec.get("targets", ["iphone-6.9"]))).split(",")
    only = {int(x) for x in a.only.split(",")} if a.only else None
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    jobs = []
    for t in targets:
        if t not in TARGETS: sys.exit(f"Unknown target {t}. Options: {', '.join(TARGETS)}")
        W, H, kind = TARGETS[t]
        for i, s in enumerate(spec["slides"], 1):
            if only and i not in only: continue
            doc = slide_html(s, g, base, W, H, kind)
            name = f"{t}_{i:02d}_{s.get('id','slide')}"
            (out / f"{name}.html").write_text(doc)
            jobs.append((name, doc, W, H))
    if a.html_only:
        print(f"Wrote {len(jobs)} HTML files to {out}"); return
    from playwright.sync_api import sync_playwright
    exe = os.environ.get("CHROME_PATH") or next((p for p in ["/usr/bin/google-chrome", "/usr/bin/chromium",
           "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"] if os.path.exists(p)), None)
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        for name, doc, W, H in jobs:
            dsf = W / LOGICAL_W
            page = browser.new_page(viewport={"width": LOGICAL_W, "height": round(H / dsf)}, device_scale_factor=dsf)
            page.set_content(doc, wait_until="networkidle")
            page.wait_for_timeout(300)
            path = out / f"{name}.png"
            page.screenshot(path=str(path), full_page=False)
            page.close()
            # enforce exact pixel size (rounding guard)
            from PIL import Image
            im = Image.open(path).convert("RGB")
            if im.size != (W, H):
                im = im.resize((W, H), Image.LANCZOS)
            im.save(path)
            print(f"{path}  {W}x{H}")
        browser.close()

if __name__ == "__main__":
    main()
