// problem: zalgorithm
// template: algorithms/string-algorithms/template.cpp
#include <cstdio>

int main() {
    static char buf[500005];
    if (scanf("%500004s", buf) != 1) return 0;
    vector<int> z = zFunction(string(buf));
    for (size_t i = 0; i < z.size(); ++i) printf("%d%c", z[i], i + 1 == z.size() ? '\n' : ' ');
}
