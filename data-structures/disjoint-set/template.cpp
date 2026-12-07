#include <iostream>
#include <vector>
using namespace std;

class DisjointSet {
private:
    vector<int> parent;
    vector<int> sz;
    int components;
    
public:
    DisjointSet(int n) : parent(n), sz(n, 1), components(n) {
        for (int i = 0; i < n; i++) {
            parent[i] = i;
        }
    }
    
    int find(int x) {
        if (parent[x] != x) {
            parent[x] = find(parent[x]); // Path compression
        }
        return parent[x];
    }
    
    bool unionSets(int x, int y) {
        int rootX = find(x);
        int rootY = find(y);
        
        if (rootX == rootY) return false;
        
        // Union by size (keeps component size queries O(alpha(n)))
        if (sz[rootX] < sz[rootY]) {
            swap(rootX, rootY);
        }
        parent[rootY] = rootX;
        sz[rootX] += sz[rootY];
        components--;
        return true;
    }
    
    bool connected(int x, int y) {
        return find(x) == find(y);
    }
    
    int getComponents() const {
        return components;
    }
    
    int getSize(int x) {
        return sz[find(x)];
    }
};

// Common disjoint set operations
int countComponents(int n, vector<vector<int>>& edges) {
    DisjointSet ds(n);
    for (auto& edge : edges) {
        ds.unionSets(edge[0], edge[1]);
    }
    return ds.getComponents();
}

bool validTree(int n, vector<vector<int>>& edges) {
    if (edges.size() != n - 1) return false;
    DisjointSet ds(n);
    for (auto& edge : edges) {
        if (ds.connected(edge[0], edge[1])) return false;
        ds.unionSets(edge[0], edge[1]);
    }
    return ds.getComponents() == 1;
}

int findCircleNum(vector<vector<int>>& isConnected) {
    int n = isConnected.size();
    DisjointSet ds(n);
    for (int i = 0; i < n; ++i) {
        for (int j = i + 1; j < n; ++j) {
            if (isConnected[i][j] == 1) {
                ds.unionSets(i, j);
            }
        }
    }
    return ds.getComponents();
}

int main() {
    DisjointSet ds(5);
    
    ds.unionSets(0, 1);
    ds.unionSets(2, 3);
    ds.unionSets(1, 4);
    
    cout << "Components: " << ds.getComponents() << endl;
    cout << "0 and 4 connected: " << (ds.connected(0, 4) ? "Yes" : "No") << endl;
    cout << "0 and 2 connected: " << (ds.connected(0, 2) ? "Yes" : "No") << endl;
    
    return 0;
}
