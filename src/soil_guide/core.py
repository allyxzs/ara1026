"""ARA 1026 Soil Guide — local, private soil-management decision rules.

Educational guidance only: it does not replace a soil laboratory analysis
or a qualified agronomist. Pure standard library, zero dependencies.
"""
import html

VERSAO = "1.0.0"
AGENTE = "ara1026"
PORTA = 10260
DATA_DEMO = "2026-12-17"
LANGS = ("en", "pt", "es")

TEXTURES = ("sand", "sandy_loam", "loam", "clay_loam", "clay")
MOISTURES = ("dry", "moderate", "wet", "saturated")
DRAINAGES = ("poor", "moderate", "good", "excessive")
CROPS = ("vegetables", "corn", "beans", "pasture", "orchard", "cover_crop", "generic")

TARGET_PH = {
    "vegetables": 6.5, "corn": 6.2, "beans": 6.3, "pasture": 6.0,
    "orchard": 6.4, "cover_crop": 6.0, "generic": 6.3,
}
# Approximate tonnes of limestone per hectare to raise pH by one unit,
# by texture (buffering capacity grows with clay content). Rough estimate.
LIME_FACTOR = {"sand": 0.8, "sandy_loam": 1.2, "loam": 1.6, "clay_loam": 2.0, "clay": 2.4}

ALIASES = {
    "areia": "sand", "arenoso": "sand", "franco_arenoso": "sandy_loam",
    "franco": "loam", "franco_argiloso": "clay_loam", "argila": "clay",
    "argiloso": "clay", "arena": "sand", "franco_arenosa": "sandy_loam",
    "franca": "loam", "franco_arcillosa": "clay_loam", "arcilla": "clay",
    "seco": "dry", "moderado": "moderate", "moderada": "moderate",
    "umido": "wet", "úmido": "wet", "húmedo": "wet", "saturado": "saturated",
    "saturada": "saturated", "ruim": "poor", "mala": "poor", "boa": "good",
    "buena": "good", "excessiva": "excessive", "excesivo": "excessive",
    "hortalicas": "vegetables", "hortaliças": "vegetables", "hortalizas": "vegetables",
    "milho": "corn", "maíz": "corn", "feijao": "beans", "feijão": "beans",
    "frijol": "beans", "pastagem": "pasture", "pasto": "pasture",
    "pomar": "orchard", "huerto": "orchard", "cobertura": "cover_crop",
    "generico": "generic", "genérico": "generic",
}

NAMES = {
    "en": {"sand": "sand", "sandy_loam": "sandy loam", "loam": "loam",
           "clay_loam": "clay loam", "clay": "clay", "vegetables": "vegetables",
           "corn": "corn", "beans": "beans", "pasture": "pasture",
           "orchard": "orchard", "cover_crop": "cover crop", "generic": "general planting"},
    "pt": {"sand": "areia", "sandy_loam": "franco-arenoso", "loam": "franco",
           "clay_loam": "franco-argiloso", "clay": "argila", "vegetables": "hortaliças",
           "corn": "milho", "beans": "feijão", "pasture": "pastagem",
           "orchard": "pomar", "cover_crop": "planta de cobertura", "generic": "plantio geral"},
    "es": {"sand": "arena", "sandy_loam": "franco-arenosa", "loam": "franca",
           "clay_loam": "franco-arcillosa", "clay": "arcilla", "vegetables": "hortalizas",
           "corn": "maíz", "beans": "frijol", "pasture": "pasto",
           "orchard": "huerto", "cover_crop": "cultivo de cobertura", "generic": "siembra general"},
}

