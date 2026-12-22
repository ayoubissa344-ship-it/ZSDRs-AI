// Paired comparison of two classifiers on the same examples:
// bootstrap 95% CI of the accuracy difference and an exact McNemar test.
// Input lines: group committee_correct member_correct
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <iostream>
#include <map>
#include <random>
#include <string>
#include <vector>

double mcnemar(int b, int c) {
    int n = b + c;
    if (n == 0) return 1.0;
    double tail = 0.0;
    for (int k = 0; k <= std::min(b, c); ++k)
        tail += std::exp(std::lgamma(n + 1.0) - std::lgamma(k + 1.0)
                         - std::lgamma(n - k + 1.0) - n * std::log(2.0));
    return std::min(1.0, 2.0 * tail);
}

int main() {
    std::map<std::string, std::vector<std::pair<int, int>>> groups;
    std::string name;
    for (int x, y; std::cin >> name >> x >> y;) groups[name].push_back({x, y});
    std::printf("| comparison | n | committee | member | diff (95%% CI) | McNemar p |\n");
    std::printf("|---|---|---|---|---|---|\n");
    for (const auto& [group, rows] : groups) {
        const int n = static_cast<int>(rows.size());
        double a = 0, m = 0;
        int b = 0, c = 0;
        for (auto [x, y] : rows) {
            a += x;
            m += y;
            b += x && !y;
            c += !x && y;
        }
        std::mt19937 rng(42);
        std::uniform_int_distribution<int> pick(0, n - 1);
        std::vector<double> diffs(20000);
        for (double& d : diffs) {
            int sum = 0;
            for (int i = 0; i < n; ++i) {
                const auto& r = rows[pick(rng)];
                sum += r.first - r.second;
            }
            d = static_cast<double>(sum) / n;
        }
        std::sort(diffs.begin(), diffs.end());
        std::printf("| %s | %d | %.3f | %.3f | %+.3f [%+.3f, %+.3f] | %.4f |\n", group.c_str(), n,
                    a / n, m / n, (a - m) / n, diffs[500], diffs[19499], mcnemar(b, c));
    }
}
