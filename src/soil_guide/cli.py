import json
import sys
from pathlib import Path

from . import core
from .server import servir

AJUDA = """ARA 1026 Soil Guide — practical soil-management decisions.

Usage: ara1026 <command> [options] [--lang en|pt|es]

Commands:
  demo                          deterministic offline demo (fixed field, 2026-12-17)
  guide exemplo/campo.json      guide one field from a JSON file
  grafico [FILE]                write the deterministic priority chart (SVG)
  serve [--porta N]             web UI on 127.0.0.1:10260
  --version / --help

Field JSON: {"ph": 5.2, "texture": "clay_loam", "moisture": "wet",
             "drainage": "poor", "crop": "vegetables", "organic_matter_pct": 1.8}
Educational guidance only — not a substitute for soil analysis or an agronomist.
Nothing leaves this machine.
"""


def _extract_lang(argv):
    lang, rest = "en", []
    i = 0
    while i < len(argv):
        if argv[i] == "--lang" and i + 1 < len(argv):
            lang = argv[i + 1]
            i += 2
        elif argv[i].startswith("--lang="):
            lang = argv[i].split("=", 1)[1]
            i += 1
        else:
            rest.append(argv[i])
            i += 1
    if lang not in core.LANGS:
        raise core.ErroSolo(f"invalid --lang: {lang!r} (one of: en, pt, es)")
    return lang, rest


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    try:
        lang, argv = _extract_lang(argv)
    except core.ErroSolo as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    if not argv or argv[0] in ("help", "-h", "--help"):
        print(AJUDA)
        return 0
    if argv[0] in ("--version", "version"):
        print(f"ara1026 {core.VERSAO}")
        return 0
    comando, resto = argv[0], argv[1:]
    try:
        if comando == "demo":
            print(json.dumps(core.demo(lang), ensure_ascii=False, indent=2))
        elif comando == "guide":
            if not resto:
                print("erro: guide precisa de um arquivo JSON", file=sys.stderr)
                return 2
            data = json.loads(Path(resto[0]).read_text(encoding="utf-8"))
            print(json.dumps(core.guide(data, lang=lang),
                             ensure_ascii=False, indent=2))
        elif comando == "grafico":
            destino = Path(resto[0]) if resto else Path("assets/grafico.svg")
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(core.grafico_svg(lang), encoding="utf-8", newline="")
            print(f"grafico em {destino}")
        elif comando == "serve":
            porta = core.PORTA
            if "--porta" in resto:
                porta = int(resto[resto.index("--porta") + 1])
            elif "--port" in resto:
                porta = int(resto[resto.index("--port") + 1])
            servir(porta)
        else:
            print(f"erro: comando desconhecido: {comando}\n\n{AJUDA}", file=sys.stderr)
            return 2
    except (OSError, ValueError, core.ErroSolo) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    return 0