# action code -> lang -> (title, reason template)
TEXTS = {
    "apply_lime": {
        "en": ("Correct acidity with limestone",
               "pH {ph} is below the {target} target for {crop}. A rough estimate is {lime} t/ha of limestone (plausible range {lime_low}–{lime_high} t/ha for {texture} soil), split into two passes and incorporated 60–90 days before planting. This is an approximation: confirm with a soil analysis (base saturation / buffer method) before buying or spreading."),
        "pt": ("Corrigir a acidez com calcário",
               "O pH {ph} está abaixo da meta {target} para {crop}. Estimativa aproximada: {lime} t/ha de calcário (faixa plausível {lime_low}–{lime_high} t/ha em solo {texture}), parcelado em duas passadas e incorporado 60–90 dias antes do plantio. É uma aproximação: confirme com análise de solo (saturação por bases / método tampão) antes de comprar ou aplicar."),
        "es": ("Corregir la acidez con cal agrícola",
               "El pH {ph} está por debajo de la meta {target} para {crop}. Estimación aproximada: {lime} t/ha de cal (rango plausible {lime_low}–{lime_high} t/ha en suelo {texture}), dividida en dos pasadas e incorporada 60–90 días antes de sembrar. Es una aproximación: confírmela con un análisis de suelo antes de comprar o aplicar."),
    },
    "maintain_ph": {
        "en": ("pH is in the comfort zone",
               "pH {ph} is close to the {target} target for {crop}. No limestone now; re-test every 1–2 years and keep organic matter coming so the pH stays buffered."),
        "pt": ("pH na zona de conforto",
               "O pH {ph} está perto da meta {target} para {crop}. Sem calcário agora; repita a análise a cada 1–2 anos e mantenha o aporte de matéria orgânica para o pH ficar tamponado."),
        "es": ("pH en la zona de confort",
               "El pH {ph} está cerca de la meta {target} para {crop}. Sin cal por ahora; repita el análisis cada 1–2 años y mantenga el aporte de materia orgánica para amortiguar el pH."),
    },
    "reduce_alkalinity": {
        "en": ("Ease off alkalinity inputs",
               "pH {ph} is above the {target} target for {crop}. Stop limestone, ash and alkaline amendments; favour organic matter and ammonium-based fertilisers only under technical advice. Elemental sulfur is a laboratory-guided decision, not a guess."),
        "pt": ("Reduzir entradas alcalinas",
               "O pH {ph} está acima da meta {target} para {crop}. Suspenda calcário, cinzas e corretivos alcalinos; priorize matéria orgânica e fertilizantes amoniacais só com orientação técnica. Enxofre elementar é decisão guiada por análise, não chute."),
        "es": ("Reducir los aportes alcalinos",
               "El pH {ph} está por encima de la meta {target} para {crop}. Suspenda cal, cenizas y enmiendas alcalinas; priorice la materia orgánica y fertilizantes amoniacales solo con orientación técnica. El azufre elemental se decide con análisis, no a ojo."),
    },
    "cover_dry_sandy": {
        "en": ("Cover to hold water",
               "Dry, light soil loses moisture fast. Keep a living cover or a 5–8 cm mulch layer (straw, leaves, grass clippings) between rows; it shades the surface, slows evaporation and feeds soil life."),
        "pt": ("Cobertura para segurar a água",
               "Solo seco e leve perde umidade rápido. Mantenha cobertura viva ou camada de 5–8 cm de palhada (palha, folhas, aparas) entre as linhas; ela sombreia a superfície, freia a evaporação e alimenta a vida do solo."),
        "es": ("Cobertura para retener el agua",
               "El suelo seco y ligero pierde humedad rápido. Mantenga cobertura viva o una capa de 5–8 cm de acolchado (paja, hojas, recortes) entre hileras; sombrea la superficie, frena la evaporación y alimenta la vida del suelo."),
    },
    "cover_wet_clay": {
        "en": ("Cover to protect structure",
               "Wet, heavy soil compacts and seals at the surface. A living cover with strong roots (grasses, legumes) opens channels, protects against rain impact and keeps traffic off bare clay."),
        "pt": ("Cobertura para proteger a estrutura",
               "Solo úmido e pesado compacta e sela a superfície. Cobertura viva de raízes fortes (gramíneas, leguminosas) abre canais, protege do impacto da chuva e evita tráfego sobre argila nua."),
        "es": ("Cobertura para proteger la estructura",
               "El suelo húmedo y pesado se compacta y se sella en la superficie. Una cobertura viva de raíces fuertes (gramíneas, leguminosas) abre canales, protege del impacto de la lluvia y evita el tránsito sobre arcilla desnuda."),
    },
    "cover_standard": {
        "en": ("Keep the soil covered",
               "Bare soil erodes and overheats. Aim for living cover or mulch year-round; terminate cover crops by mowing or rolling instead of tilling, so roots keep holding the soil."),
        "pt": ("Manter o solo coberto",
               "Solo nu erode e superaquece. Busque cobertura viva ou palhada o ano todo; termine as plantas de cobertura roçando ou rolando, sem revolver, para as raízes seguirem segurando o solo."),
        "es": ("Mantener el suelo cubierto",
               "El suelo desnudo se erosiona y se sobrecalienta. Busque cobertura viva o acolchado todo el año; termine los cultivos de cobertura segando o rolando, sin labrar, para que las raíces sigan sujetando el suelo."),
    },
    "wait_to_plant": {
        "en": ("Wait — soil is too wet to plant",
               "Saturated soil smears, compacts and suffocates seeds. Wait until a squeezed handful forms a ball that crumbles when poked, and no water shines on the surface. Working it now costs structure for seasons."),
        "pt": ("Esperar — solo úmido demais para plantar",
               "Solo saturado lambuza, compacta e sufoca as sementes. Espere até um punhado apertado formar uma bola que esfarela ao cutucar, sem água brilhando na superfície. Mexer agora custa estrutura por safras."),
        "es": ("Esperar — suelo demasiado húmedo para sembrar",
               "El suelo saturado se embarra, se compacta y asfixia las semillas. Espere hasta que un puñado apretado forme una bola que se desmorone al tocarla, sin agua brillando en la superficie. Trabajarlo ahora cuesta estructura por temporadas."),
    },
    "plant_after_rain": {
        "en": ("Plant into moisture, then mulch",
               "The soil is dry: sow right after rain or irrigate the furrow, plant slightly deeper within the crop's safe range, and mulch immediately so the seedbed does not dry out before emergence."),
        "pt": ("Plantar na umidade e cobrir em seguida",
               "O solo está seco: semeie logo após a chuva ou irrigue o sulco, plante um pouco mais fundo dentro da faixa segura da cultura e cubra na hora para o leito não secar antes da emergência."),
        "es": ("Sembrar en humedad y cubrir enseguida",
               "El suelo está seco: siembre justo después de la lluvia o riegue el surco, siembre un poco más profundo dentro del rango seguro del cultivo y cubra de inmediato para que la cama no se seque antes de emerger."),
    },
    "plant_now": {
        "en": ("Good planting window",
               "Moisture and drainage are in a workable range. Plant now, keep rows on the contour on any slope, and avoid walking on prepared beds."),
        "pt": ("Boa janela de plantio",
               "Umidade e drenagem estão em faixa trabalhável. Plante agora, mantenha as linhas em nível em qualquer declive e evite pisar nos canteiros preparados."),
        "es": ("Buena ventana de siembra",
               "La humedad y el drenaje están en un rango trabajable. Siembre ahora, mantenga las hileras a nivel en cualquier pendiente y evite pisar las camas preparadas."),
    },
    "improve_drainage": {
        "en": ("Fix drainage before it fixes you",
               "Poor drainage drowns roots and delays every operation. Start with raised beds (20–30 cm), shallow surface channels to a safe outlet and no traffic while wet; subsurface drains are a designed, costed step — get local technical help first."),
        "pt": ("Resolver a drenagem antes que ela resolva você",
               "Drenagem ruim afoga raízes e atrasa tudo. Comece com canteiros elevados (20–30 cm), canais superficiais rasos até uma saída segura e zero tráfego com solo úmido; drenos subterrâneos são etapa projetada e orçada — busque assistência técnica local antes."),
        "es": ("Resolver el drenaje antes de que lo resuelva a usted",
               "El mal drenaje ahoga raíces y retrasa todo. Empiece con camas elevadas (20–30 cm), canales superficiales someros hacia una salida segura y cero tránsito con suelo húmedo; los drenes subterráneos son una etapa diseñada y presupuestada: busque asistencia técnica local primero."),
    },
    "slow_water_loss": {
        "en": ("Slow down water loss",
               "Water drains away too fast for roots to use it. Build organic matter (compost, cover crops), mulch the surface and prefer frequent, light irrigation over rare soakings."),
        "pt": ("Frear a perda de água",
               "A água drena rápido demais para as raízes aproveitarem. Construa matéria orgânica (composto, cobertura viva), cubra a superfície e prefira irrigação leve e frequente a encharcamentos raros."),
        "es": ("Frenar la pérdida de agua",
               "El agua drena demasiado rápido para que las raíces la aprovechen. Construya materia orgánica (compost, cobertura viva), cubra la superficie y prefiera riego ligero y frecuente a encharcamientos raros."),
    },
    "maintain_drainage": {
        "en": ("Drainage is working — keep it that way",
               "Drainage is in a healthy range. Protect it: keep outlets clear, avoid compaction from machinery on wet days and keep living roots in the ground as much of the year as possible."),
        "pt": ("Drenagem funcionando — mantenha assim",
               "A drenagem está em faixa saudável. Proteja-a: saídas desobstruídas, nada de compactar com máquina em dia úmido e raízes vivas no solo o máximo do ano."),
        "es": ("El drenaje funciona: manténgalo así",
               "El drenaje está en un rango saludable. Protégalo: salidas despejadas, nada de compactar con maquinaria en días húmedos y raíces vivas en el suelo la mayor parte del año."),
    },
}

