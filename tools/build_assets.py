"""Generate the SVG artwork used by the profile README.

Run from the repository root:  python tools/build_assets.py
Writes assets/header.svg, assets/footer.svg, assets/featured-{dark,light}.svg
and assets/cards/<repo>-{dark,light}.svg. Only the standard library is used.
"""

from __future__ import annotations

import math
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
CARDS = ASSETS / "cards"

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "dark": dict(bg="#0d1117", panel="#161b22", border="#30363d", title="#e6edf3",
                 text="#9198a1", faint="#6e7681", chip_alpha=0.14, stroke_alpha=0.45),
    "light": dict(bg="#ffffff", panel="#f6f8fa", border="#d0d7de", title="#1f2328",
                  text="#59636e", faint="#818b98", chip_alpha=0.10, stroke_alpha=0.40),
}


def text_width(s: str, size: float, mono: bool = False) -> float:
    """Rough width estimate, good enough for laying out chips."""
    factor = 0.61 if mono else 0.56
    return len(s) * size * factor


# --------------------------------------------------------------------------- #
# Loudness-envelope motif (the idea behind ImpactFormer: hits with decays)
# --------------------------------------------------------------------------- #
EVENTS = [(0.07, 0.80, 0.045), (0.19, 0.50, 0.030), (0.30, 0.95, 0.070),
          (0.47, 0.62, 0.040), (0.56, 0.40, 0.025), (0.70, 0.88, 0.060),
          (0.85, 0.55, 0.035), (0.93, 0.35, 0.025)]


def envelope(u: float) -> float:
    e = 0.04 + 0.015 * math.sin(u * 61) * math.sin(u * 17)
    for t0, amp, tau in EVENTS:
        if u >= t0:
            rise = min(1.0, (u - t0) / 0.004)
            e += amp * rise * math.exp(-(u - t0) / tau)
    return max(0.0, min(1.0, e))


def envelope_path(x0, x1, y_base, height, n=320, closed=False):
    pts = []
    for i in range(n + 1):
        u = i / n
        pts.append((x0 + u * (x1 - x0), y_base - envelope(u) * height))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    if closed:
        d += f" L{x1:.1f},{y_base:.1f} L{x0:.1f},{y_base:.1f} Z"
    return d


