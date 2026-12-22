"""Generate the four READMEs from one source so they stay in step."""
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
TECH = [("python", "Python", "3776AB"),
 ("numpy", "NumPy", "4D77CF"),
 ("scipy", "SciPy", "0C55A5"),
 ("scikitlearn", "scikit-learn", "E07B20"),
 ("javascript", "JavaScript", "B39B00"),
 ("nodedotjs", "Node.js", "3F873F"),
 ("html5", "HTML5", "E34F26"),
 ("css", "CSS", "1572B6"),
 ("json", "JSON", "444C56"),
 ("docker", "Docker", "1D72D8"),
 ("githubactions", "GitHub Actions", "2088FF"),
 ("ruff", "Ruff", "6B2FA0"),
 ("ollama", "Ollama", "333333"),
 ("toml", "TOML", "9C4121"),
 ("yaml", "YAML", "B3141A"),
 ("markdown", "Markdown", "24292F"),
 ("mermaid", "Mermaid", "D93670")]
NAV = "[English](README.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [Español](README.es.md)"
TEXT = {
 "": {"tag": "ZSDRs AI: measure how reliable AI answers are, across languages.",
  "what": "What it does", "points": ["30 small, diverse models (logistic regression, naive Bayes, SVM, SGD, MLP, random forests) vote on every signal and report their disagreement.",
  "Signals: hedging, cited evidence, refusal, overclaiming, contradiction, agreement.", "25 prompt perturbations in English, Arabic, French and Spanish.",
  "Tests several models side by side, with bootstrap 95% confidence intervals.", "Offline scoring with no third-party packages, plus a browser demo (web/index.html)."],
  "start": "Quick start", "run": "Test local models (Ollama or any OpenAI-compatible server)", "arch": "Architecture", "ev": "Evaluation",
  "evtext": "Accuracy on phrases never seen in training. The data is synthetic and template-based, so these numbers are optimistic for real text.",
  "head": ("Task", "Held-out phrasing", "Small hand-written set (n)"), "lim": "Limits",
  "limits": ["ZSDRs does not verify facts.", "Contradiction and agreement are weak on unseen paraphrases and antonyms (see the blind test).",
  "Committee probabilities are not calibrated on real data."], "credit": "Badges: shields.io"},
 ".ar": {"tag": "ذكاء اصطناعي موثوق: قياس موثوقية أجوبة نماذج الذكاء الاصطناعي عبر اللغات.",
  "what": "ماذا يقدم", "points": ["30 نموذجا صغيرا متنوعا (انحدار لوجستي، بايز الساذج، SVM، SGD، شبكة عصبية، غابات عشوائية) تصوت على كل إشارة وتبلغ عن مقدار اختلافها.",
  "الإشارات: التحفظ، ذكر الدليل، الامتناع، الجزم المفرط، التناقض، التوافق.", "25 تنويعا للسؤال بالعربية والإنجليزية والفرنسية والإسبانية.",
  "مقارنة عدة نماذج مع فترات ثقة 95%.", "تحليل دون اتصال ودون مكتبات خارجية، مع تجربة في المتصفح (web/index.html)."],
  "start": "البدء السريع", "run": "اختبار نماذج محلية (Ollama أو أي خادم متوافق مع OpenAI)", "arch": "البنية", "ev": "التقييم",
  "evtext": "الدقة على عبارات لم ترها النماذج أثناء التدريب. البيانات اصطناعية مبنية على قوالب، لذا فالأرقام متفائلة مقارنة بالنصوص الحقيقية.",
  "head": ("المهمة", "صياغات محجوبة", "عينة يدوية صغيرة (العدد)"), "lim": "الحدود",
  "limits": ["لا يتحقق ZSDRs من صحة الحقائق.", "كشف التناقض والتوافق ضعيف مع إعادة الصياغة والأضداد غير المألوفة (انظر الاختبار الأعمى).",
  "احتمالات النماذج غير معايرة على بيانات حقيقية."], "credit": "Badges: shields.io"},
 ".fr": {"tag": "IA fiable : mesurer la fiabilité des réponses d'IA dans plusieurs langues.",
  "what": "Fonctions", "points": ["30 petits modèles variés votent sur chaque signal et indiquent leur désaccord.", "Signaux : nuance, preuve citée, refus, certitude excessive, contradiction, accord.",
  "25 perturbations en anglais, arabe, français et espagnol.", "Comparaison de plusieurs modèles avec intervalles de confiance à 95 %.", "Analyse hors ligne sans dépendances, et démo navigateur."],
  "start": "Démarrage rapide", "run": "Tester des modèles locaux (Ollama ou serveur compatible OpenAI)", "arch": "Architecture", "ev": "Évaluation",
  "evtext": "Exactitude sur des formulations jamais vues. Données synthétiques : résultats optimistes par rapport au texte réel.",
  "head": ("Tâche", "Formulations réservées", "Petit jeu manuel (n)"), "lim": "Limites",
  "limits": ["ZSDRs ne vérifie pas les faits.", "Contradiction et accord restent faibles sur des formulations nouvelles (voir le test aveugle).", "Probabilités non calibrées sur des données réelles."], "credit": "Badges: shields.io"},
 ".es": {"tag": "IA fiable: mide la fiabilidad de las respuestas de IA en varios idiomas.",
  "what": "Qué hace", "points": ["30 modelos pequeños y diversos votan cada señal e informan su desacuerdo.", "Señales: cautela, evidencia citada, negativa, exceso de certeza, contradicción, acuerdo.",
  "25 variaciones en inglés, árabe, francés y español.", "Compara varios modelos con intervalos de confianza del 95 %.", "Análisis sin conexión y sin dependencias, con demo en el navegador."],
  "start": "Inicio rápido", "run": "Probar modelos locales (Ollama o servidor compatible con OpenAI)", "arch": "Arquitectura", "ev": "Evaluación",
  "evtext": "Exactitud con frases no vistas. Datos sintéticos: resultados optimistas frente a texto real.",
  "head": ("Tarea", "Frases reservadas", "Muestra manual (n)"), "lim": "Límites",
  "limits": ["ZSDRs no verifica hechos.", "Contradicción y acuerdo son débiles ante frases nuevas (ver la prueba ciega).", "Probabilidades sin calibrar con datos reales."], "credit": "Badges: shields.io"},
}


