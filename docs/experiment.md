# Committee vs. single members

Text tasks pooled. `dev` informed model changes; `blind` did not. Both were written by the project author and are small. p-values are not corrected for multiple comparisons.

## blind

| comparison | n | committee | member | diff (95% CI) | McNemar p |
|---|---|---|---|---|---|
| elastic_sgd | 40 | 0.850 | 0.825 | +0.025 [-0.050, +0.100] | 1.0000 |
| linear_svm | 40 | 0.850 | 0.850 | +0.000 [-0.075, +0.075] | 1.0000 |
| logistic | 40 | 0.850 | 0.850 | +0.000 [-0.075, +0.075] | 1.0000 |
| mlp | 40 | 0.850 | 0.725 | +0.125 [+0.025, +0.225] | 0.0625 |
| naive_bayes | 40 | 0.850 | 0.725 | +0.125 [+0.025, +0.225] | 0.0625 |


## dev

| comparison | n | committee | member | diff (95% CI) | McNemar p |
|---|---|---|---|---|---|
| elastic_sgd | 160 | 0.881 | 0.825 | +0.056 [+0.013, +0.100] | 0.0225 |
| linear_svm | 160 | 0.881 | 0.875 | +0.006 [-0.025, +0.037] | 1.0000 |
| logistic | 160 | 0.881 | 0.863 | +0.019 [-0.013, +0.050] | 0.4531 |
| mlp | 160 | 0.881 | 0.831 | +0.050 [+0.013, +0.087] | 0.0215 |
| naive_bayes | 160 | 0.881 | 0.850 | +0.031 [-0.025, +0.087] | 0.3833 |