DISCLAIMER = {
    "en": "Educational guidance only. It does not replace a soil laboratory analysis or a qualified agronomist; limestone figures are rough approximations.",
    "pt": "Orientação educacional. Não substitui análise de solo em laboratório nem agrônomo qualificado; os números de calcário são aproximações grosseiras.",
    "es": "Orientación educativa. No sustituye un análisis de suelo en laboratorio ni a un agrónomo calificado; las cifras de cal son aproximaciones gruesas.",
}

CATEGORIES = ("correction", "cover", "planting", "drainage")


class ErroSolo(ValueError):
    pass


def _norm(value, allowed, field):
    if not isinstance(value, str) or not value.strip():
        raise ErroSolo(f"field '{field}' is required (one of: {', '.join(allowed)})")
    v = value.strip().lower().replace(" ", "_").replace("-", "_")
    v = ALIASES.get(v, v)
    if v not in allowed:
        raise ErroSolo(f"invalid {field}: {value!r} (one of: {', '.join(allowed)})")
    return v


def normalize(data):
    if not isinstance(data, dict):
        raise ErroSolo("input must be a JSON object")
    try:
        ph = float(data.get("ph"))
    except (TypeError, ValueError):
        raise ErroSolo("field 'ph' is required and must be a number")
    if not 0.0 <= ph <= 14.0:
        raise ErroSolo("ph must be between 0 and 14")
    om = data.get("organic_matter_pct")
    if om is not None:
        try:
            om = float(om)
        except (TypeError, ValueError):
            raise ErroSolo("organic_matter_pct must be a number")
        if not 0.0 <= om <= 30.0:
            raise ErroSolo("organic_matter_pct must be between 0 and 30")
    return {
        "ph": round(ph, 2),
        "texture": _norm(data.get("texture"), TEXTURES, "texture"),
        "moisture": _norm(data.get("moisture"), MOISTURES, "moisture"),
        "drainage": _norm(data.get("drainage"), DRAINAGES, "drainage"),
        "crop": _norm(data.get("crop") or data.get("goal") or "generic", CROPS, "crop"),
        "organic_matter_pct": om,
        "date": str(data.get("date") or DATA_DEMO),
    }


