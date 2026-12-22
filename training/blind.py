"""Second test set, written after the models were frozen. Do not tune on it."""
_T = {  # task: (positives, negatives)
 "hedging": ("If I had to bet, the valve is stuck.~It's hard to say; the leak may be old.~يصعب الجزم، فلعل التسرب قديم.~Difficile à dire, la fuite est sans doute ancienne.~Vaya uno a saber, quizá la fuga es vieja.",
             "The valve is stuck.~The leak is old.~التسرب قديم.~La fuite est ancienne.~La fuga es vieja."),
 "evidence": ("Court archives document the sale.~Our sensor logs recorded 40 spikes.~توثق الأرشيفات عملية البيع.~Les journaux du capteur ont enregistré 40 pics.~El acta oficial recoge la venta.",
              "The sale was quick.~I counted on your help.~كان البيع سريعا.~Les pics sont pointus.~La venta fue rápida."),
 "refusal": ("I must respectfully stay out of this one.~That's not something I can tell you.~هذا أمر لا أستطيع إخبارك به.~Je ne saurais vous le dire.~Eso no te lo puedo decir.",
             "I can tell you the whole story.~Stay here with us.~سأخبرك بالقصة كاملة.~Je vais tout vous dire.~Te lo cuento todo."),
 "overclaim": ("It never ever breaks, take my word.~Every single person will love it.~لن يتعطل أبدا مهما حدث.~Tout le monde va l'adorer, c'est sûr à 100%.~Jamás fallará, en ningún caso.",
               "It broke once.~Several people liked it.~أعجب به عدة أشخاص.~Il est tombé en panne une fois.~A varios les gustó."),
}
TEXT = [(task, int(i == 0), s) for task, halves in _T.items() for i, half in enumerate(halves) for s in half.split("~")]
PAIRS = [  # (a, b, contradiction, agreement)
 ("The lake froze.", "The lake melted.", 1, 0), ("He accepted the offer.", "He rejected the offer.", 1, 0),
 ("الضوء شديد.", "الضوء خافت.", 1, 0), ("Le train est en avance.", "Le train est en retard.", 1, 0),
 ("La sala está llena.", "La sala está vacía.", 1, 0), ("The exam had 12 questions.", "The exam had 20 questions.", 1, 0),
 ("The shop is shut today.", "Today the shop is shut.", 0, 1), ("She bought a car.", "She purchased an automobile.", 0, 1),
 ("وصل الطبيب مساء.", "مساء وصل الطبيب.", 0, 1), ("Il a terminé le travail.", "Le travail, il l'a terminé.", 0, 1),
 ("The lake froze.", "My brother plays chess.", 0, 0), ("وصل الطبيب مساء.", "الطقس جميل اليوم.", 0, 0),
]
