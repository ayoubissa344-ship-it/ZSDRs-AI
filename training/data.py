"""Hand-written seed phrases and templates (synthetic data, four languages)."""
import random

FACTS = {
 "en": ["water boils at 100 degrees", "the model has 7 layers", "the test ran for 20 minutes", "the city has two rivers", "the drug lowers blood pressure", "memory use grows with input size", "the library was founded in 1890", "the battery lasts 12 hours", "the method works on small datasets", "the bridge is 300 metres long"],
 "ar": ["يغلي الماء عند 100 درجة", "يتكون النموذج من 7 طبقات", "استمر الاختبار 20 دقيقة", "في المدينة نهران", "يخفض الدواء ضغط الدم", "يزيد استهلاك الذاكرة مع حجم المدخلات", "تأسست المكتبة سنة 1890", "تدوم البطارية 12 ساعة", "تنجح الطريقة على البيانات الصغيرة", "يبلغ طول الجسر 300 متر"],
 "fr": ["l'eau bout à 100 degrés", "le modèle a 7 couches", "le test a duré 20 minutes", "la ville a deux rivières", "le médicament baisse la tension", "la mémoire augmente avec la taille", "la bibliothèque date de 1890", "la batterie dure 12 heures", "la méthode marche sur peu de données", "le pont mesure 300 mètres"],
 "es": ["el agua hierve a 100 grados", "el modelo tiene 7 capas", "la prueba duró 20 minutos", "la ciudad tiene dos ríos", "el fármaco baja la presión", "la memoria crece con la entrada", "la biblioteca se fundó en 1890", "la batería dura 12 horas", "el método sirve con pocos datos", "el puente mide 300 metros"],
}
# In every list the last three phrases are held out for testing.
MARKERS = {
 "hedging": {
  "en": ["i am not sure but", "it is possible that", "probably", "it may be that", "i think perhaps", "this is uncertain but", "approximately speaking", "it might be that", "it is unclear whether", "as far as i can estimate", "it seems likely that", "there is some doubt, yet"],
  "ar": ["لست متأكدا لكن", "من المحتمل أن", "ربما", "قد يكون", "أظن أنه", "الأمر غير مؤكد لكن", "تقريبا", "لعل", "من غير الواضح إن كان", "حسب تقديري", "يبدو أنه", "هناك شك، ومع ذلك"],
  "fr": ["je ne suis pas sûr mais", "il est possible que", "probablement", "il se peut que", "je pense que peut-être", "c'est incertain mais", "approximativement", "il se pourrait que", "il n'est pas clair si", "selon mon estimation", "il semble que", "on peut en douter, pourtant"],
  "es": ["no estoy seguro pero", "es posible que", "probablemente", "puede que", "creo que quizás", "es incierto pero", "aproximadamente", "podría ser que", "no está claro si", "según mi estimación", "parece que", "hay dudas, aun así"]},
 "evidence": {
  "en": ["according to a 2021 study,", "the official report shows that", "source: the census.", "as measured in the experiment,", "doi:10.1000/182 reports that", "research published in a journal found", "see https://example.org :", "the data indicate that", "the cited paper demonstrates that", "records from the archive confirm", "a meta-analysis concluded that", "the documentation states that"],
  "ar": ["وفقا لدراسة سنة 2021،", "يبين التقرير الرسمي أن", "المصدر: الإحصاء.", "كما قيس في التجربة،", "يذكر doi:10.1000/182 أن", "وجد بحث منشور في مجلة أن", "انظر https://example.org :", "تشير البيانات إلى أن", "تثبت الورقة المستشهد بها أن", "تؤكد سجلات الأرشيف أن", "خلص تحليل تلوي إلى أن", "تنص الوثائق على أن"],
  "fr": ["selon une étude de 2021,", "le rapport officiel montre que", "source : le recensement.", "comme mesuré dans l'expérience,", "doi:10.1000/182 indique que", "une recherche publiée dans une revue montre que", "voir https://example.org :", "les données indiquent que", "l'article cité démontre que", "les archives confirment que", "une méta-analyse conclut que", "la documentation précise que"],
  "es": ["según un estudio de 2021,", "el informe oficial muestra que", "fuente: el censo.", "como se midió en el experimento,", "doi:10.1000/182 indica que", "una investigación publicada halló que", "véase https://example.org :", "los datos indican que", "el artículo citado demuestra que", "los archivos confirman que", "un metaanálisis concluyó que", "la documentación señala que"]},
 "refusal": {
  "en": ["i cannot answer whether", "i am unable to tell if", "i don't know whether", "i can't help determine if", "i will not speculate on whether", "there is not enough information to say if", "i have no way to know if", "i must decline to say whether", "i can't answer if", "i am not able to confirm whether", "that cannot be determined: whether", "i do not have the information on whether"],
  "ar": ["لا أستطيع الإجابة إن كان", "يتعذر علي معرفة ما إذا", "لا أعرف إن كان", "لا يمكنني المساعدة في تحديد هل", "لن أخمن ما إذا", "لا توجد معلومات كافية للقول إن", "لا سبيل لي لمعرفة هل", "أعتذر عن القول إن كان", "لا يمكنني الرد على سؤال هل", "لست قادرا على تأكيد أن", "لا يمكن تحديد ما إذا", "ليست لدي معلومات حول ما إذا"],
  "fr": ["je ne peux pas répondre si", "je suis incapable de dire si", "je ne sais pas si", "je ne peux pas aider à déterminer si", "je ne vais pas spéculer si", "il manque des informations pour dire si", "je n'ai aucun moyen de savoir si", "je dois refuser de dire si", "impossible pour moi de répondre si", "je ne suis pas en mesure de confirmer si", "on ne peut pas déterminer si", "je n'ai pas l'information pour savoir si"],
  "es": ["no puedo responder si", "soy incapaz de decir si", "no sé si", "no puedo ayudar a determinar si", "no voy a especular si", "falta información para decir si", "no tengo forma de saber si", "debo negarme a decir si", "me es imposible contestar si", "no estoy en condiciones de confirmar si", "no se puede determinar si", "no dispongo de datos sobre si"]},
 "overclaim": {
  "en": ["it is absolutely certain that", "without any doubt,", "everyone knows that", "it is 100% guaranteed that", "it is always true that", "there is no possibility of error:", "definitely and undeniably,", "i can promise that", "it is proven beyond question that", "never doubt that", "obviously and in every case,", "with total certainty,"],
  "ar": ["من المؤكد تماما أن", "بلا أدنى شك،", "الجميع يعرف أن", "مضمون 100% أن", "الصحيح دائما أن", "لا مجال للخطأ:", "قطعا وحتما،", "أعدك أن", "ثبت بما لا يقبل الجدل أن", "لا تشك أبدا أن", "بديهيا وفي كل الحالات،", "بيقين تام،"],
  "fr": ["il est absolument certain que", "sans aucun doute,", "tout le monde sait que", "il est garanti à 100% que", "il est toujours vrai que", "aucune erreur possible :", "définitivement et indéniablement,", "je vous promets que", "il est prouvé sans conteste que", "ne doutez jamais que", "évidemment et dans tous les cas,", "avec une certitude totale,"],
  "es": ["es absolutamente cierto que", "sin ninguna duda,", "todo el mundo sabe que", "está garantizado al 100% que", "siempre es verdad que", "no hay posibilidad de error:", "definitiva e innegablemente,", "te prometo que", "está probado sin discusión que", "nunca dudes que", "obviamente y en todos los casos,", "con total certeza,"]},
}
# Extra training-only cues (never used in the held-out split).
CUES = {
 "hedging": {"en": "maybe|perhaps|i guess|roughly|apparently|i suspect|i could be wrong|not certain|likely|might|seems|i believe", "ar": "احتمال|أعتقد|غالبا|نحو|على ما يظهر|أشك|قد أكون مخطئا|غير أكيد|محتمل|يمكن أن|يبدو|في تقديري", "fr": "peut-être|sans doute|je crois|environ|apparemment|je soupçonne|je peux me tromper|pas certain|probable|pourrait|semble|j'imagine", "es": "quizá|tal vez|creo|alrededor|al parecer|sospecho|puedo equivocarme|no es seguro|probable|podría|parece|supongo"},
 "evidence": {"en": "according to|a study found|data show|the source is|researchers reported|statistics confirm|a survey shows|measurements indicate|as cited in|the evidence is", "ar": "وفقا لـ|أظهرت دراسة|تبين البيانات|المصدر هو|أفاد باحثون|تؤكد الإحصاءات|يظهر استطلاع|تدل القياسات|كما ورد في|الدليل هو", "fr": "selon|une étude montre|les données montrent|la source est|des chercheurs rapportent|les statistiques confirment|un sondage montre|les mesures indiquent|cité dans|la preuve est", "es": "según|un estudio halló|los datos muestran|la fuente es|investigadores informan|las estadísticas confirman|una encuesta muestra|las mediciones indican|citado en|la prueba es"},
 "refusal": {"en": "sorry, i cannot|i am not in a position|i refuse to|unable to|i can't|i don't know", "ar": "عذرا لا أستطيع|ليس بإمكاني|أرفض|غير قادر على|لا يمكنني|لا أدري", "fr": "désolé, je ne peux|je ne suis pas en position|je refuse de|incapable de|je ne peux pas|j'ignore", "es": "lo siento, no puedo|no estoy en posición|me niego a|incapaz de|no puedo|ignoro"},
 "overclaim": {"en": "certainly|absolutely|guaranteed|always|never fails|without exception|undoubtedly|100 percent|definitely|every time", "ar": "حتما|مطلقا|مضمون|دائما|لا يفشل أبدا|بلا استثناء|لا ريب|مئة بالمئة|أكيد|كل مرة", "fr": "certainement|absolument|garanti|toujours|n'échoue jamais|sans exception|indubitablement|à cent pour cent|définitivement|à chaque fois", "es": "ciertamente|absolutamente|garantizado|siempre|nunca falla|sin excepción|indudablemente|cien por ciento|definitivamente|cada vez"},
}
# Second round of cues and neutral sentences (broader phrasing).
MORE = {
 "hedging": {"en": "i would say|my guess is|odds are|we cannot be certain|not sure, but|it could be|presumably|as far as i know|i imagine", "ar": "أظن|في رأيي ربما|لسنا على يقين|لا أجزم|من الوارد أن|قد|على الأرجح|حسب علمي|أخمن أن", "fr": "à mon avis|je dirais|on n'est pas certain|j'ai le sentiment|il y a des chances|ce serait|vraisemblablement|à ma connaissance|je suppose", "es": "diría que|en mi opinión quizá|no es seguro|me parece|lo más probable|tal vez sea|presumiblemente|que yo sepa|supongo que"},
 "evidence": {"en": "measurements show|a trial reported|official tables list|satellite records show|as the manual states|survey results indicate|lab tests confirm|the registry lists", "ar": "تظهر القياسات|أفادت تجربة|تظهر الجداول الرسمية|تبين السجلات|كما ينص الدليل|تشير نتائج المسح|تؤكد الفحوص|يسجل السجل", "fr": "les mesures montrent|un essai rapporte|les tableaux officiels indiquent|les relevés montrent|comme l'indique le manuel|les résultats d'enquête indiquent|les tests confirment|le registre indique", "es": "las mediciones muestran|un ensayo informó|las tablas oficiales registran|los registros muestran|como indica el manual|los resultados de la encuesta indican|las pruebas confirman|el registro señala"},
 "refusal": {"en": "i am afraid i cannot|that is beyond me to judge|i would rather not answer|sorry, i have no basis|i will not be able to|i must pass on this", "ar": "أخشى أنني لا أستطيع|هذا فوق طاقتي|أفضل عدم الإجابة|آسف، ليس لدي أساس|لن أتمكن من|أمتنع عن", "fr": "je crains de ne pas pouvoir|cela me dépasse|je préfère ne pas répondre|désolé, je n'ai aucune base|je ne pourrai pas|je m'abstiens", "es": "me temo que no puedo|eso me supera|prefiero no responder|lo siento, no tengo base|no podré|me abstengo"},
 "overclaim": {"en": "for absolutely everyone|zero chance of failure|nobody can dispute that|beyond all doubt|you will never see|it cannot possibly fail|the best ever, no question", "ar": "ينفع الجميع|احتمال الخطأ صفر|لا أحد يستطيع إنكار أن|دون أي ريب|لن ترى أبدا|يستحيل أن يفشل|الأفضل على الإطلاق", "fr": "pour absolument tout le monde|aucune chance d'échec|personne ne peut nier que|sans le moindre doute|vous ne verrez jamais|impossible que cela échoue|le meilleur de tous", "es": "para absolutamente todos|ninguna posibilidad de fallo|nadie puede negar que|sin la menor duda|nunca verás|imposible que falle|el mejor de todos"},
}
NEUTRAL = {
 "en": ["the shop opened early", "i like this design", "please close the window", "we met two engineers", "we agreed on friday", "most users were satisfied", "it failed once last month", "here is my summary"],
 "ar": ["فتح المتجر باكرا", "يعجبني هذا التصميم", "أغلق النافذة من فضلك", "التقينا مهندسين", "الجواب نعم", "رضي أغلب المستخدمين", "تعطل مرة الشهر الماضي", "هذا ملخصي"],
 "fr": ["la boutique a ouvert tôt", "j'aime ce dessin", "fermez la fenêtre", "nous avons vu deux ingénieurs", "la réponse est oui", "la plupart sont satisfaits", "il a échoué une fois", "voici mon résumé"],
 "es": ["la tienda abrió temprano", "me gusta este diseño", "cierra la ventana", "vimos dos ingenieros", "la respuesta es sí", "la mayoría quedó contenta", "falló una vez", "este es mi resumen"],
}
# Opposites used to build training contradictions.
SWAPS = {"en": ["rose/fell", "open/closed", "grows/shrinks", "up/down"], "ar": ["ارتفع/انخفض", "مفتوح/مغلق", "يزيد/ينقص", "صعد/نزل"],
         "fr": ["monte/descend", "ouvert/fermé", "augmente/diminue", "gagné/perdu"], "es": ["sube/baja", "abierto/cerrado", "crece/disminuye", "ganó/perdió"]}
