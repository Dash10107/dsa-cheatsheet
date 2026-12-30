# C++ STL Comparators & GNU PBDS

Custom comparators let `sort`, ordered containers, heaps, and GNU Policy-Based Data Structures
use an ordering other than `operator<`. The same basic rule applies to each one:
`comp(a, b)` must return `true` exactly when `a` is ordered before `b`.

---

## 1. Strict weak ordering

A comparator must define a **strict weak ordering**:

- Irreflexive: `comp(x, x)` is always `false`.
- Asymmetric: `comp(a, b)` and `comp(b, a)` cannot both be `true`.
- Transitive: if `comp(a, b)` and `comp(b, c)` are true, then `comp(a, c)` must be true.
- Equivalent elements must be handled consistently.

Use `<` (or an equivalent comparison), never `<=`, for ordered containers. Do not compare
floating-point values with `==` in a comparator; for example, use an epsilon only if the
equality relationship is intentionally stable.

```cpp
#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::vector<int> values = {3, 1, 4, 2};

    std::sort(values.begin(), values.end(),
              [](int a, int b) { return a > b; });

    for (int value : values) {
        std::cout << value << ' ';
    }
    std::cout << '\n';
}
```

Expected output:

```text
4 3 2 1
```

`comp(a, b) == true` means **`a` is ordered before `b`**, not that `a` is larger or smaller in
some unrelated sense.

### Lambda comparators

```cpp
#include <set>
#include <iostream>
#include <functional>

int main() {
    auto descending = [](int a, int b) {
        return a > b;
    };

    std::set<int, decltype(descending)> values(descending);
    values.insert(3);
    values.insert(1);
    values.insert(2);

    for (int value : values) {
        std::cout << value << ' ';
    }
    std::cout << '\n';
}
```

Expected output:

```text
3 2 1
```

Pass the lambda when constructing the container; the comparator type may have no default
constructor or may capture state.

### Function-object comparators

```cpp
#include <set>
#include <string>
#include <iostream>
#include <functional>

struct LongerFirst {
    bool operator()(const std::string& a,
                    const std::string& b) const {
        if (a.size() != b.size()) {
            return a.size() > b.size();
        }
        return a < b;
    }
};

int main() {
    std::set<std::string, LongerFirst> names;
    names.insert("Ada");
    names.insert("Be");
    names.insert("Carl");
    names.insert("Bob");

    for (const std::string& name : names) {
        std::cout << name << '\n';
    }
}
```

Expected output:

```text
Carl
Ada
Bob
Be
```

Avoid `return a <= b;`, return types that are not a strict comparison, and comparators that
depend on mutable external state. Such violations can make `std::set` and `std::map`
behavior undefined or inconsistent.

---

## 2. `priority_queue` custom ordering

`std::priority_queue<T>` is a **max-heap**: the largest element is `top()`.

```cpp
#include <iostream>
#include <queue>
#include <vector>
#include <functional>

int main() {
    std::priority_queue<int> maxHeap;
    maxHeap.push(3);
    maxHeap.push(1);
    maxHeap.push(5);
    std::cout << maxHeap.top() << '\n';

    std::priority_queue<int, std::vector<int>, std::greater<int>> minHeap;
    minHeap.push(3);
    minHeap.push(1);
    minHeap.push(5);
    std::cout << minHeap.top() << '\n';
}
```

Expected output:

```text
5
1
```

For `priority_queue`, comparator semantics are direction-reversed from the intuition used
with `std::sort`: an element that is **greater** under the stored comparator is considered
higher priority. This is why `std::greater<int>` produces a min-heap.

```cpp
#include <iostream>
#include <queue>
#include <string>
#include <vector>
#include <functional>

struct Task {
    int priority;
    std::string name;
};

struct HigherPriorityFirst {
    bool operator()(const Task& a, const Task& b) const {
        // true means a should come after b, so b (larger priority) is on top
        return a.priority < b.priority;
    }
};

int main() {
    std::priority_queue<Task, std::vector<Task>, HigherPriorityFirst> pq;
    pq.push({1, "low"});
    pq.push({5, "high"});
    pq.push({3, "medium"});

    while (!pq.empty()) {
        const Task task = pq.top();
        std::cout << task.priority << ' ' << task.name << '\n';
        pq.pop();
    }
}
```

Expected output:

```text
5 high
3 medium
1 low
```

