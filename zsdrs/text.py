"""Language-aware normalisation and features. Mirrored exactly in web/zsdrs.js."""
import itertools
import re
import unicodedata

DIM = 2048
_MARKS = re.compile(r"[\u0300-\u036f\u064b-\u065f\u0670\u0640]")
_TOKEN = re.compile(r"[^\W_]+")
_NUMBER = re.compile(r"\d+(?:[.,]\d+)?")
_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹٫", "01234567890123456789.")


def normalize(text):
    text = unicodedata.normalize("NFD", text.lower().translate(_DIGITS))
    text = _MARKS.sub("", text)  # Latin accents, Arabic diacritics, hamza marks, tatweel
    return text.replace("ى", "ي").replace("ة", "ه")


def tokens(text):
    return _TOKEN.findall(normalize(text))


def numbers(text):
    return {n.replace(",", ".") for n in _NUMBER.findall(normalize(text))}


def fnv1a(value):
    h = 2166136261
    for byte in value.encode("utf-8"):
        h = ((h ^ byte) * 16777619) & 0xFFFFFFFF
    return h


def char_grams(word):
    padded = f" {word} "
    return [padded[i:i + 3] for i in range(len(padded) - 2)]


def features(text):
    """Set of hashed indices: words, word bigrams and character trigrams."""
    words = tokens(text)
    names = ["w:" + w for w in words]
    names += [f"b:{a} {b}" for a, b in itertools.pairwise(words)]
    names += ["c:" + g for w in words for g in char_grams(w)]
    return sorted({fnv1a(n) % DIM for n in names})


NEGATIONS = {"not", "no", "never", "cannot", "without", "ne", "pas", "jamais", "aucun", "sans", "nunca", "sin", "ni", "لا", "لم", "لن", "ليس", "ليست", "غير", "بدون", "unable", "impossible", "incapable", "incapaz"}
ANTONYMS = [tuple(normalize(p).split("/")) for p in ["increases/decreases", "higher/lower", "true/false", "safe/unsafe", "possible/impossible", "يزيد/ينقص", "اعلي/ادني", "صحيح/خاطئ", "امن/خطير", "ممكن/مستحيل", "augmente/diminue", "vrai/faux", "possible/impossible", "aumenta/disminuye", "verdadero/falso", "rose/fell", "open/closed", "grows/shrinks", "up/down", "increased/decreased", "safe/dangerous", "win/lose", "ارتفع/انخفض", "مفتوح/مغلق", "صعد/نزل", "زادت/انخفضت", "امن/خطر", "monte/descend", "ouvert/ferme", "ouverte/fermee", "augmente/baisse", "gagne/perdu", "sube/baja", "abierto/cerrado", "abierta/cerrada", "crece/disminuye", "gano/perdio", "subieron/bajaron"]]


def jaccard(a, b):
    a, b = set(a), set(b)
    if not a and not b:
        return 1.0
    return len(a & b) / len(a | b)


def pair_features(a, b):
    ta, tb = tokens(a), tokens(b)
    sa, sb = set(ta), set(tb)
    na, nb = numbers(a), numbers(b)
    antonym = any((x in sa and y in sb) or (y in sa and x in sb) for x, y in ANTONYMS)
    return [
        jaccard(sa, sb),
        jaccard([g for w in ta for g in char_grams(w)], [g for w in tb for g in char_grams(w)]),
        min(len(ta), len(tb)) / max(len(ta), len(tb), 1),
        jaccard(na, nb) if na or nb else 1.0,
        1.0 if na and nb and na != nb else 0.0,
        1.0 if bool(sa & NEGATIONS) != bool(sb & NEGATIONS) else 0.0,
        1.0 if antonym else 0.0,
        len(sa & sb) / max(min(len(sa), len(sb)), 1),
        jaccard([w[:4] for w in ta], [w[:4] for w in tb]),
    ]
