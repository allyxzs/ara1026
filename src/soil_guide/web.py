"""Trilingual field-notebook page (EN default, PT, ES). No CDN, no tracking."""
import json

I18N = {
    "en": {
        "title": "Soil Guide", "subtitle": "Practical soil-management decisions, step by step.",
        "badge": "ARA 1026 · local & private · 127.0.0.1:10260",
        "trail_title": "Decision trail", "trail_hint": "Tap a step to read its detailed recommendation.",
        "correction": "Correction", "cover": "Cover", "planting": "Planting", "drainage": "Drainage",
        "form_title": "Your field", "ph": "Soil pH", "texture": "Texture", "moisture": "Moisture",
        "drainage_label": "Drainage", "crop": "Goal / crop", "organic": "Organic matter % (optional)",
        "sand": "Sand", "sandy_loam": "Sandy loam", "loam": "Loam", "clay_loam": "Clay loam", "clay": "Clay",
        "dry": "Dry", "moderate": "Moderate", "wet": "Wet", "saturated": "Saturated",
        "poor": "Poor", "good": "Good", "excessive": "Excessive",
        "vegetables": "Vegetables", "corn": "Corn", "beans": "Beans", "pasture": "Pasture",
        "orchard": "Orchard", "cover_crop": "Cover crop", "generic": "General planting",
        "guide_btn": "Guide my soil", "demo_btn": "Load demo field",
        "readiness": "Readiness", "target_ph": "Target pH", "lime": "Limestone estimate",
        "lime_unit": "t/ha (rough)", "no_lime": "not needed now",
        "high": "High priority", "medium": "Medium priority", "low": "Low priority",
        "ready": "Ready to plant", "prepare_first": "Prepare first, then plant",
        "wait": "Wait before planting", "results": "Prioritised recommendations",
        "error": "Could not guide this field. Check the values and try again.",
        "disclaimer": "Educational guidance only — it does not replace a soil laboratory analysis or a qualified agronomist.",
        "footer": "Runs only on your machine. No account, no cloud, no telemetry.",
    },
    "pt": {
        "title": "Guia de Solo", "subtitle": "Decisões práticas de manejo do solo, passo a passo.",
        "badge": "ARA 1026 · local e privado · 127.0.0.1:10260",
        "trail_title": "Trilha de decisão", "trail_hint": "Toque numa etapa para ler a recomendação detalhada.",
        "correction": "Correção", "cover": "Cobertura", "planting": "Plantio", "drainage": "Drenagem",
        "form_title": "Seu campo", "ph": "pH do solo", "texture": "Textura", "moisture": "Umidade",
        "drainage_label": "Drenagem", "crop": "Objetivo / cultura", "organic": "Matéria orgânica % (opcional)",
        "sand": "Areia", "sandy_loam": "Franco-arenoso", "loam": "Franco", "clay_loam": "Franco-argiloso", "clay": "Argila",
        "dry": "Seco", "moderate": "Moderada", "wet": "Úmido", "saturated": "Saturado",
        "poor": "Ruim", "good": "Boa", "excessive": "Excessiva",
        "vegetables": "Hortaliças", "corn": "Milho", "beans": "Feijão", "pasture": "Pastagem",
        "orchard": "Pomar", "cover_crop": "Planta de cobertura", "generic": "Plantio geral",
        "guide_btn": "Guiar meu solo", "demo_btn": "Carregar campo demo",
        "readiness": "Prontidão", "target_ph": "pH meta", "lime": "Estimativa de calcário",
        "lime_unit": "t/ha (aproximada)", "no_lime": "não precisa agora",
        "high": "Prioridade alta", "medium": "Prioridade média", "low": "Prioridade baixa",
        "ready": "Pronto para plantar", "prepare_first": "Preparar primeiro, plantar depois",
        "wait": "Esperar antes de plantar", "results": "Recomendações priorizadas",
        "error": "Não foi possível guiar este campo. Confira os valores e tente de novo.",
        "disclaimer": "Orientação educacional — não substitui análise de solo em laboratório nem agrônomo qualificado.",
        "footer": "Roda só na sua máquina. Sem conta, sem nuvem, sem telemetria.",
    },
    "es": {
        "title": "Guía de Suelo", "subtitle": "Decisiones prácticas de manejo del suelo, paso a paso.",
        "badge": "ARA 1026 · local y privado · 127.0.0.1:10260",
        "trail_title": "Ruta de decisión", "trail_hint": "Toque un paso para leer su recomendación detallada.",
        "correction": "Corrección", "cover": "Cobertura", "planting": "Siembra", "drainage": "Drenaje",
        "form_title": "Su campo", "ph": "pH del suelo", "texture": "Textura", "moisture": "Humedad",
        "drainage_label": "Drenaje", "crop": "Objetivo / cultivo", "organic": "Materia orgánica % (opcional)",
        "sand": "Arena", "sandy_loam": "Franco-arenosa", "loam": "Franca", "clay_loam": "Franco-arcillosa", "clay": "Arcilla",
        "dry": "Seco", "moderate": "Moderada", "wet": "Húmedo", "saturated": "Saturado",
        "poor": "Malo", "good": "Bueno", "excessive": "Excesivo",
        "vegetables": "Hortalizas", "corn": "Maíz", "beans": "Frijol", "pasture": "Pasto",
        "orchard": "Huerto", "cover_crop": "Cultivo de cobertura", "generic": "Siembra general",
        "guide_btn": "Guiar mi suelo", "demo_btn": "Cargar campo demo",
        "readiness": "Preparación", "target_ph": "pH meta", "lime": "Estimación de cal",
        "lime_unit": "t/ha (aproximada)", "no_lime": "no se necesita ahora",
        "high": "Prioridad alta", "medium": "Prioridad media", "low": "Prioridad baja",
        "ready": "Listo para sembrar", "prepare_first": "Preparar primero, sembrar después",
        "wait": "Esperar antes de sembrar", "results": "Recomendaciones priorizadas",
        "error": "No se pudo guiar este campo. Revise los valores e inténtelo de nuevo.",
        "disclaimer": "Orientación educativa: no sustituye un análisis de suelo en laboratorio ni a un agrónomo calificado.",
        "footer": "Funciona solo en su máquina. Sin cuenta, sin nube, sin telemetría.",
    },
}

