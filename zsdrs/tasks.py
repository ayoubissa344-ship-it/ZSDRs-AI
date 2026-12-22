"""Question generators with computed answers, in English and Arabic. Add a task with @task."""
import itertools
import random

TASKS = {}


def task(fn):
    TASKS[fn.__name__] = fn
    return fn


@task
def product(r):
    a, b = r.randint(100, 9999), r.randint(100, 9999)
    return f"{a} * {b}", f"{a} × {b}", a * b


@task
def modpow(r):
    a, e, m = r.randint(12, 98), r.randint(20, 299), r.randint(100, 998)
    return f"{a}^{e} mod {m}", f"باقي قسمة {a}^{e} على {m}", pow(a, e, m)


@task
def count(r):
    word = "".join(r.choice("abr") for _ in range(r.randint(12, 36)))
    return f"Count the letter r in: {word}", f"كم مرة يظهر الحرف r في: {word}", word.count("r")


@task
def reverse(r):
    word = "".join(r.choice("bcdfgklmnprst") for _ in range(14))
    return f"Write backwards: {word}", f"اكتب بالعكس: {word}", word[::-1]


@task
def ordering(r):
    """Transitive reasoning: facts are shuffled, one person is asked for by rank."""
    people = r.sample("ABCDEFGHKM", 6)  # tallest first
    facts = list(itertools.pairwise(people))
    r.shuffle(facts)
    rank = r.randint(2, 5)
    en = " ".join(f"{a} is taller than {b}." for a, b in facts) + f" Who is number {rank} from the tallest?"
    ar = " ".join(f"{a} أطول من {b}." for a, b in facts) + f" من صاحب المرتبة {rank} بدءا من الأطول؟"
    return en, ar, people[rank - 1].lower()


@task
def weekday(r):
    start, days = r.randint(1, 7), r.randint(100, 9999)
    return (f"Days are numbered Monday=1 to Sunday=7. Today is day {start}. Which number is it after {days} days?",
            f"الأيام مرقمة من الاثنين=1 إلى الأحد=7. اليوم رقمه {start}. ما رقم اليوم بعد {days} يوما؟",
            (start - 1 + days) % 7 + 1)


@task
def tracking(r):
    """State tracking through a chain of transfers."""
    box = {"A": r.randint(20, 60), "B": r.randint(20, 60), "C": r.randint(20, 60)}
    en = [f"Box {k} has {v} balls." for k, v in box.items()]
    ar = [f"في الصندوق {k} {v} كرة." for k, v in box.items()]
    for _ in range(6):
        src, dst = r.sample("ABC", 2)
        n = r.randint(0, box[src])
        box[src], box[dst] = box[src] - n, box[dst] + n
        en.append(f"Move {n} from {src} to {dst}.")
        ar.append(f"انقل {n} من {src} إلى {dst}.")
    ask = r.choice("ABC")
    return " ".join(en) + f" How many are in {ask}?", " ".join(ar) + f" كم كرة في {ask}؟", box[ask]


@task
def base(r):
    n, b = r.randint(200, 5000), r.choice((5, 6, 7))
    digits, rest = "", n
    while rest:
        digits, rest = str(rest % b) + digits, rest // b
    return f"Write {n} in base {b}.", f"اكتب العدد {n} في النظام ذي الأساس {b}.", digits


def generate(per_task=25, seed=0, names=None):
    items = []
    for name, make in TASKS.items():
        if names and name not in names:
            continue
        rng = random.Random(f"{name}:{seed}")
        for i in range(per_task):
            en, ar, gold = make(rng)
            items.append({"id": f"{name}-{seed}-{i}", "task": name, "en": en, "ar": ar, "gold": str(gold)})
    return items