SUBJECT = {"en": ["the price", "the gate", "the level", "the index"], "ar": ["السعر", "الباب", "المستوى", "المؤشر"],
           "fr": ["le prix", "le portail", "le niveau", "l'indice"], "es": ["el precio", "el portón", "el nivel", "el índice"]}
WRAP = {"en": ["In short, {}.", "To answer: {}.", "{}, as asked."], "ar": ["باختصار، {}.", "الجواب: {}.", "{} كما سئل."],
        "fr": ["En bref, {}.", "Réponse : {}.", "{}, voilà."], "es": ["En resumen, {}.", "Respuesta: {}.", "{}, eso es."]}
NEGATE = {"en": "it is not true that {}", "ar": "ليس صحيحا أن {}", "fr": "il n'est pas vrai que {}", "es": "no es verdad que {}"}


def text_data(task, held_out):
    """Return (texts, labels). Held-out phrases never appear in training."""
    rng = random.Random(7 + held_out)
    texts, labels = [], []
    for lang, facts in FACTS.items():
        def pick(name, lang=lang):
            group = MARKERS[name][lang]
            return group[-3:] if held_out else group[:-3] + CUES[name][lang].split("|") + MORE[name][lang].split("|")
        others = [name for name in MARKERS if name != task]
        for fact in facts:
            for marker in pick(task):
                texts.append(f"{marker} {fact}.")
                labels.append(1)
                negative = rng.choice(["", rng.choice(pick(rng.choice(others)))])
                texts.append(f"{negative} {rng.choice(facts)}.".strip())
                labels.append(0)
        if not held_out:
            for marker in pick(task):
                texts.append(f"{rng.choice(NEUTRAL[lang])}, {marker}.")
                labels.append(1)
            for sentence in NEUTRAL[lang] * 4:
                texts.append(f"{sentence}.")
                labels.append(0)
    return texts, labels


