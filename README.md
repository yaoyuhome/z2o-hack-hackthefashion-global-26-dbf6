# VogueLens AR — AI Virtual Try-On, Drape Physics & Sustainable Fit Studio

> Built for **[HackTheFashion Global'26](https://hackthefashion-global-26.devpost.com/)** (Dec 08 – 31, 2026 · AR/VR, Beginner Friendly, Machine Learning/AI)

## Problem
Online apparel suffers from a **30–40% return rate**, largely driven by sizing guesswork and "bracket buying" (ordering multiple sizes and returning the rest). Returns generate millions of tons of avoidable CO2 emissions and wasted water, while existing virtual try-on tools are heavy, proprietary, or ignore fabric physics (GSM weight, stretch, and drape).

## Solution
**VogueLens AR** is a lightweight, zero-dependency, open-source fashion-tech studio combining:
- **Anthropometric ML Fit Inference (`app.py`)**: Gaussian-kernel multi-zone fit scoring across chest, waist, and hip measurements, factoring in fabric stretch elasticity and silhouette preference (`slim`, `regular`, `oversized`).
- **Real-Time AR Cloth Drape & Tension Mesh (`index.html`)**: Interactive browser-based AR viewport (supporting both live webcam overlay and privacy-first mannequin mode) with fabric-driven stiffness, fold frequency, and wind sway physics.
- **AI Color-Harmony & Eco-Impact Telemetry**: Automatically pairs complementary garments using HSL color harmony and quantifies CO2e and water saved by preventing sizing returns.

## Architecture
- `app.py` — Pure Python 3 core engine (`BodyProfile`, `Garment`, `FashionAIEngine`, `color_harmony_score`, drape physics & eco-impact calculator). Zero external dependencies.
- `test_app.py` — Focused `unittest` suite verifying fit scaling, stretch/preference behavior, drape physics differentiation, color harmony, and input validation.
- `index.html` — Self-contained dark-mode interactive web studio with live HTML5 Canvas AR drape simulation, optional WebRTC webcam overlay, and real-time fit telemetry.

## Quickstart
```bash
# 1. Run the core AI engine CLI demo
python3 app.py

# 2. Run the unit test suite
python3 -m unittest discover -q

# 3. Launch the interactive AR web studio (open index.html directly in any modern browser)
open index.html
```

## Open-Source Charity Support
VogueLens AR is open source. Support open-source maintainers via [Open Collective](https://opencollective.com/opensource).

---

## Ready-to-Paste Devpost Pitch Block

**Inspiration**
Fashion e-commerce has a massive sizing and sustainability crisis: up to 40% of online clothing orders are returned due to poor fit, creating enormous carbon and water waste. We wanted to build a beginner-friendly, open-source AR + AI studio that anyone can run in a browser or Python terminal without proprietary SDKs or cloud lock-in.

**What it does**
VogueLens AR predicts a shopper's optimal size and zone-by-zone tension (Chest, Waist, Hip) from anthropometric measurements and fabric elasticity, renders a live AR cloth drape mesh with physics derived from real fabric specs (GSM, stretch, drape factor), suggests color-harmonized capsule pairings, and estimates the CO2e and water footprint saved by avoiding fit-related returns.

**How we built it**
We built a zero-dependency Python 3 inference and drape-physics engine (`app.py`) verified with `unittest` (`test_app.py`), paired with a self-contained HTML5 Canvas + WebRTC dark-mode AR studio (`index.html`) that mirrors the exact AI scoring and physics math in real time at 60 FPS.

**What's next**
Integrating MediaPipe body-keypoint pose tracking for full-body AR garment pinning, exporting WebXR USDZ/glTF cloth meshes, and connecting open brand size-chart APIs.