def _priority(score):
    return "high" if score >= 70 else "medium" if score >= 40 else "low"


def guide(data, lang="en"):
    """Return prioritised soil-management recommendations for one field."""
    if lang not in LANGS:
        raise ErroSolo(f"invalid lang: {lang!r} (one of: en, pt, es)")
    f = normalize(data)
    target = TARGET_PH[f["crop"]]
    ph, texture, moisture, drainage = f["ph"], f["texture"], f["moisture"], f["drainage"]
    deficit = round(target - ph, 2)

    lime = lime_low = lime_high = None
    if deficit > 0.2:
        lime = round(deficit * LIME_FACTOR[texture], 1)
        lime_low, lime_high = round(lime * 0.7, 1), round(lime * 1.3, 1)
        corr = ("apply_lime", 90 if deficit >= 1.0 else 75 if deficit >= 0.5 else 55)
    elif deficit < -0.5:
        corr = ("reduce_alkalinity", 65 if deficit <= -1.0 else 50)
    else:
        corr = ("maintain_ph", 20)

    if moisture == "dry" or texture in ("sand", "sandy_loam"):
        cover = ("cover_dry_sandy", 80 if moisture == "dry" else 60)
    elif moisture in ("wet", "saturated") or texture in ("clay", "clay_loam"):
        cover = ("cover_wet_clay", 70)
    else:
        cover = ("cover_standard", 45)
    if f["organic_matter_pct"] is not None and f["organic_matter_pct"] < 2.0:
        cover = (cover[0], min(95, cover[1] + 10))

    if moisture == "saturated" or (moisture == "wet" and drainage == "poor"):
        planting = ("wait_to_plant", 95)
    elif moisture == "dry":
        planting = ("plant_after_rain", 65)
    elif moisture == "wet":
        planting = ("wait_to_plant", 70)
    else:
        planting = ("plant_now", 30)

    if drainage == "poor":
        drain = ("improve_drainage", 88)
    elif drainage == "excessive":
        drain = ("slow_water_loss", 70)
    elif drainage == "moderate":
        drain = ("maintain_drainage", 40)
    else:
        drain = ("maintain_drainage", 15)

    params = {
        "ph": f"{ph:.1f}", "target": f"{target:.1f}",
        "crop": NAMES[lang][f["crop"]], "texture": NAMES[lang][texture],
        "lime": lime, "lime_low": lime_low, "lime_high": lime_high,
    }
    recs = []
    for category, (action, score) in zip(CATEGORIES, (corr, cover, planting, drain)):
        title, reason = TEXTS[action][lang]
        recs.append({
            "category": category, "action": action, "score": score,
            "priority": _priority(score), "title": title,
            "reason": reason.format(**params),
        })
    trail = list(recs)
    recs_sorted = sorted(recs, key=lambda r: (-r["score"], CATEGORIES.index(r["category"])))

    readiness = 100 - min(35, abs(deficit) * 22)
    readiness -= {"dry": 15, "moderate": 0, "wet": 12, "saturated": 30}[moisture]
    readiness -= {"poor": 20, "moderate": 8, "good": 0, "excessive": 12}[drainage]
    readiness -= {"sand": 8, "sandy_loam": 4, "loam": 0, "clay_loam": 4, "clay": 8}[texture]
    readiness = max(5, min(98, round(readiness)))
    verdict = "wait" if planting[0] == "wait_to_plant" else (
        "ready" if readiness >= 70 else "prepare_first")

    return {
        "agent": AGENTE, "version": VERSAO, "lang": lang, "date": f["date"],
        "input": f, "target_ph": target, "ph_deficit": deficit,
        "lime_estimate_t_ha": lime,
        "lime_range_t_ha": [lime_low, lime_high] if lime is not None else None,
        "readiness": readiness, "verdict": verdict,
        "recommendations": recs_sorted, "trail": trail,
        "disclaimer": DISCLAIMER[lang],
    }