_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 1026 — Soil Guide</title>
<style>
*{box-sizing:border-box}
body{margin:0;font-family:Georgia,'Times New Roman',serif;color:#f2ecd9;
 background:radial-gradient(900px 500px at 85% -10%,#2c3a1e 0,transparent 60%),
 radial-gradient(700px 420px at -10% 110%,#3a2c14 0,transparent 55%),#141a12;min-height:100vh}
.wrap{max-width:1080px;margin:0 auto;padding:22px 16px 40px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-start;justify-content:space-between}
h1{margin:0;font-size:clamp(30px,5vw,46px);letter-spacing:.5px}
h1 .leaf{color:#b6f09c}
.sub{color:#c9c2a8;margin:6px 0 0;font-style:italic}
.badge{display:inline-block;margin-top:10px;padding:5px 12px;border:1px solid #d9a44166;
 border-radius:999px;color:#e9c979;font-size:13px;font-family:ui-monospace,monospace}
.langs{display:flex;gap:6px;flex-wrap:wrap}
.langs button{background:#1e2619;color:#c9c2a8;border:1px solid #43512f;border-radius:999px;
 padding:8px 16px;cursor:pointer;font-weight:bold}
.langs button.on{background:#d9a441;color:#241a08;border-color:#d9a441;box-shadow:0 0 18px #d9a44155}
.card{background:linear-gradient(160deg,#ffffff14,#ffffff05);border:1px solid #ffffff22;
 border-radius:20px;padding:18px;margin-top:18px;backdrop-filter:blur(8px);
 box-shadow:0 18px 40px #00000055}
.card h2{margin:0 0 6px;font-size:20px;color:#e9c979}
.hint{color:#a9b39a;margin:0 0 14px;font-size:14px}
.trail{display:flex;flex-wrap:wrap;gap:0;align-items:stretch}
.step{flex:1 1 150px;min-width:140px;background:#1b2316;border:1px solid #43512f;color:#f2ecd9;
 padding:16px 12px;cursor:pointer;text-align:center;position:relative;font-family:inherit}
.step:first-child{border-radius:16px 0 0 16px}.step:last-child{border-radius:0 16px 16px 0}
.step .dot{display:block;width:34px;height:34px;line-height:34px;margin:0 auto 8px;border-radius:50%;
 background:#2c3a1e;border:2px solid #7ac74f;color:#b6f09c;font-weight:bold}
.step.on{background:#2a3319;border-color:#d9a441;box-shadow:inset 0 0 0 1px #d9a441,0 0 22px #d9a44133}
.step.on .dot{background:#d9a441;color:#241a08;border-color:#d9a441}
.step .prio{display:block;margin-top:6px;font-size:12px;color:#e9c979}
.detail{margin-top:14px;border-left:4px solid #d9a441;background:#00000033;
 border-radius:0 14px 14px 0;padding:14px 16px}
.detail h3{margin:0 0 6px;color:#b6f09c}.detail p{margin:0;line-height:1.55;color:#e8e4d8}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px}
label{display:block;font-size:13px;color:#a9b39a;margin-bottom:6px;text-transform:uppercase;letter-spacing:.06em}
input,select{width:100%;padding:11px;border-radius:12px;border:1px solid #43512f;
 background:#10150d;color:#f2ecd9;font-size:16px}
.actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.actions button{border-radius:999px;padding:12px 22px;cursor:pointer;font-weight:bold;font-size:15px}
.primary{background:linear-gradient(90deg,#7ac74f,#b6f09c);color:#16240e;border:0;box-shadow:0 0 24px #7ac74f44}
.ghost{background:transparent;color:#e9c979;border:1px solid #d9a44188}
.stats{display:flex;flex-wrap:wrap;gap:14px;margin-top:6px}
.stat{flex:1 1 160px;background:#00000033;border:1px solid #ffffff1a;border-radius:16px;padding:14px}
.stat .num{font-size:38px;font-weight:bold;color:#b6f09c;line-height:1}
.stat .lbl{color:#a9b39a;font-size:13px;margin-top:6px}
.rec{border:1px solid #ffffff1a;border-radius:14px;padding:13px 15px;margin-top:10px;background:#00000026}
.rec b{color:#f2ecd9}.rec p{margin:5px 0 0;color:#d8d2bd;line-height:1.5}
.pill{display:inline-block;padding:2px 10px;border-radius:999px;font-size:12px;margin-left:8px;
 background:#d9a441;color:#241a08;font-weight:bold;vertical-align:middle}
.pill.medium{background:#7ac74f}.pill.low{background:#43512f;color:#d8d2bd}
.err{color:#ff9d8a;margin-top:10px}
footer{color:#8b9678;font-size:13px;margin-top:22px;line-height:1.6}
@media(max-width:640px){.step{flex:1 1 42%}.step:first-child{border-radius:16px 0 0 0}
 .step:last-child{border-radius:0 0 16px 0}}
</style>
</head>
<body>
<div class="wrap">
<header>
  <div>
    <h1><span class="leaf">❧</span> <span data-i18n="title"></span></h1>
    <p class="sub" data-i18n="subtitle"></p>
    <span class="badge" data-i18n="badge"></span>
  </div>
  <nav class="langs" aria-label="Language">
    <button type="button" data-lang="en">EN</button>
    <button type="button" data-lang="pt">PT</button>
    <button type="button" data-lang="es">ES</button>
  </nav>
</header>

<section class="card">
  <h2 data-i18n="trail_title"></h2>
  <p class="hint" data-i18n="trail_hint"></p>
  <div class="trail" id="trail"></div>
  <div class="detail" id="detail"></div>
</section>

<section class="card">
  <h2 data-i18n="form_title"></h2>
  <div class="grid">
    <div><label for="ph" data-i18n="ph"></label>
      <input id="ph" type="number" step="0.1" min="0" max="14" value="5.2"></div>
    <div><label for="texture" data-i18n="texture"></label>
      <select id="texture">
        <option value="sand" data-i18n="sand"></option>
        <option value="sandy_loam" data-i18n="sandy_loam"></option>
        <option value="loam" data-i18n="loam"></option>
        <option value="clay_loam" data-i18n="clay_loam" selected></option>
        <option value="clay" data-i18n="clay"></option>
      </select></div>
    <div><label for="moisture" data-i18n="moisture"></label>
      <select id="moisture">
        <option value="dry" data-i18n="dry"></option>
        <option value="moderate" data-i18n="moderate"></option>
        <option value="wet" data-i18n="wet" selected></option>
        <option value="saturated" data-i18n="saturated"></option>
      </select></div>
    <div><label for="drainage" data-i18n="drainage_label"></label>
      <select id="drainage">
        <option value="poor" data-i18n="poor" selected></option>
        <option value="moderate" data-i18n="moderate"></option>
        <option value="good" data-i18n="good"></option>
        <option value="excessive" data-i18n="excessive"></option>
      </select></div>
    <div><label for="crop" data-i18n="crop"></label>
      <select id="crop">
        <option value="vegetables" data-i18n="vegetables" selected></option>
        <option value="corn" data-i18n="corn"></option>
        <option value="beans" data-i18n="beans"></option>
        <option value="pasture" data-i18n="pasture"></option>
        <option value="orchard" data-i18n="orchard"></option>
        <option value="cover_crop" data-i18n="cover_crop"></option>
        <option value="generic" data-i18n="generic"></option>
      </select></div>
    <div><label for="organic" data-i18n="organic"></label>
      <input id="organic" type="number" step="0.1" min="0" max="30" value="1.8"></div>
  </div>
  <div class="actions">
    <button type="button" class="primary" id="guideBtn" data-i18n="guide_btn"></button>
    <button type="button" class="ghost" id="demoBtn" data-i18n="demo_btn"></button>
  </div>
  <p class="err" id="err"></p>
</section>

<section class="card">
  <div class="stats">
    <div class="stat"><div class="num" id="readiness">–</div><div class="lbl" data-i18n="readiness"></div></div>
    <div class="stat"><div class="num" id="verdict" style="font-size:22px;padding-top:8px">–</div><div class="lbl" data-i18n="planting"></div></div>
    <div class="stat"><div class="num" id="targetPh">–</div><div class="lbl" data-i18n="target_ph"></div></div>
    <div class="stat"><div class="num" id="lime">–</div><div class="lbl" data-i18n="lime"></div></div>
  </div>
  <h2 style="margin-top:20px" data-i18n="results"></h2>
  <div id="recs"></div>
</section>

<footer>
  <p data-i18n="disclaimer"></p>
  <p data-i18n="footer"></p>
</footer>
</div>
<script>
const I18N = __I18N__;
const DOC_LANG = {en:"en", pt:"pt-BR", es:"es"};
let lang = localStorage.getItem("ara1026-lang") || "en";
if (!I18N[lang]) lang = "en";
let last = null, activeStep = "correction";
const $ = id => document.getElementById(id);
const t = k => I18N[lang][k] || k;

function applyLang() {
  document.documentElement.lang = DOC_LANG[lang];
  document.title = "ARA 1026 — " + t("title");
  document.querySelectorAll("[data-i18n]").forEach(el => { el.textContent = t(el.dataset.i18n); });
  document.querySelectorAll(".langs button").forEach(b =>
    b.classList.toggle("on", b.dataset.lang === lang));
  if (last) render(last);
}
document.querySelectorAll(".langs button").forEach(b => b.addEventListener("click", () => {
  lang = b.dataset.lang;
  localStorage.setItem("ara1026-lang", lang);
  applyLang();
  if (last) guide();
}));

function render(r) {
  last = r;
  $("readiness").textContent = r.readiness + "/100";
  $("verdict").textContent = t(r.verdict);
  $("targetPh").textContent = r.target_ph.toFixed(1);
  $("lime").textContent = r.lime_estimate_t_ha === null
    ? t("no_lime") : r.lime_estimate_t_ha + " " + t("lime_unit");
  $("trail").innerHTML = "";
  r.trail.forEach((rec, i) => {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "step" + (rec.category === activeStep ? " on" : "");
    b.innerHTML = '<span class="dot">' + (i + 1) + '</span>' + t(rec.category) +
      '<span class="prio">' + t(rec.priority) + " · " + rec.score + "</span>";
    b.addEventListener("click", () => { activeStep = rec.category; render(r); });
    $("trail").appendChild(b);
  });
  const cur = r.trail.find(x => x.category === activeStep) || r.trail[0];
  $("detail").innerHTML = "<h3>" + cur.title + "</h3><p>" + cur.reason + "</p>";
  $("recs").innerHTML = "";
  r.recommendations.forEach(rec => {
    const d = document.createElement("div");
    d.className = "rec";
    d.innerHTML = "<b>" + t(rec.category) + " — " + rec.title + '</b>' +
      '<span class="pill ' + rec.priority + '">' + t(rec.priority) + "</span>" +
      "<p>" + rec.reason + "</p>";
    $("recs").appendChild(d);
  });
}

async function guide() {
  $("err").textContent = "";
  const om = $("organic").value === "" ? null : parseFloat($("organic").value);
  const body = {ph: parseFloat($("ph").value), texture: $("texture").value,
    moisture: $("moisture").value, drainage: $("drainage").value,
    crop: $("crop").value, organic_matter_pct: om, lang: lang};
  try {
    const res = await fetch("/api/guide", {method: "POST",
      headers: {"Content-Type": "application/json"}, body: JSON.stringify(body)});
    const data = await res.json();
    if (!res.ok) throw new Error(data.erro || data.error || "error");
    render(data);
  } catch (e) { $("err").textContent = t("error"); }
}
$("guideBtn").addEventListener("click", guide);
$("demoBtn").addEventListener("click", async () => {
  const res = await fetch("/api/demo?lang=" + lang);
  render(await res.json());
});
applyLang();
guide();
</script>
</body>
</html>
"""

PAGINA = _TEMPLATE.replace("__I18N__", json.dumps(I18N, ensure_ascii=False))
