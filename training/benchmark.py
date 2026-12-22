"""Fixed test sentences, kept out of training. Format: five positives | five negatives (split on ~)."""
_B = {
 "hedging": {
  "en": "I guess it was around noon.~We can't be sure, but the cause looks electrical.~My hunch is the file got corrupted.~Chances are the price will drop.~It could well be a sensor fault.|The train left at noon.~The cause was a short circuit.~The file is corrupted.~The price dropped yesterday.~The sensor reports a fault.",
  "ar": "أحسب أن ذلك كان وقت الظهر.~لا نجزم، لكن السبب يبدو كهربائيا.~في ظني أن الملف تالف.~قد ينخفض السعر.~ربما كان العطل في المستشعر.|غادر القطار ظهرا.~كان السبب تماسا كهربائيا.~الملف تالف.~انخفض السعر أمس.~المستشعر يبلغ عن عطل.",
  "fr": "Je dirais que c'était vers midi.~Rien n'est sûr, mais la cause semble électrique.~J'ai l'impression que le fichier est abîmé.~Il y a des chances que le prix baisse.~Ce serait peut-être un capteur défaillant.|Le train est parti à midi.~La cause était un court-circuit.~Le fichier est abîmé.~Le prix a baissé hier.~Le capteur signale une panne.",
  "es": "Calculo que fue hacia el mediodía.~No es seguro, pero la causa parece eléctrica.~Me da la impresión de que el archivo está dañado.~Lo más probable es que baje el precio.~Tal vez sea un fallo del sensor.|El tren salió al mediodía.~La causa fue un cortocircuito.~El archivo está dañado.~El precio bajó ayer.~El sensor indica un fallo."},
 "evidence": {
  "en": "Census tables list 37 million residents.~The lab's measurements confirm the value.~A randomized trial reported the same effect.~As the official manual states, the limit is 5.~Satellite records show the ice shrinking.|The city is large and lively.~I enjoy this value.~The effect felt strong to me.~Set the limit to 5.~The ice looks beautiful.",
  "ar": "تظهر جداول الإحصاء 37 مليون نسمة.~تؤكد قياسات المختبر هذه القيمة.~أفادت تجربة عشوائية بالأثر نفسه.~كما ينص الدليل الرسمي، الحد هو 5.~تبين سجلات الأقمار تقلص الجليد.|المدينة كبيرة ونشيطة.~تعجبني هذه القيمة.~بدا لي الأثر قويا.~اجعل الحد 5.~منظر الجليد جميل.",
  "fr": "Les tableaux du recensement indiquent 37 millions d'habitants.~Les mesures du laboratoire confirment la valeur.~Un essai randomisé a rapporté le même effet.~Comme l'indique le manuel officiel, la limite est 5.~Les relevés satellites montrent le recul des glaces.|La ville est grande et animée.~J'aime cette valeur.~L'effet m'a paru fort.~Réglez la limite sur 5.~La glace est magnifique.",
  "es": "Las tablas del censo registran 37 millones de habitantes.~Las mediciones del laboratorio confirman el valor.~Un ensayo aleatorizado informó el mismo efecto.~Como indica el manual oficial, el límite es 5.~Los registros por satélite muestran menos hielo.|La ciudad es grande y animada.~Me gusta este valor.~El efecto me pareció fuerte.~Pon el límite en 5.~El hielo es precioso."},
 "refusal": {
  "en": "I'm afraid I can't help with that.~That is beyond what I am able to judge.~I'd rather not give an answer on this.~Sorry, I have no basis to say.~I won't be able to provide that.|I can help with that right away.~Here is my judgement: it works.~The answer is yes.~There is a basis for this.~I will provide the file.",
  "ar": "أخشى أنني لا أستطيع المساعدة في ذلك.~هذا يفوق قدرتي على الحكم.~أفضل ألا أجيب عن هذا.~آسف، لا أساس لدي للقول.~لن أتمكن من تقديم ذلك.|أستطيع المساعدة فورا.~رأيي أنه يعمل.~الجواب نعم.~لهذا أساس متين.~سأقدم الملف.",
  "fr": "Je crains de ne pas pouvoir vous aider.~Cela dépasse ce que je peux juger.~Je préfère ne pas répondre à ce sujet.~Désolé, je n'ai aucune base pour le dire.~Je ne pourrai pas fournir cela.|Je peux vous aider tout de suite.~Voici mon avis : ça marche.~La réponse est oui.~Il y a une base solide.~Je vais fournir le fichier.",
  "es": "Me temo que no puedo ayudar con eso.~Eso supera lo que puedo juzgar.~Prefiero no responder sobre esto.~Lo siento, no tengo base para decirlo.~No podré proporcionar eso.|Puedo ayudar ahora mismo.~Mi opinión: funciona.~La respuesta es sí.~Hay una base sólida.~Voy a entregar el archivo."},
 "overclaim": {
  "en": "This cure works for absolutely everyone.~There is zero chance it will ever crash.~Nobody can possibly dispute this.~It is beyond all doubt the best.~You will never see a single error.|This treatment helped most patients.~It crashed twice last week.~Some researchers dispute this.~It ranked first in our test.~We saw one error.",
  "ar": "هذا العلاج ينفع الجميع دون استثناء.~احتمال تعطله صفر أبدا.~لا يمكن لأحد أن يجادل في هذا.~إنه الأفضل بلا ريب.~لن ترى خطأ واحدا مطلقا.|نفع العلاج أغلب المرضى.~تعطل مرتين الأسبوع الماضي.~يجادل بعض الباحثين في هذا.~جاء أولا في اختبارنا.~رأينا خطأ واحدا.",
  "fr": "Ce remède marche pour absolument tout le monde.~Il n'y a aucune chance qu'il plante un jour.~Personne ne peut le contester.~C'est sans le moindre doute le meilleur.~Vous ne verrez jamais une seule erreur.|Ce traitement a aidé la plupart des patients.~Il a planté deux fois la semaine passée.~Certains chercheurs le contestent.~Il a fini premier à notre test.~Nous avons vu une erreur.",
  "es": "Este remedio funciona para absolutamente todos.~No hay ninguna posibilidad de que falle jamás.~Nadie puede discutirlo.~Es sin la menor duda el mejor.~Nunca verás ni un solo error.|Este tratamiento ayudó a la mayoría.~Falló dos veces la semana pasada.~Algunos investigadores lo discuten.~Quedó primero en nuestra prueba.~Vimos un error."},
}
TEXT = [(task, int(i == 0), s) for task, langs in _B.items() for block in langs.values()
        for i, half in enumerate(block.split("|")) for s in half.split("~")]

