# ARA 1026 — Soil Guide

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Soil Guide demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Soil Guide logo">

**Walk the decision trail before you walk the field.**

Soil Guide is a local, private agent that turns five facts about a field —
pH, texture, moisture, drainage and goal/crop — into prioritised,
explained soil-management recommendations: acidity correction (with a
rough limestone estimate and an honest caveat), soil cover, planting
window and drainage. Everything runs on your machine; nothing is sent
anywhere.

> ⚠️ Educational guidance only. It does **not** replace a soil laboratory
> analysis or a qualified agronomist. Limestone figures are rough
> approximations, not prescriptions.

## What it does

- **Correction** — compares your pH with the crop's target and estimates
  limestone in t/ha by texture (sand needs far less than clay), with a
  plausible range and a reminder to confirm by analysis.
- **Cover** — living cover / mulch advice tuned to dry-sandy or wet-clay
  conditions, boosted when organic matter is low.
- **Planting** — a clear verdict: plant now, plant into moisture, or wait
  (with the squeezed-handful field test).
- **Drainage** — raised beds and surface channels for poor drainage;
  organic matter and light irrigation when water escapes too fast.
- **Readiness score** (0–100) and a **clickable decision trail** in the
  web UI: correction → cover → planting → drainage, each step opening its
  detailed recommendation.
- **Trilingual**: full interface in English (default), Portuguese and
  Spanish, with a visible selector and saved preference.

## Demo (real output)

Deterministic, offline, fixed fictional field (2026-12-17): pH 5.2,
clay loam, wet, poor drainage, vegetables.

```console
$ ./bin/ara1026 demo
{
  "agent": "ara1026",
  "target_ph": 6.5,
  "lime_estimate_t_ha": 2.6,
  "lime_range_t_ha": [1.8, 3.4],
  "readiness": 35,
  "verdict": "wait",
  "recommendations": [
    {"category": "planting",   "score": 95, "title": "Wait — soil is too wet to plant"},
    {"category": "correction", "score": 90, "title": "Correct acidity with limestone"},
    {"category": "drainage",   "score": 88, "title": "Fix drainage before it fixes you"},
    {"category": "cover",      "score": 80, "title": "Cover to protect structure"}
  ]
}
```

(Trimmed for readability; the command prints the full JSON with reasons.)

![Soil Guide interface](assets/print.png)

![Recommendation priorities chart](assets/grafico.svg)

## How to run

Requires Python 3.10+ (standard library only, zero dependencies).

```bash
./bin/ara1026 demo                          # deterministic demo
./bin/ara1026 guide exemplo/campo.json      # guide your own field
./bin/ara1026 guide exemplo/campo.json --lang pt
./bin/ara1026 grafico assets/grafico.svg    # regenerate the chart
./bin/ara1026 serve                         # web UI
./bin/ara1026 --version
```

Then open <http://127.0.0.1:10260>. The server binds **only** to
127.0.0.1:10260.

Field JSON format:

```json
{"ph": 5.2, "texture": "clay_loam", "moisture": "wet",
 "drainage": "poor", "crop": "vegetables", "organic_matter_pct": 1.8}
```

Textures: `sand`, `sandy_loam`, `loam`, `clay_loam`, `clay` ·
Moisture: `dry`, `moderate`, `wet`, `saturated` ·
Drainage: `poor`, `moderate`, `good`, `excessive` ·
Crops: `vegetables`, `corn`, `beans`, `pasture`, `orchard`,
`cover_crop`, `generic`. Portuguese/Spanish aliases are accepted too.

## API

| Route | Description |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1026", "porta": 10260}` |
| `GET /api/demo?lang=en\|pt\|es` | deterministic demo result |
| `POST /api/guide` | field JSON (+ optional `"lang"`) → recommendations |

## Tests

```bash
make test    # unit + API + trilingual tests (offline)
make check   # tests + demo + guide example + chart byte-for-byte diff
```

## Privacy

Local and private by design: standard library only, no account, no cloud,
no CDN, no telemetry. Your field data never leaves your machine.

## Honest limits

- The limestone estimate uses a simple texture factor; real dosing needs
  base saturation / buffer analysis, limestone quality (PRNT) and depth.
- Target pH values are common agronomic ranges, not variety-specific.
- It does not read weather, maps or laboratory reports, and it cannot
  see your field. When in doubt, ask a local agronomist or extension
  service.

## License

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