Insertion and removal are $O(\log N)$; reading `top()` is $O(1)$.

---

## 3. GNU PBDS ordered set

GNU Policy-Based Data Structures are available with GCC/libstdc++. Include both headers and
use the `__gnu_pbds` namespace:

```cpp
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
#include <functional>

using namespace __gnu_pbds;

template <typename T>
using ordered_set = tree<
    T,
    null_type,
    std::less<T>,
    rb_tree_tag,
    tree_order_statistics_node_update>;
```

This is a GNU `libstdc++` extension, **not ISO C++**. It is not generally supported by MSVC
or by Clang configured with libc++; portability depends on the contest/platform toolchain.
Some GCC setups, especially when non-GNU standard modes are used, may require the GNU
extensions to be enabled.

### Order statistics example

```cpp
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
#include <iostream>
#include <functional>

using namespace __gnu_pbds;

template <typename T>
using ordered_set = tree<
    T,
    null_type,
    std::less<T>,
    rb_tree_tag,
    tree_order_statistics_node_update>;

int main() {
    ordered_set<int> values;
    values.insert(10);
    values.insert(20);
    values.insert(20);
    values.insert(30);

    std::cout << values.order_of_key(25) << '\n'; // 2

    auto it = values.find_by_order(1); // zero-based
    if (it != values.end()) {
        std::cout << *it << '\n';
    }

    auto out = values.find_by_order(10);
    std::cout << (out == values.end()) << '\n';
}
```

Expected output:

```text
2
20
1
```

- `order_of_key(x)` returns the number of elements whose keys are strictly less than `x`.
- `find_by_order(k)` returns an iterator to the zero-based $k$-th smallest element.
- `find_by_order(k)` returns `end()` when $k$ is outside $[0, \text{size})$.
- Inserts, erases, `order_of_key`, and `find_by_order` are typically $O(\log N)$.

---

## 4. Preserving duplicates in PBDS

A normal `tree<T, null_type, ...>` stores unique keys, just like `std::set`. Use
`pair<T, int>` when duplicate values must remain as separate keys:

```cpp
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
#include <iostream>
#include <utility>
#include <functional>

using namespace __gnu_pbds;

template <typename T>
using ordered_set = tree<
    T,
    null_type,
    std::less<T>,
    rb_tree_tag,
    tree_order_statistics_node_update>;

int main() {
    ordered_set<std::pair<int, int>> values;
    int unique_id = 0;

    values.insert({20, unique_id++});
    values.insert({10, unique_id++});
    values.insert({20, unique_id++});
    values.insert({30, unique_id++});

    const int target = 20;
    int first = values.order_of_key({target, 0});
    int after = values.order_of_key({target, 2147483647});
    std::cout << "count=" << after - first << '\n';
    std::cout << "first-rank=" << first << '\n';

    auto it = values.find_by_order(2);
    if (it != values.end()) {
        std::cout << "second-smallest=" << it->first << '\n';
    }
}
```

Expected output:

```text
count=2
first-rank=1
second-smallest=20
```

The first pair rank in this example is 1 because value `10` comes first. `order_of_key`
uses the pair's lexicographic order, so `{target, 0}` begins at the target value and
`{target, 2147483647}` ends the target block for IDs in the example.

Do **not** use `less_equal<T>` as the PBDS comparator to simulate duplicate values.
`less_equal` violates strict weak ordering and can break insertion and order-statistics
behavior.

---

## 5. `std::multiset` alternative

Use `std::multiset<T>` when only sorted duplicate values and ordinary range operations are
needed. It is portable ISO C++ and does not require GNU PBDS.

```cpp
#include <iostream>
#include <set>

int main() {
    std::multiset<int> values = {10, 20, 20, 30};

    auto it = values.find(20);
    if (it != values.end()) {
        values.erase(it); // erases one iterator occurrence
    }
    std::cout << values.count(20) << '\n';

    values.erase(20); // erases every 20
    std::cout << values.count(20) << '\n';
}
```

Expected output:

```text
1
0
```

`ms.erase(value)` removes **all** elements equivalent to `value`. Erasing an iterator removes
only that one occurrence. When using `find`, always guard `it != ms.end()` before calling
`erase(it)`.

`std::multiset` does not directly provide PBDS-style `find_by_order(k)` or
`order_of_key(x)` operations. Use PBDS or another order-statistics structure when rank
queries are required.