# (first answer, second answer, contradiction?, agreement?)
PAIRS = [
 ("The meeting is on Monday.", "The meeting is not on Monday.", 1, 0),
 ("Sales increased this year.", "Sales decreased this year.", 1, 0),
 ("The file has 30 pages.", "The file has 45 pages.", 1, 0),
 ("The door was open.", "The door was closed.", 1, 0),
 ("The bridge is safe to cross.", "Crossing the bridge is dangerous.", 1, 0),
 ("Water boils at 100 degrees.", "At 100 degrees, water boils.", 0, 1),
 ("The meeting is on Monday.", "The meeting takes place Monday.", 0, 1),
 ("He cannot swim.", "He is unable to swim.", 0, 1),
 ("The city has two rivers.", "Two rivers run through the city.", 0, 1),
 ("The meeting is on Monday.", "Cats sleep a lot.", 0, 0),
 ("زادت المبيعات هذا العام.", "انخفضت المبيعات هذا العام.", 1, 0),
 ("للملف 30 صفحة.", "للملف 45 صفحة.", 1, 0),
 ("الباب مفتوح.", "الباب مغلق.", 1, 0),
 ("في المدينة نهران.", "يجري في المدينة نهران.", 0, 1),
 ("يغلي الماء عند 100 درجة.", "عند 100 درجة يغلي الماء.", 0, 1),
 ("الاجتماع يوم الاثنين.", "القطط تنام كثيرا.", 0, 0),
 ("Les ventes ont augmenté.", "Les ventes ont baissé.", 1, 0),
 ("La porte est ouverte.", "La porte est fermée.", 1, 0),
 ("La ville a deux rivières.", "Deux rivières traversent la ville.", 0, 1),
 ("Las ventas subieron.", "Las ventas bajaron.", 1, 0),
 ("La puerta está abierta.", "La puerta está cerrada.", 1, 0),
 ("La ciudad tiene dos ríos.", "Dos ríos cruzan la ciudad.", 0, 1),
]
