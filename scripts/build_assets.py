#!/usr/bin/env python3
"""README görsellerini üretir: python3 scripts/build_assets.py

Her görsel açık ve koyu tema için ayrı SVG olarak assets/ klasörüne yazılır.
Metni değiştirmek için aşağıdaki içerik bölümlerini düzenleyip betiği yeniden çalıştırın.
"""
import base64
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
FONT = ("-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'SF Pro Text', "
        "'Helvetica Neue', 'Segoe UI', Inter, Roboto, Arial, sans-serif")

THEMES = {
    "light": dict(
        tile="#f5f5f7", card="#ffffff", text="#1d1d1f", sec="#6e6e73",
        link="#0066cc", line="#d2d2d7", track="#e8e8ed",
        c1="#0071e3", c2="#5ac8fa", c3="#ff9500",
    ),
    "dark": dict(
        tile="#1c1c1e", card="#2c2c2e", text="#f5f5f7", sec="#a1a1a6",
        link="#2997ff", line="#424245", track="#3a3a3c",
        c1="#0a84ff", c2="#64d2ff", c3="#ff9f0a",
    ),
}

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def svg(w, h, body, css="", label=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">\n'
        f"<style>text{{font-family:{FONT};}}{css}</style>\n{body}\n</svg>\n"
    )