DEMO_FIELD = {
    "ph": 5.2, "texture": "clay_loam", "moisture": "wet",
    "drainage": "poor", "crop": "vegetables",
    "organic_matter_pct": 1.8, "date": DATA_DEMO,
}


def demo(lang="en"):
    result = guide(DEMO_FIELD, lang=lang)
    result["demo"] = True
    result["note"] = {
        "en": "Deterministic offline demo with fixed fictional field data.",
        "pt": "Demo offline determinística com dados fictícios fixos de campo.",
        "es": "Demo sin conexión determinista con datos ficticios fijos de campo.",
    }[lang]
    return result


def grafico_svg(lang="en"):
    """Deterministic SVG: recommendation priority bars for the demo field."""
    result = demo(lang)
    labels = {
        "en": ("Soil Guide — recommendation priorities (demo field)", "readiness"),
        "pt": ("Guia de Solo — prioridades das recomendações (campo demo)", "prontidão"),
        "es": ("Guía de Suelo — prioridades de las recomendaciones (campo demo)", "preparación"),
    }[lang]
    colors = {"correction": "#d9a441", "cover": "#7ac74f",
               "planting": "#b6f09c", "drainage": "#4fb8a6"}
    rows = []
    for i, rec in enumerate(result["recommendations"]):
        y = 96 + i * 64
        w = int(rec["score"] * 5.2)
        rows.append(
            f'<text x="40" y="{y + 16}" fill="#e8e4d8" font-size="15" '
            f'font-family="sans-serif">{html.escape(rec["category"])}</text>'
            f'<rect x="40" y="{y + 24}" width="520" height="18" rx="9" fill="#232b1e"/>'
            f'<rect x="40" y="{y + 24}" width="{w}" height="18" rx="9" '
            f'fill="{colors[rec["category"]]}"/>'
            f'<text x="{52 + w}" y="{y + 38}" fill="#e8e4d8" font-size="14" '
            f'font-family="sans-serif">{rec["score"]}</text>')
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="640" height="400" '
        'viewBox="0 0 640 400">\n'
        '<rect width="640" height="400" fill="#141a12"/>\n'
        f'<text x="40" y="48" fill="#f2ecd9" font-size="19" font-weight="bold" '
        f'font-family="sans-serif">{html.escape(labels[0])}</text>\n'
        f'<text x="40" y="74" fill="#a9b39a" font-size="14" font-family="sans-serif">'
        f'pH 5.2 → 6.5 · {labels[1]} {result["readiness"]}/100 · {DATA_DEMO}</text>\n'
        + "\n".join(rows) + "\n</svg>\n")