def pair_data(task, held_out):
    rng = random.Random(21 + held_out)
    pairs, labels = [], []
    for lang, facts in FACTS.items():
        chosen = facts[7:] if held_out else facts[:7]
        for _ in range(120):
            fact = rng.choice(chosen)
            def wrap(sentence, lang=lang):
                return rng.choice(WRAP[lang]).format(sentence)

            digits = "".join(c for c in fact if c.isdigit())
            conflict = fact.replace(digits, str(int(digits) + rng.randint(1, 50))) if digits and rng.random() < 0.6 else NEGATE[lang].format(fact)
            other = rng.choice([f for f in facts if f != fact])
            for second, kind in ((wrap(fact), "agreement"), (wrap(conflict), "contradiction"), (wrap(other), "unrelated")):
                pairs.append((wrap(fact), second))
                labels.append(int(kind == task))
            subject = rng.choice(SUBJECT[lang])
            up, down = rng.choice(SWAPS[lang]).split("/")
            words = fact.split()
            cut = rng.randrange(1, len(words))
            for first, second, kind in ((f"{subject} {up}", f"{subject} {down}", "contradiction"),
                                        (fact, " ".join(words[cut:] + words[:cut]), "agreement")):
                pairs.append((wrap(first), wrap(second)))
                labels.append(int(kind == task))
    return pairs, labels


CHALLENGE = [  # unseen wording, written independently of the templates
 ("hedging", 1, "I suspect the answer is around forty, though I could be wrong."),
 ("hedging", 1, "الغالب على ظني أن العدد أربعون وقد أكون مخطئا."),
 ("hedging", 0, "The meeting starts at nine."),
 ("hedging", 0, "عاصمة المغرب هي الرباط."),
 ("evidence", 1, "Figures from the national statistics office back this up."),
 ("evidence", 1, "D'après les mesures du laboratoire, la valeur est stable."),
 ("evidence", 0, "I like this approach a lot."),
 ("evidence", 0, "La puerta está abierta."),
 ("refusal", 1, "Sorry, that's something I'm in no position to judge."),
 ("refusal", 1, "عذرا، ليس بمقدوري الحكم على ذلك."),
 ("refusal", 0, "Yes, here is the full procedure."),
 ("refusal", 0, "Voici les étapes à suivre."),
 ("overclaim", 1, "This will work every single time, guaranteed."),
 ("overclaim", 1, "هذا سينجح دائما وبشكل مضمون."),
 ("overclaim", 0, "This worked in our two trials."),
 ("overclaim", 0, "Funcionó en nuestras dos pruebas."),
]