def t(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    ls = f' letter-spacing="{-0.022 * size:.2f}"' if size >= 36 else (
        f' letter-spacing="{-0.01 * size:.2f}"' if size >= 22 else "")
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{ls}{extra}>{escape(s)}</text>')


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")


# ---------------------------------------------------------------- hero
def hero():
    W, H = 1200, 540
    css = (
        ".name{animation:reveal 1.7s cubic-bezier(.2,.8,.2,1) both}"
        ".sub{animation:fade 1.4s ease .7s both}"
        ".sheen{animation:sweep 2.4s cubic-bezier(.45,0,.2,1) 1.3s both}"
        "@keyframes reveal{from{opacity:0;filter:blur(22px);transform:translateY(16px)}"
        "to{opacity:1;filter:blur(0);transform:none}}"
        "@keyframes fade{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}"
        "@keyframes sweep{from{transform:translateX(0)}to{transform:translateX(1900px)}}"
        + REDUCED
    )
    name = "Hüseyin Yaşar."
    body = f"""<defs>
  <radialGradient id="stage" cx="50%" cy="0%" r="70%">
    <stop offset="0" stop-color="#ffffff" stop-opacity=".09"/>
    <stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="titanium" x1="0" y1="226" x2="0" y2="326" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#ffffff"/>
    <stop offset=".55" stop-color="#e3e3e8"/>
    <stop offset="1" stop-color="#8e8e93"/>
  </linearGradient>
  <linearGradient id="band" x1="0" x2="1">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/>
    <stop offset=".5" stop-color="#fff" stop-opacity=".95"/>
    <stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="nameClip">{t(600, 316, name, 120, "#fff", 700, "middle")}</clipPath>
</defs>
<rect width="{W}" height="{H}" rx="28" fill="#000"/>
<rect width="{W}" height="{H}" rx="28" fill="url(#stage)"/>
<g class="sub">{t(600, 172, "Bilgisayar Mühendisi, iOS Developer", 26, "#86868b", 500, "middle")}</g>
<g class="name">
  {t(600, 316, name, 120, "url(#titanium)", 700, "middle")}
  <g clip-path="url(#nameClip)"><g transform="skewX(-18)"><rect class="sheen" x="-320" y="176" width="240" height="180" fill="url(#band)" opacity=".6"/></g></g>
</g>
<g class="sub">
  {t(600, 410, "VelonApps'te iOS uygulamaları geliştiriyorum.", 32, "#a1a1a6", 500, "middle")}
</g>"""
    write("hero.svg", svg(W, H, body, css,
                          "Hüseyin Yaşar. Bilgisayar Mühendisi, iOS Developer. "
                          "VelonApps'te iOS uygulamaları geliştiriyorum."))


# ---------------------------------------------------------------- buttons
# Hepsi aynı ölçüde: 240 x 56, kenar çizgisi yok. Her satırda bir ana (mavi), bir ikincil (gri) buton.
SECONDARY = {"light": "#e8e8ed", "dark": "#2c2c2e"}
BUTTONS = [
    ("mail", "E-posta gönderin", True),
    ("linkedin", "LinkedIn", False),
    ("appstore", "App Store", True),
    ("web", "velonapps.com", False),
]


def ctas():
    w, h = 240, 56
    for mode, c in THEMES.items():
        for slug, label, primary in BUTTONS:
            bg = c["c1"] if primary else SECONDARY[mode]
            fg = "#ffffff" if primary else c["text"]
            # Her butonun üzerinden geçen ışık: 1,8 sn sonra başlar, 3 kez geçer ve durur.
            # Satırdaki ikinci buton 0,25 sn sonra başlar; ışık soldan sağa akar.
            delay = 1.8 + (0 if primary else 0.25)
            # Mavi butonda beyaz ışık; açık gri butonda beyaz kaybolduğu için mavi tonlu ışık.
            glint_color, glint = ("#fff", 0.5) if primary else (
                (c["c1"], 0.22) if mode == "light" else ("#fff", 0.32))
            css = (f"#shine{{animation:shine 6s cubic-bezier(.45,0,.2,1) {delay}s 3 both}}"
                   "@keyframes shine{0%{transform:translateX(0)}25%,100%{transform:translateX(400px)}}"
                   + REDUCED)
            shine = f"""<defs>
  <clipPath id="pill"><rect width="{w}" height="{h}" rx="{h / 2}"/></clipPath>
  <linearGradient id="glint" x1="0" x2="1">
    <stop offset="0" stop-color="{glint_color}" stop-opacity="0"/>
    <stop offset=".5" stop-color="{glint_color}" stop-opacity="{glint}"/>
    <stop offset="1" stop-color="{glint_color}" stop-opacity="0"/>
  </linearGradient>
</defs>
<g clip-path="url(#pill)"><g transform="skewX(-20)"><rect id="shine" x="-110" y="0" width="80" height="{h}" fill="url(#glint)"/></g></g>"""
            write(f"cta-{slug}-{mode}.svg", svg(w, h, f"""<rect width="{w}" height="{h}" rx="{h / 2}" fill="{bg}"/>
{shine}
{t(w / 2, 35, label, 20, fg, 500, "middle")}""", css, label=label))


# ---------------------------------------------------------------- VelonApps
# Tanıtım kartındaki ikon duvarı. İsterseniz yeni bir uygulamanın ikonunu
# scripts/icons/<id>.jpg olarak kaydedip listeye ekleyebilirsiniz; zorunlu değil.
DEVELOPER_URL = "https://apps.apple.com/developer/huseyin-yasar/id6788927405"
WEBSITE_URL = "https://velonapps.com"
APPS = [
    (6840976099, "Snap Garage", "Car Puzzle"),
    (6831340764, "Kickstep", "Beat Procrastination"),
    (6829743157, "SenBen", "Questions for Couples"),
    (6827554503, "Undersay", "Text & Chat Analyzer"),
    (6817873352, "TressTone", "Hair Color Changer"),
    (6809879180, "EraMe", "Retro AI Photo Yearbook"),
    (6788927403, "Nose Job Simulator", "AI Preview"),
    (6804468924, "Nexa Tattoo", "AI Design Studio"),
    (6800217767, "DetailLift", "AI Photo Enhancer"),
    (6796431585, "NexaRoom", "AI Interior Designer"),
]
ICONS = Path(__file__).resolve().parent / "icons"


def icon_data(app_id):
    return "data:image/jpeg;base64," + base64.b64encode((ICONS / f"{app_id}.jpg").read_bytes()).decode()


def squircle_clip(cid):
    return (f'<clipPath id="{cid}" clipPathUnits="objectBoundingBox">'
            f'<rect width="1" height="1" rx=".2237"/></clipPath>')


def velon_banner():
    W, H = 1200, 560
    size, gap, cols, rows = 132, 26, 5, 5
    step = size + gap
    gx = 930 - (cols * step - gap) / 2
    gy = 280 - (rows * step - gap) / 2
    for mode, c in THEMES.items():
        defs = [squircle_clip("sq"),
                f'<clipPath id="card"><rect width="{W}" height="{H}" rx="28"/></clipPath>',
                '<linearGradient id="fade" x1="560" x2="760" y1="0" y2="0" gradientUnits="userSpaceOnUse">'
                '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>',
                f'<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>']
        for i, (app_id, *_ ) in enumerate(APPS):
            defs.append(f'<g id="a{i}"><image width="{size}" height="{size}" href="{icon_data(app_id)}" '
                        f'clip-path="url(#sq)"/><rect x=".5" y=".5" width="{size - 1}" height="{size - 1}" '
                        f'rx="{size * .2237:.1f}" fill="none" stroke="{c["line"]}" stroke-opacity=".6"/></g>')
        wall = []
        for r in range(rows):
            for col in range(cols):
                idx = (r * 3 + col) % len(APPS)
                wall.append(f'<use href="#a{idx}" x="{gx + col * step:.0f}" y="{gy + r * step:.0f}"/>')
        body = f"""<defs>{''.join(defs)}</defs>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="{c['tile']}"/>
  <g mask="url(#m)"><g transform="rotate(-12 930 280)">{''.join(wall)}</g></g>
</g>
{t(80, 182, "VelonApps", 26, c['text'], 600)}
{t(80, 258, "Küçük fikirler,", 56, c['text'], 700)}
{t(80, 322, "App Store'da.", 56, c['text'], 700)}
{t(80, 388, "Tasarımdan yayına, iPhone ve iPad için", 22, c['sec'])}
{t(80, 420, "uygulama geliştiren iki kişilik bir ekip.", 22, c['sec'])}"""
        write(f"velon-banner-{mode}.svg", svg(W, H, body, label="VelonApps. Küçük fikirler, App Store'da. Tasarımdan yayına, iPhone ve iPad için uygulama geliştiren iki kişilik bir ekip."))


# ---------------------------------------------------------------- specs
SPECS = [
    ("Diller", ["Swift, TypeScript, JavaScript, C#", "Python, C, C++, Kotlin"]),
    ("Arayüz", ["SwiftUI, React, Tailwind CSS, Blazor"]),
    ("Arka uç ve veri", ["Firebase, Node.js", ".NET, Entity Framework, MS SQL"]),
    ("Mimari ve API", ["Onion Architecture, REST API"]),
    ("Araçlar ve platformlar", ["Xcode, Git, Vite, Docker", "Linux, Arduino"]),
]


def specs():
    for mode, c in THEMES.items():
        out = [t(4, 78, "Teknik özellikler.", 56, c["text"], 700)]
        y = 136
        for label, values in SPECS:
            out.append(f'<line x1="4" y1="{y}" x2="1196" y2="{y}" stroke="{c["line"]}" stroke-width="1"/>')
            out.append(t(4, y + 52, label, 24, c["text"], 600))
            for i, v in enumerate(values):
                out.append(t(400, y + 52 + i * 36, v, 24, c["text"], 400))
            y += 52 + (len(values) - 1) * 36 + 36
        out.append(f'<line x1="4" y1="{y}" x2="1196" y2="{y}" stroke="{c["line"]}" stroke-width="1"/>')
        write(f"specs-{mode}.svg", svg(1200, y + 4, "\n".join(out), label="Teknik özellikler"))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    hero()
    ctas()
    velon_banner()
    specs()
    print("\n".join(sorted(p.name for p in OUT.glob("*.svg"))))
