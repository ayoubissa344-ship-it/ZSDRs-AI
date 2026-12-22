"""Train the committee and export it to JSON. Usage: python -m training.train"""
import json
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from sklearn.ensemble import ExtraTreesClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression, SGDClassifier
from sklearn.metrics import accuracy_score, brier_score_loss, f1_score
from sklearn.naive_bayes import BernoulliNB
from sklearn.neural_network import MLPClassifier
from sklearn.svm import LinearSVC

from training.data import CHALLENGE, pair_data, text_data
from zsdrs import ensemble
from zsdrs.text import DIM, features, pair_features

ROOT = Path(__file__).resolve().parents[1]


def matrix(texts, binary=False):
    data, cols, ptr = [], [], [0]
    for text in texts:
        idx = features(text)
        cols += idx
        data += [1.0 if binary else 1.0 / np.sqrt(len(idx))] * len(idx)
        ptr.append(len(cols))
    return csr_matrix((data, cols, ptr), shape=(len(texts), DIM))


def r(values):
    return np.round(values, 3).tolist()


def linear(name, weights, bias, a=1.0, c=0.0, binary=False):
    return {"name": name, "kind": "linear", "w": r(weights), "b": float(bias), "a": float(a), "c": float(c), "binary": binary}


def mlp(x, y):
    net = MLPClassifier((8,), alpha=1e-3, max_iter=600, learning_rate_init=0.01, random_state=3).fit(x, y)
    return {"name": "mlp", "kind": "mlp", "w1": r(net.coefs_[0].T), "b1": r(net.intercepts_[0]),
            "w2": r(net.coefs_[1].ravel()), "b2": float(net.intercepts_[1][0])}


def margins(name, x, y):
    """Linear SVM with Platt scaling."""
    svm = LinearSVC(C=0.5, random_state=3).fit(x, y)
    platt = LogisticRegression().fit(svm.decision_function(x).reshape(-1, 1), y)
    return linear(name, svm.coef_[0], svm.intercept_[0], platt.coef_[0][0], platt.intercept_[0])


def logistic(x, y):
    m = LogisticRegression(C=8, max_iter=3000).fit(x, y)
    return linear("logistic", m.coef_[0], m.intercept_[0])


def train_text(task):
    texts, y = text_data(task, False)
    x, xb, y = matrix(texts), matrix(texts, True), np.array(y)
    nb = BernoulliNB(alpha=0.5).fit(xb, y)
    p = np.exp(nb.feature_log_prob_)
    absent = np.log(1 - p)
    weights = (np.log(p[1]) - np.log(p[0])) - (absent[1] - absent[0])
    bias = nb.class_log_prior_[1] - nb.class_log_prior_[0] + (absent[1] - absent[0]).sum()
    sgd = SGDClassifier(loss="log_loss", penalty="elasticnet", alpha=2e-4, random_state=3).fit(x, y)
    return [logistic(x, y), linear("naive_bayes", weights, bias, binary=True),
            margins("linear_svm", x, y), linear("elastic_sgd", sgd.coef_[0], sgd.intercept_[0]), mlp(x, y)]


def export_tree(tree, node=0):
    if tree.children_left[node] < 0:
        counts = tree.value[node][0]
        return round(float(counts[1] / counts.sum()), 4)
    return [int(tree.feature[node]), float(tree.threshold[node]),
            export_tree(tree, tree.children_left[node]), export_tree(tree, tree.children_right[node])]


def train_pair(task):
    pairs, y = pair_data(task, False)
    x, y = np.array([pair_features(*p) for p in pairs]), np.array(y)
    members = [logistic(x, y), margins("linear_svm", x, y), mlp(x, y)]
    for name, cls in (("random_forest", RandomForestClassifier), ("extra_trees", ExtraTreesClassifier)):
        forest = cls(n_estimators=15, max_depth=5, random_state=3).fit(x, y)
        members.append({"name": name, "kind": "forest", "trees": [export_tree(t.tree_) for t in forest.estimators_]})
    return members


def metrics(y, probs):
    pred = [p >= 0.5 for p in probs]
    return {"n": len(y), "accuracy": round(accuracy_score(y, pred), 3),
            "f1": round(f1_score(y, pred), 3), "brier": round(brier_score_loss(y, probs), 3)}


def main():
    tasks = {t: train_text(t) for t in ensemble.TEXT_TASKS}
    tasks |= {t: train_pair(t) for t in ensemble.PAIR_TASKS}
    bundle = json.dumps({"dim": DIM, "tasks": tasks}, separators=(",", ":"))
    ensemble.MODEL_FILE.write_text(bundle, encoding="utf-8")
    (ROOT / "web" / "models.js").write_text(f"globalThis.ZSDRS_MODELS={bundle};\n", encoding="utf-8")
    ensemble.load.cache_clear()

    report = {"held_out_phrasing": {}, "challenge": {}}
    for task in ensemble.TEXT_TASKS:
        texts, y = text_data(task, True)
        report["held_out_phrasing"][task] = metrics(y, [ensemble.score_text(t)[task]["probability"] for t in texts])
        cases = [(label, ensemble.score_text(t)[task]["probability"]) for k, label, t in CHALLENGE if k == task]
        report["challenge"][task] = metrics(*map(list, zip(*cases)))
    for task in ensemble.PAIR_TASKS:
        pairs, y = pair_data(task, True)
        report["held_out_phrasing"][task] = metrics(y, [ensemble.score_pair(*p)[task]["probability"] for p in pairs])
    (ROOT / "docs" / "evaluation.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    print("members:", sum(map(len, tasks.values())), "size:", len(bundle))


if __name__ == "__main__":
    main()