# --------------------------------------------------------------------------- #
# Header
# --------------------------------------------------------------------------- #
def build_header() -> str:
    W, H = 1200, 360
    px0, px1, py0, py1 = 712, 1144, 52, 312          # right panel
    ex0, ex1 = px0 + 28, px1 - 28                    # envelope x-range
    ybase, eh = 284, 118
    T = 7.0                                          # animation cycle (s)
    scan = 6.0 / T                                   # fraction of cycle used by the scan

    focus = ["video-to-Foley generation", "computer vision systems",
             "autonomous robots", "deepfake detection"]

    # rotating focus words (CSS opacity keyframes)
    rot_css = []
    rot_txt = []
    n = len(focus)
    per = 100 / n
    for i, word in enumerate(focus):
        a = i * per
        rot_css.append(
            f".w{i}{{opacity:0;animation:rot{i} {n*3}s infinite}}"
            f"@keyframes rot{i}{{0%{{opacity:0}}{a:.2f}%{{opacity:0;transform:translateY(8px)}}"
            f"{a+2:.2f}%{{opacity:1;transform:translateY(0)}}{a+per-2:.2f}%{{opacity:1;transform:translateY(0)}}"
            f"{a+per:.2f}%{{opacity:0;transform:translateY(-8px)}}100%{{opacity:0}}}}"
        )
        rot_txt.append(f'<text class="w{i}" x="218" y="246" font-family="{MONO}" font-size="21" fill="#e2e8f0">{escape(word)}</text>')

    # onset markers + frame flashes, timed to the scan line
    markers = []
    frames = []
    nf = 9
    fw = (ex1 - ex0 - (nf - 1) * 8) / nf
    for k in range(nf):
        fx = ex0 + k * (fw + 8)
        frames.append(f'<rect x="{fx:.1f}" y="98" width="{fw:.1f}" height="34" rx="4" fill="#111a33" stroke="#1e2b4a"/>')
        # tiny "scene" content in each frame
        cy = 115 + 6 * math.sin(k * 1.3)
        frames.append(f'<circle cx="{fx + fw*0.5:.1f}" cy="{cy:.1f}" r="5" fill="#243457"/>')
    for t0, amp, tau in EVENTS:
        x = ex0 + t0 * (ex1 - ex0)
        y = ybase - min(1.0, envelope(t0 + 0.004)) * eh
        begin = t0 * scan * T
        markers.append(
            f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{ybase}" stroke="#fbbf24" stroke-width="1.2" stroke-dasharray="3 4" opacity="0.9">'
            f'<animate attributeName="opacity" values="0;0;0.9;0.9;0" keyTimes="0;{t0*scan:.4f};{t0*scan+0.004:.4f};0.93;1" dur="{T}s" repeatCount="indefinite"/></line>'
        )
        markers.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#fbbf24" opacity="1">'
            f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{t0*scan:.4f};{t0*scan+0.004:.4f};0.93;1" dur="{T}s" repeatCount="indefinite"/>'
            f'<animate attributeName="r" values="4;4;9;4;4" keyTimes="0;{t0*scan:.4f};{t0*scan+0.02:.4f};{t0*scan+0.06:.4f};1" dur="{T}s" repeatCount="indefinite"/></circle>'
        )
        # flash the frame in which the hit happens
        k = min(nf - 1, int(t0 * nf))
        fx = ex0 + k * (fw + 8)
        markers.append(
            f'<rect x="{fx:.1f}" y="98" width="{fw:.1f}" height="34" rx="4" fill="none" stroke="#38bdf8" stroke-width="2" opacity="0">'
            f'<animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{t0*scan:.4f};{t0*scan+0.01:.4f};{t0*scan+0.09:.4f};1" dur="{T}s" repeatCount="indefinite"/></rect>'
        )

    env_line = envelope_path(ex0, ex1, ybase, eh)
    env_area = envelope_path(ex0, ex1, ybase, eh, closed=True)
    width_vals = f"0;{ex1-ex0:.1f};{ex1-ex0:.1f};0"

    chips = ["Computer Vision", "Audio-Visual Learning", "Robotics", "Generative Models"]
    chip_svg = []
    cx = 64
    for c in chips:
        w = text_width(c, 14) + 26
        chip_svg.append(f'<rect x="{cx:.1f}" y="276" width="{w:.1f}" height="30" rx="15" fill="#38bdf8" fill-opacity="0.08" stroke="#38bdf8" stroke-opacity="0.35"/>'
                        f'<text x="{cx + w/2:.1f}" y="296" text-anchor="middle" font-family="{SANS}" font-size="14" fill="#bae6fd">{escape(c)}</text>')
        cx += w + 10

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="P M Arjun Krishna, M.Tech Artificial Intelligence">
<title>P M Arjun Krishna</title>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#070b18"/><stop offset="0.55" stop-color="#0c1430"/><stop offset="1" stop-color="#131c42"/>
  </linearGradient>
  <radialGradient id="glowA" cx="0.85" cy="0.1" r="0.5"><stop offset="0" stop-color="#8b5cf6" stop-opacity="0.35"/><stop offset="1" stop-color="#8b5cf6" stop-opacity="0"/></radialGradient>
  <radialGradient id="glowB" cx="0.05" cy="1" r="0.55"><stop offset="0" stop-color="#0ea5e9" stop-opacity="0.25"/><stop offset="1" stop-color="#0ea5e9" stop-opacity="0"/></radialGradient>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#94a3b8" fill-opacity="0.13"/></pattern>
  <linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#38bdf8" stop-opacity="0.45"/><stop offset="1" stop-color="#38bdf8" stop-opacity="0"/></linearGradient>
  <linearGradient id="name" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f8fafc"/><stop offset="1" stop-color="#c4b5fd"/></linearGradient>
  <linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#38bdf8" stop-opacity="0"/><stop offset="0.5" stop-color="#38bdf8" stop-opacity="0.9"/><stop offset="1" stop-color="#38bdf8" stop-opacity="0"/></linearGradient>
  <clipPath id="card"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  <clipPath id="reveal"><rect x="{ex0}" y="{py0}" width="{ex1-ex0}" height="{py1-py0}">
    <animate attributeName="width" values="{width_vals}" keyTimes="0;{scan:.4f};0.97;1" dur="{T}s" repeatCount="indefinite"/></rect></clipPath>
  <style>
    .cursor{{animation:blink 1.1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}
    {"".join(rot_css)}
  </style>
</defs>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#dots)"/>
  <rect width="{W}" height="{H}" fill="url(#glowA)"/>
  <rect width="{W}" height="{H}" fill="url(#glowB)"/>
</g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="20" fill="none" stroke="#1e2a4a"/>

<text x="64" y="92" font-family="{MONO}" font-size="17" fill="#38bdf8">~/profesor47 <tspan fill="#64748b">$</tspan> <tspan fill="#e2e8f0">whoami</tspan> <tspan class="cursor" fill="#38bdf8">▌</tspan></text>
<text x="62" y="156" font-family="{SANS}" font-size="56" font-weight="800" letter-spacing="-1.2" fill="url(#name)">P M Arjun Krishna</text>
<text x="64" y="196" font-family="{SANS}" font-size="20" fill="#94a3b8">M.Tech Artificial Intelligence <tspan fill="#475569">·</tspan> Amrita Vishwa Vidyapeetham</text>
<text x="64" y="246" font-family="{MONO}" font-size="21" fill="#38bdf8">&gt; building<tspan fill="#64748b">:</tspan></text>
{"".join(rot_txt)}
{"".join(chip_svg)}

<rect x="{px0}" y="{py0}" width="{px1-px0}" height="{py1-py0}" rx="16" fill="#0a1024" fill-opacity="0.85" stroke="#1e2a4a"/>
<circle cx="{px0+22}" cy="{py0+22}" r="5" fill="#f87171"/><circle cx="{px0+38}" cy="{py0+22}" r="5" fill="#fbbf24"/><circle cx="{px0+54}" cy="{py0+22}" r="5" fill="#34d399"/>
<text x="{px0+72}" y="{py0+27}" font-family="{MONO}" font-size="13" fill="#64748b">impactformer · silent video → sound events</text>
{"".join(frames)}
<line x1="{ex0}" y1="{ybase}" x2="{ex1}" y2="{ybase}" stroke="#1e2a4a"/>
<path d="{env_line}" fill="none" stroke="#1e3a5f" stroke-width="1.5"/>
<g clip-path="url(#reveal)">
  <path d="{env_area}" fill="url(#area)"/>
  <path d="{env_line}" fill="none" stroke="#38bdf8" stroke-width="2.2" stroke-linejoin="round"/>
</g>
{"".join(markers)}
<rect x="{ex0-1}" y="{py0+40}" width="2" height="{ybase-py0-40}" fill="url(#scan)">
  <animate attributeName="x" values="{ex0-1};{ex1-1};{ex1-1}" keyTimes="0;{scan:.4f};1" dur="{T}s" repeatCount="indefinite"/>
  <animate attributeName="opacity" values="1;1;0" keyTimes="0;{scan:.4f};1" dur="{T}s" repeatCount="indefinite"/>
</rect>
<text x="{ex0}" y="{ybase+20}" font-family="{MONO}" font-size="11" fill="#475569">onset · peak · decay</text>
<text x="{ex1}" y="{ybase+20}" text-anchor="end" font-family="{MONO}" font-size="11" fill="#475569">t →</text>
</svg>
'''


# --------------------------------------------------------------------------- #
# Footer
# --------------------------------------------------------------------------- #
def build_footer() -> str:
    W, H = 1200, 70
    line = envelope_path(40, W - 40, 60, 46)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="decorative waveform">
<defs>
  <linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#38bdf8"/><stop offset="0.5" stop-color="#8b5cf6"/><stop offset="1" stop-color="#f472b6"/></linearGradient>
  <clipPath id="c"><rect x="40" y="0" width="{W-80}" height="{H}"><animate attributeName="width" values="0;{W-80};{W-80};0" keyTimes="0;0.7;0.95;1" dur="8s" repeatCount="indefinite"/></rect></clipPath>
</defs>
<path d="{line}" fill="none" stroke="#8b949e" stroke-opacity="0.25" stroke-width="1.5"/>
<path d="{line}" fill="none" stroke="url(#g)" stroke-width="2" clip-path="url(#c)"/>
</svg>
'''


# --------------------------------------------------------------------------- #
# Project cards
# --------------------------------------------------------------------------- #
def chips_svg(chips, x, y, accent, th, size=13):
    out = []
    for c in chips:
        w = text_width(c, size) + 22
        out.append(
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="26" rx="13" fill="{accent}" fill-opacity="{th["chip_alpha"]}" stroke="{accent}" stroke-opacity="{th["stroke_alpha"]}"/>'
            f'<text x="{x + w/2:.1f}" y="{y+17.5}" text-anchor="middle" font-family="{SANS}" font-size="{size}" font-weight="600" fill="{accent}">{escape(c)}</text>')
        x += w + 8
    return "".join(out), x


def build_card(theme, kicker, title, lines, chips, metric, metric_label, accent):
    th = THEMES[theme]
    W, H = 600, 214
    desc = "".join(
        f'<text x="32" y="{116 + i*23}" font-family="{SANS}" font-size="15.5" fill="{th["text"]}">{escape(l)}</text>'
        for i, l in enumerate(lines))
    chip_markup, _ = chips_svg(chips, 32, 166, accent, th)
    metric_markup = ""
    if metric:
        metric_markup = (
            f'<text x="{W-32}" y="84" text-anchor="end" font-family="{SANS}" font-size="28" font-weight="800" fill="{accent}">{escape(metric)}</text>'
            f'<text x="{W-32}" y="104" text-anchor="end" font-family="{SANS}" font-size="12" fill="{th["faint"]}">{escape(metric_label)}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(title)}">
<title>{escape(title)}</title>
<defs><linearGradient id="top" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{accent}"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></linearGradient>
<clipPath id="r"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16"/></clipPath></defs>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="{th["bg"]}" stroke="{th["border"]}" stroke-width="1.5"/>
<rect x="1" y="1" width="{W-2}" height="4" fill="url(#top)" clip-path="url(#r)"/>
<circle cx="37" cy="40" r="5" fill="{accent}"><animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite"/></circle>
<text x="50" y="45" font-family="{SANS}" font-size="12.5" font-weight="700" letter-spacing="1.6" fill="{accent}">{escape(kicker)}</text>
<text x="32" y="82" font-family="{SANS}" font-size="25" font-weight="700" fill="{th["title"]}">{escape(title)}</text>
{desc}
{metric_markup}
{chip_markup}
<text x="{W-32}" y="184" text-anchor="end" font-family="{SANS}" font-size="13" fill="{th["faint"]}">view repo →</text>
</svg>
'''


def build_featured(theme):
    th = THEMES[theme]
    acc = "#38bdf8" if theme == "dark" else "#0369a1"
    hi = "#fbbf24" if theme == "dark" else "#b45309"
    W, H = 1200, 300
    bars = [("Video-Foley (released)", 0.388), ("Video2RMS arch.", 0.511),
            ("ReWaS-style", 0.532), ("ImpactFormer", 0.647)]
    bx0, bx1, by0 = 700, 1150, 92
    bw = bx1 - bx0 - 170
    rows = []
    for i, (name, v) in enumerate(bars):
        y = by0 + i * 40
        is_ours = name == "ImpactFormer"
        col = hi if is_ours else (acc if theme == "dark" else "#57606a")
        op = 1 if is_ours else 0.55
        w = v / 0.70 * bw
        rows.append(
            f'<text x="{bx0+160}" y="{y+17}" text-anchor="end" font-family="{SANS}" font-size="14" font-weight="{700 if is_ours else 400}" fill="{th["title"] if is_ours else th["text"]}">{escape(name)}</text>'
            f'<rect x="{bx0+172}" y="{y+3}" width="{bw:.1f}" height="20" rx="5" fill="{th["panel"]}"/>'
            f'<rect x="{bx0+172}" y="{y+3}" width="{w:.1f}" height="20" rx="5" fill="{col}" fill-opacity="{op}">'
            f'<animate attributeName="width" values="0;{w:.1f};{w:.1f}" keyTimes="0;0.25;1" dur="6s" begin="{i*0.15:.2f}s" repeatCount="indefinite" calcMode="spline" keySplines="0.2 0.8 0.2 1;0 0 1 1"/></rect>'
            f'<text x="{bx0+172+w+8:.1f}" y="{y+18}" font-family="{MONO}" font-size="13" font-weight="700" fill="{col}">{v:.3f}</text>')
    chip_markup, _ = chips_svg(["PyTorch", "Transformer", "DINOv2", "Synchformer", "Greatest Hits"], 40, 232, acc, th)
    lines = ["Predicts every impact in a silent video: when it happens, how loud",
             "it peaks and how long it rings. A differentiable renderer turns the",
             "events into the loudness envelope that drives a Foley generator."]
    desc = "".join(f'<text x="40" y="{130 + i*24}" font-family="{SANS}" font-size="16" fill="{th["text"]}">{escape(l)}</text>' for i, l in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="ImpactFormer: onset F1 at 25 ms of 0.647 versus 0.388 for Video-Foley">
<title>ImpactFormer</title>
<defs><linearGradient id="top" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{acc}"/><stop offset="0.5" stop-color="#8b5cf6"/><stop offset="1" stop-color="{hi}"/></linearGradient>
<clipPath id="r"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18"/></clipPath></defs>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="{th["bg"]}" stroke="{th["border"]}" stroke-width="1.5"/>
<rect x="1" y="1" width="{W-2}" height="5" fill="url(#top)" clip-path="url(#r)"/>
<text x="40" y="52" font-family="{SANS}" font-size="13" font-weight="700" letter-spacing="1.8" fill="{acc}">FEATURED RESEARCH · M.TECH PROJECT</text>
<text x="40" y="98" font-family="{SANS}" font-size="38" font-weight="800" letter-spacing="-0.6" fill="{th["title"]}">ImpactFormer</text>
{desc}
{chip_markup}
<text x="{bx0}" y="58" font-family="{SANS}" font-size="13" font-weight="700" letter-spacing="1.2" fill="{th["faint"]}">ONSET F1 @ 25 MS · GREATEST HITS TEST SET</text>
{"".join(rows)}
<text x="{bx0}" y="{by0+4*40+24}" font-family="{SANS}" font-size="13.5" fill="{th["text"]}"><tspan font-weight="700" fill="{hi}">+67%</tspan> over the released Video-Foley envelope · <tspan font-weight="700" fill="{th["title"]}">13.5 M</tspan> parameters, 6× fewer</text>
</svg>
'''


CARD_SPECS = [
    ("label-efficient-vision", "DEEP LEARNING", "Label-Efficient Vision",
     ["Frozen DINOv2 features vs a ResNet from scratch", "on CIFAR-10, from 1 to 4,500 labels per class."],
     ["PyTorch", "DINOv2", "scikit-learn"], "90.7%", "acc · 10 labels/class", ("#22d3ee", "#0e7490")),
    ("ppo-robot-navigation", "REINFORCEMENT LEARNING", "PPO Robot Navigation",
     ["A from-scratch PPO policy steers a lidar rover", "to goals through cluttered, unseen worlds."],
     ["PyTorch", "PPO", "NumPy"], "83.6%", "success · dense worlds", ("#4ade80", "#15803d")),
    ("data-analyst-agent", "AGENTIC AI", "Data Analyst Agent",
     ["Claude tool-use agent that writes and runs pandas", "in a sandbox, with traces and a graded eval set."],
     ["Claude API", "Tool use", "pandas"], "14", "graded eval questions", ("#e879f9", "#a21caf")),
    ("co2-forecasting", "DATA SCIENCE", "CO2 Forecasting",
     ["Gap filling chosen by a masking experiment, then", "seven forecasters in a rolling-origin backtest."],
     ["pandas", "statsmodels", "LightGBM"], "0.51", "MASE · SARIMA", ("#2dd4bf", "#0f766e")),
    ("python-code-gpt", "LANGUAGE MODELS", "Python Code GPT",
     ["A GPT and a BPE tokenizer written from scratch,", "trained on the CPython standard library."],
     ["PyTorch", "Transformers", "BPE"], "1.23", "bits/byte · xz 1.68", ("#f87171", "#b91c1c")),
    ("robot-state-estimation", "PROBABILISTIC ROBOTICS", "Robot State Estimation",
     ["EKF, UKF and particle filters localise a robot,", "compared over 100 Monte Carlo runs each."],
     ["NumPy", "Kalman filters", "SciPy"], "12×", "PF vs EKF error · camera", ("#60a5fa", "#1d4ed8")),
    ("reliable-vision", "TRUSTWORTHY ML", "Reliable Vision",
     ["Calibration, conformal prediction sets and", "unseen-class detection for image classifiers."],
     ["scikit-learn", "DINOv2", "Conformal"], "95.0%", "coverage · 95% target", ("#facc15", "#a16207")),
    ("ab-testing-statistics", "EXPERIMENTATION", "A/B Testing Statistics",
     ["Peeking, sequential tests, CUPED and broken splits,", "measured on thousands of simulated experiments."],
     ["NumPy", "SciPy", "Monte Carlo"], "27%", "false positives · peeking", ("#fb923c", "#c2410c")),
    ("diffusion-from-scratch", "GENERATIVE AI", "Diffusion from Scratch",
     ["Class-conditional DDPM and DDIM written from scratch,", "trained on a laptop CPU, with guidance trade-offs."],
     ["PyTorch", "Diffusion", "U-Net"], "6.0", "FID · real digits 7.5", ("#f472b6", "#be185d")),
    ("autonomous-surveillance-robot", "ROBOTICS", "Surveillance Robot",
     ["Raspberry Pi rover: YOLOv8 person detection, a CNN", "intruder classifier, P-control tracking, obstacle stop."],
     ["Python", "PyTorch", "OpenCV", "Flask", "GPIO"], "", "", ("#34d399", "#047857")),
    ("guardzilla", "SECURITY AI", "GUARDZILLA",
     ["Face-recognition camera with ArcFace enrollment,", "ByteTrack and a pan-tilt mount that follows intruders."],
     ["FastAPI", "YOLOv8", "Next.js", "SQLite"], "", "", ("#fb7185", "#be123c")),
    ("Deepfake_detection-RNN-LSTM-GRU", "DEEPFAKE DETECTION", "Temporal Deepfakes",
     ["EfficientNet-B0 frame embeddings read by RNN,", "LSTM and GRU with attention on FaceForensics++."],
     ["TensorFlow", "Keras", "Attention"], "0.954", "F1 · GRU", ("#38bdf8", "#0369a1")),
    ("Deepfake_AE-GAN", "GENERATIVE MODELS", "Autoencoder + DCGAN",
     ["Residual autoencoder and self-attention DCGAN", "trained from scratch on 60k CelebA faces."],
     ["PyTorch", "DCGAN", "PCA / t-SNE"], "0.842", "SSIM · AE", ("#a78bfa", "#6d28d9")),
    ("happytrip-bus-booking", "FULL STACK", "HappyTrip Booking",
     ["Bus reservation platform with seat maps, tickets", "and vouchers over a 14-endpoint REST API."],
     ["Angular", "Spring Boot", "MySQL"], "14", "REST endpoints", ("#818cf8", "#4338ca")),
    ("chess-android", "ANDROID", "Chess Master",
     ["Two-player chess with castling, en passant,", "promotion, checkmate detection and a clock."],
     ["Java", "Android SDK", "Gradle"], "", "", ("#fbbf24", "#b45309")),
    ("flamApp_submission", "NUMERICAL METHODS", "Curve Parameter Fit",
     ["Recovers θ, M and X of a rotated parametric curve", "from point data, using only the standard library."],
     ["Python", "Optimisation", "Desmos"], "θ=30°", "M=0.03 · X=55", ("#fb923c", "#c2410c")),
    ("portfolio", "WEB", "Portfolio",
     ["Personal site with projects, publications and", "experience, served by GitHub Pages."],
     ["HTML", "CSS", "JavaScript"], "", "", ("#f472b6", "#be185d")),
]


def main() -> None:
    CARDS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "header.svg").write_text(build_header(), encoding="utf-8")
    (ASSETS / "footer.svg").write_text(build_footer(), encoding="utf-8")
    for theme in THEMES:
        (ASSETS / f"featured-{theme}.svg").write_text(build_featured(theme), encoding="utf-8")
        for repo, kicker, title, lines, chips, metric, mlabel, (dark, light) in CARD_SPECS:
            accent = dark if theme == "dark" else light
            svg = build_card(theme, kicker, title, lines, chips, metric, mlabel, accent)
            (CARDS / f"{repo}-{theme}.svg").write_text(svg, encoding="utf-8")
    print("assets written to", ASSETS)


if __name__ == "__main__":
    main()
