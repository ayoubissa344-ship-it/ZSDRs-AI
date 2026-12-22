# ZSDRs AI

**ZSDRs** significa **Zero-dependency Statistics for Disagreement and Reliability suite**: conjunto estadístico sin dependencias para medir el desacuerdo y la fiabilidad.

**IA fiable: mide la fiabilidad de las respuestas de IA en varios idiomas.**

[English](README.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [Español](README.es.md)

<p><img src="https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white" alt="Python" height="28"> <img src="https://img.shields.io/badge/NumPy-4D77CF?style=flat&logo=numpy&logoColor=white" alt="NumPy" height="28"> <img src="https://img.shields.io/badge/SciPy-0C55A5?style=flat&logo=scipy&logoColor=white" alt="SciPy" height="28"> <img src="https://img.shields.io/badge/scikit--learn-E07B20?style=flat&logo=scikitlearn&logoColor=white" alt="scikit-learn" height="28"> <img src="https://img.shields.io/badge/JavaScript-B39B00?style=flat&logo=javascript&logoColor=white" alt="JavaScript" height="28"> <img src="https://img.shields.io/badge/Node.js-3F873F?style=flat&logo=nodedotjs&logoColor=white" alt="Node.js" height="28"> <img src="https://img.shields.io/badge/HTML5-E34F26?style=flat&logo=html5&logoColor=white" alt="HTML5" height="28"> <img src="https://img.shields.io/badge/CSS-1572B6?style=flat&logo=css&logoColor=white" alt="CSS" height="28"> <img src="https://img.shields.io/badge/JSON-444C56?style=flat&logo=json&logoColor=white" alt="JSON" height="28"> <img src="https://img.shields.io/badge/Docker-1D72D8?style=flat&logo=docker&logoColor=white" alt="Docker" height="28"> <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat&logo=githubactions&logoColor=white" alt="GitHub Actions" height="28"> <img src="https://img.shields.io/badge/Ruff-6B2FA0?style=flat&logo=ruff&logoColor=white" alt="Ruff" height="28"> <img src="https://img.shields.io/badge/Ollama-333333?style=flat&logo=ollama&logoColor=white" alt="Ollama" height="28"> <img src="https://img.shields.io/badge/TOML-9C4121?style=flat&logo=toml&logoColor=white" alt="TOML" height="28"> <img src="https://img.shields.io/badge/YAML-B3141A?style=flat&logo=yaml&logoColor=white" alt="YAML" height="28"> <img src="https://img.shields.io/badge/Markdown-24292F?style=flat&logo=markdown&logoColor=white" alt="Markdown" height="28"> <img src="https://img.shields.io/badge/Mermaid-D93670?style=flat&logo=mermaid&logoColor=white" alt="Mermaid" height="28"></p>

## Qué hace

- 30 modelos pequeños y diversos votan cada señal e informan su desacuerdo.
- Señales: cautela, evidencia citada, negativa, exceso de certeza, contradicción, acuerdo.
- 25 variaciones en inglés, árabe, francés y español.
- Compara varios modelos con intervalos de confianza del 95 %.
- Análisis sin conexión y sin dependencias, con demo en el navegador.

## Inicio rápido

```bash
git clone https://github.com/ayoubissa344-ship-it/ZSDRs-AI && cd ZSDRs-AI
python -m zsdrs check "According to a 2021 study, this probably works."
python -m zsdrs analyze examples/answers.json
```

## Probar modelos locales (Ollama o servidor compatible con OpenAI)

```bash
export ZSDRS_MODELS="qwen2.5:0.5b,llama3.2:1b,gemma3:1b"
python -m zsdrs run --question-file examples/question.json --depth 5
```

`ZSDRS_BASE_URL` · `ZSDRS_API_KEY`

## Arquitectura

```mermaid
flowchart LR
  Q[Question ar/en/fr/es] --> P[Perturbations] --> M[Models under test]
  M --> C[Committee of 30] --> S[Bootstrap CI] --> R[JSON + HTML]
```

## Evaluación

Exactitud con frases no vistas. Datos sintéticos: resultados optimistas frente a texto real.

| Tarea | Frases reservadas | Muestra manual (n) |
|---|---|---|
| hedging | 0.81 (n=240) | 1.00 (4) |
| evidence | 0.73 (n=240) | 1.00 (4) |
| refusal | 0.95 (n=240) | 1.00 (4) |
| overclaim | 0.81 (n=240) | 1.00 (4) |
| contradiction | 1.00 (n=2400) | — |
| agreement | 1.00 (n=2400) | — |

| Benchmark | dev | blind |
|---|---|---|
| hedging | 0.88 (40) | 0.80 (10) |
| evidence | 0.93 (40) | 0.80 (10) |
| refusal | 0.85 (40) | 0.90 (10) |
| overclaim | 0.88 (40) | 0.90 (10) |
| contradiction | 1.00 (22) | 0.58 (12) |
| agreement | 0.95 (22) | 0.58 (12) |

`python -m zsdrs consensus experiments/round1_arithmetic.json`: 3 models, 30 products, 12 questions with an error, all flagged by disagreement (small, arithmetic only). [Both rounds, limits and related work](docs/results.md).

Automated Arabic/English study (not yet run): `experiments/consistency.html`. Large-scale evaluation of large models is deferred because of limited resources.

`python -m zsdrs bench`: resumable Arabic/English benchmark, raw replies kept, self-consistency and cross-model consensus with 95% intervals ([how it is built](docs/architecture.md)).

The small-model committee is **experimental**.

[Committee vs. members / C++](docs/experiment.md) · `make experiment`

`training/benchmark.py` (dev) · `training/blind.py` (blind)

```bash
pip install -e ".[train]" && make train test
```

## Límites

- ZSDRs no verifica hechos.
- Contradicción y acuerdo son débiles ante frases nuevas (ver la prueba ciega).
- Probabilidades sin calibrar con datos reales.

MIT © Ayoub Issa · Badges: shields.io
