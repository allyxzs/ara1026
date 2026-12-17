# ARA 1026 — Guía de Suelo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo de la Guía de Suelo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo de la Guía de Suelo">

**Recorra la ruta de decisión antes de recorrer el campo.**

La Guía de Suelo es un agente local y privado que convierte cinco datos
de un campo — pH, textura, humedad, drenaje y objetivo/cultivo — en
recomendaciones de manejo priorizadas y explicadas: corrección de la
acidez (con estimación aproximada de cal y advertencia honesta),
cobertura del suelo, ventana de siembra y drenaje. Todo funciona en su
máquina; nada se envía a ninguna parte.

> ⚠️ Orientación educativa. **No** sustituye un análisis de suelo en
> laboratorio ni a un agrónomo calificado. Las cifras de cal son
> aproximaciones gruesas, no prescripciones.

## Qué hace

- **Corrección** — compara su pH con la meta del cultivo y estima la cal
  en t/ha según la textura (la arena pide mucho menos que la arcilla),
  con rango plausible y recordatorio de confirmar con análisis.
- **Cobertura** — cobertura viva / acolchado ajustado a suelo seco-arenoso
  o húmedo-arcilloso, reforzado cuando la materia orgánica es baja.
- **Siembra** — veredicto claro: sembrar ahora, sembrar en humedad o
  esperar (con la prueba del puñado apretado).
- **Drenaje** — camas elevadas y canales superficiales para mal drenaje;
  materia orgánica y riego ligero cuando el agua escapa rápido.
- **Nota de preparación** (0–100) y **ruta de decisión clicable** en la
  interfaz web: corrección → cobertura → siembra → drenaje, cada paso
  abriendo su recomendación detallada.
- **Trilingüe**: interfaz completa en inglés (predeterminado), portugués y
  español, con selector visible y preferencia guardada.

## Demo (salida real)

Determinista, sin conexión, campo ficticio fijo (2026-12-17): pH 5,2,
franco-arcillosa, húmedo, mal drenaje, hortalizas.

```console
$ ./bin/ara1026 demo --lang es
{
  "agent": "ara1026",
  "target_ph": 6.5,
  "lime_estimate_t_ha": 2.6,
  "lime_range_t_ha": [1.8, 3.4],
  "readiness": 35,
  "verdict": "wait",
  "recommendations": [
    {"category": "planting",   "score": 95, "title": "Esperar — suelo demasiado húmedo para sembrar"},
    {"category": "correction", "score": 90, "title": "Corregir la acidez con cal agrícola"},
    {"category": "drainage",   "score": 88, "title": "Resolver el drenaje antes de que lo resuelva a usted"},
    {"category": "cover",      "score": 80, "title": "Cobertura para proteger la estructura"}
  ]
}
```

(Resumido para lectura; el comando imprime el JSON completo con las
justificaciones.)

![Interfaz de la Guía de Suelo](assets/print.png)

![Gráfico de prioridades de las recomendaciones](assets/grafico.svg)

## Cómo ejecutar

Requiere Python 3.10+ (solo biblioteca estándar, cero dependencias).

```bash
./bin/ara1026 demo                          # demo determinista
./bin/ara1026 guide exemplo/campo.json      # guiar su propio campo
./bin/ara1026 guide exemplo/campo.json --lang es
./bin/ara1026 grafico assets/grafico.svg    # regenerar el gráfico
./bin/ara1026 serve                         # interfaz web
./bin/ara1026 --version
```

Luego abra <http://127.0.0.1:10260>. El servidor escucha **solo** en
127.0.0.1:10260.

Formato del JSON de campo:

```json
{"ph": 5.2, "texture": "clay_loam", "moisture": "wet",
 "drainage": "poor", "crop": "vegetables", "organic_matter_pct": 1.8}
```

Texturas: `sand`, `sandy_loam`, `loam`, `clay_loam`, `clay` ·
Humedad: `dry`, `moderate`, `wet`, `saturated` ·
Drenaje: `poor`, `moderate`, `good`, `excessive` ·
Cultivos: `vegetables`, `corn`, `beans`, `pasture`, `orchard`,
`cover_crop`, `generic`. También se aceptan alias en portugués/español.

## API

| Ruta | Descripción |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1026", "porta": 10260}` |
| `GET /api/demo?lang=en\|pt\|es` | resultado de la demo determinista |
| `POST /api/guide` | JSON del campo (+ `"lang"` opcional) → recomendaciones |

## Pruebas

```bash
make test    # pruebas unitarias + API + trilingüe (sin conexión)
make check   # pruebas + demo + ejemplo + gráfico byte a byte
```

## Privacidad

Local y privado por diseño: solo biblioteca estándar, sin cuenta, sin
nube, sin CDN, sin telemetría. Los datos de su campo nunca salen de su
máquina.

## Límites honestos

- La estimación de cal usa un factor simple por textura; la dosis real
  exige saturación por bases / método tampón, calidad de la cal y
  profundidad.
- Los pH meta son rangos agronómicos comunes, no específicos de variedad.
- No lee clima, mapas ni informes de laboratorio, y no puede ver su
  campo. Ante la duda, busque un agrónomo o asistencia técnica local.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Vea [LICENSE](LICENSE).
