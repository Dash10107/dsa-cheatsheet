// problem: two_sat
// template: algorithms/flow-and-2sat/template.cpp
#include <cstdio>
#include <cstdlib>

int main() {
    int n, m;
    if (scanf(" p cnf %d %d", &n, &m) != 2) return 0;
    TwoSAT sat(n);
    for (int i = 0; i < m; ++i) {
        int a, b, zero;
        scanf("%d %d %d", &a, &b, &zero);
        sat.addClause(abs(a) - 1, a > 0, abs(b) - 1, b > 0);
    }
    auto result = sat.solve();
    if (!result) {
        printf("s UNSATISFIABLE\n");
        return 0;
    }
    printf("s SATISFIABLE\nv");
    for (int i = 0; i < n; ++i) printf(" %d", (*result)[i] ? i + 1 : -(i + 1));
    printf(" 0\n");
}
