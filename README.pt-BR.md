# ARA 1026 — Guia de Solo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo do Guia de Solo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo do Guia de Solo">

**Percorra a trilha de decisão antes de percorrer o campo.**

O Guia de Solo é um agente local e privado que transforma cinco fatos de
um campo — pH, textura, umidade, drenagem e objetivo/cultura — em
recomendações de manejo priorizadas e explicadas: correção da acidez (com
estimativa aproximada de calcário e ressalva honesta), cobertura do solo,
janela de plantio e drenagem. Tudo roda na sua máquina; nada é enviado
para lugar nenhum.

> ⚠️ Orientação educacional. **Não** substitui análise de solo em
> laboratório nem agrônomo qualificado. Os números de calcário são
> aproximações grosseiras, não prescrições.

## O que faz

- **Correção** — compara seu pH com a meta da cultura e estima o calcário
  em t/ha pela textura (areia pede bem menos que argila), com faixa
  plausível e lembrete de confirmar por análise.
- **Cobertura** — cobertura viva / palhada ajustada a solo seco-arenoso ou
  úmido-argiloso, reforçada quando a matéria orgânica é baixa.
- **Plantio** — veredito claro: plantar agora, plantar na umidade ou
  esperar (com o teste do punhado apertado).
- **Drenagem** — canteiros elevados e canais superficiais para drenagem
  ruim; matéria orgânica e irrigação leve quando a água escapa rápido.
- **Nota de prontidão** (0–100) e **trilha de decisão clicável** na
  interface web: correção → cobertura → plantio → drenagem, cada etapa
  abrindo sua recomendação detalhada.
- **Trilíngue**: interface completa em inglês (padrão), português e
  espanhol, com seletor visível e preferência salva.

## Demo (saída real)

Determinística, offline, campo fictício fixo (2026-12-17): pH 5,2,
franco-argiloso, úmido, drenagem ruim, hortaliças.

```console
$ ./bin/ara1026 demo --lang pt
{
  "agent": "ara1026",
  "target_ph": 6.5,
  "lime_estimate_t_ha": 2.6,
  "lime_range_t_ha": [1.8, 3.4],
  "readiness": 35,
  "verdict": "wait",
  "recommendations": [
    {"category": "planting",   "score": 95, "title": "Esperar — solo úmido demais para plantar"},
    {"category": "correction", "score": 90, "title": "Corrigir a acidez com calcário"},
    {"category": "drainage",   "score": 88, "title": "Resolver a drenagem antes que ela resolva você"},
    {"category": "cover",      "score": 80, "title": "Cobertura para proteger a estrutura"}
  ]
}
```

(Resumido para leitura; o comando imprime o JSON completo com as
justificativas.)

![Interface do Guia de Solo](assets/print.png)

![Gráfico de prioridades das recomendações](assets/grafico.svg)

## Como rodar

Requer Python 3.10+ (só biblioteca padrão, zero dependências).

```bash
./bin/ara1026 demo                          # demo determinística
./bin/ara1026 guide exemplo/campo.json      # guiar seu próprio campo
./bin/ara1026 guide exemplo/campo.json --lang pt
./bin/ara1026 grafico assets/grafico.svg    # regenerar o gráfico
./bin/ara1026 serve                         # interface web
./bin/ara1026 --version
```

Depois abra <http://127.0.0.1:10260>. O servidor escuta **só** em
127.0.0.1:10260.

Formato do JSON de campo:

```json
{"ph": 5.2, "texture": "clay_loam", "moisture": "wet",
 "drainage": "poor", "crop": "vegetables", "organic_matter_pct": 1.8}
```

Texturas: `sand`, `sandy_loam`, `loam`, `clay_loam`, `clay` ·
Umidade: `dry`, `moderate`, `wet`, `saturated` ·
Drenagem: `poor`, `moderate`, `good`, `excessive` ·
Culturas: `vegetables`, `corn`, `beans`, `pasture`, `orchard`,
`cover_crop`, `generic`. Apelidos em português/espanhol também são aceitos.

## API

| Rota | Descrição |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1026", "porta": 10260}` |
| `GET /api/demo?lang=en\|pt\|es` | resultado da demo determinística |
| `POST /api/guide` | JSON do campo (+ `"lang"` opcional) → recomendações |

## Testes

```bash
make test    # testes unitários + API + trilíngue (offline)
make check   # testes + demo + exemplo + gráfico byte a byte
```

## Privacidade

Local e privado por desenho: só biblioteca padrão, sem conta, sem nuvem,
sem CDN, sem telemetria. Os dados do seu campo nunca saem da sua máquina.

## Limites honestos

- A estimativa de calcário usa um fator simples por textura; a dose real
  exige saturação por bases / método tampão, qualidade do calcário (PRNT)
  e profundidade.
- Os pH-meta são faixas agronômicas comuns, não específicas de variedade.
- Ele não lê clima, mapas nem laudos, e não enxerga seu campo. Na dúvida,
  procure um agrônomo ou assistência técnica local.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