ABOUT = {
    '': '**ZSDRs** stands for **Z**ero-dependency **S**tatistics for **D**isagreement and **R**eliability **s**uite: the core runs on the Python standard library, measures where answers and models disagree, and reports it with confidence intervals and paired tests.',
    '.ar': '**ZSDRs** اختصار لـ **Zero-dependency Statistics for Disagreement and Reliability suite**، أي منظومة إحصاءات الاختلاف والموثوقية دون تبعيات: نواتها تعمل بمكتبة Python القياسية، وتقيس مواضع اختلاف الأجوبة والنماذج، وتعرضها بفترات ثقة واختبارات مزدوجة.',
    '.fr': '**ZSDRs** signifie **Zero-dependency Statistics for Disagreement and Reliability suite** : suite statistique sans dépendances pour mesurer le désaccord et la fiabilité.',
    '.es': '**ZSDRs** significa **Zero-dependency Statistics for Disagreement and Reliability suite**: conjunto estadístico sin dependencias para medir el desacuerdo y la fiabilidad.',
}


def main():
    ev = json.loads((ROOT / "docs" / "evaluation.json").read_text())
    bench = json.loads((ROOT / "docs" / "benchmark.json").read_text())
    for suffix, t in TEXT.items():
        rows = []
        for task, m in ev["held_out_phrasing"].items():
            c = ev["challenge"].get(task)
            hand = f"{c['accuracy']:.2f} ({c['n']})" if c else "—"
            rows.append(f"| {task} | {m['accuracy']:.2f} (n={m['n']}) | {hand} |")
        badges = " ".join(
            f'<img src="https://img.shields.io/badge/{quote(label.replace("-", "--"))}-{colour}'
            f'?style=flat&logo={logo}&logoColor=white" alt="{label}" height="28">'
            for logo, label, colour in TECH)
        def bullets(items):
            return "\n".join(f"- {i}" for i in items)

        body = f"""# ZSDRs AI

{ABOUT[suffix]}

**{t['tag']}**

{NAV}

<p>{badges}</p>

## {t['what']}

{bullets(t['points'])}

## {t['start']}

```bash
git clone https://github.com/ayoubissa344-ship-it/ZSDRs-AI && cd ZSDRs-AI
python -m zsdrs check "According to a 2021 study, this probably works."
python -m zsdrs analyze examples/answers.json
```

## {t['run']}

```bash
export ZSDRS_MODELS="qwen2.5:0.5b,llama3.2:1b,gemma3:1b"
python -m zsdrs run --question-file examples/question.json --depth 5
```

`ZSDRS_BASE_URL` · `ZSDRS_API_KEY`

## {t['arch']}

```mermaid
flowchart LR
  Q[Question ar/en/fr/es] --> P[Perturbations] --> M[Models under test]
  M --> C[Committee of 30] --> S[Bootstrap CI] --> R[JSON + HTML]
```

## {t['ev']}

{t['evtext']}

| {' | '.join(t['head'])} |
|---|---|---|
{chr(10).join(rows)}

| Benchmark | dev | blind |
|---|---|---|
{chr(10).join(f"| {k} | {v['accuracy']:.2f} ({v['n']}) | {bench['blind'][k]['accuracy']:.2f} ({bench['blind'][k]['n']}) |" for k, v in bench['development'].items())}

`python -m zsdrs consensus experiments/round1_arithmetic.json`: 3 models, 30 products, 12 questions with an error, all flagged by disagreement (small, arithmetic only). [Both rounds, limits and related work](docs/results.md).

Automated Arabic/English study (not yet run): `experiments/consistency.html`. Large-scale evaluation of large models is deferred because of limited resources.

`python -m zsdrs bench`: resumable Arabic/English benchmark, raw replies kept, self-consistency and cross-model consensus with 95% intervals ([how it is built](docs/architecture.md)).

The small-model committee is **experimental**.

[Committee vs. members / C++](docs/experiment.md) · `make experiment`

`training/benchmark.py` (dev) · `training/blind.py` (blind)

```bash
pip install -e ".[train]" && make train test
```

## {t['lim']}

{bullets(t['limits'])}

MIT © Ayoub Issa · {t['credit']}
"""
        if suffix == ".ar":
            body = f'<div dir="rtl">\n\n{body}\n</div>\n'
        (ROOT / f"README{suffix}.md").write_text(body, encoding="utf-8")


if __name__ == "__main__":
    main()
