#include <iostream>
#include <vector>
#include <unordered_map>
#include <cstdio>

using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    freopen("SDB.INP", "r", stdin);
    freopen("SDB.OUT", "w", stdout);

    int n;
    if (!(cin >> n)) return 0;

    vector<int> a(n);
    unordered_map<int, int> dem;
    dem.reserve(n);

    for (int i = 0; i < n; i++) {
        cin >> a[i];
        dem[a[i]]++;
    }

    vector<int> ket_qua;
    for (int i = 0; i < n; i++) {
        if (dem[a[i]] == 1) {
            ket_qua.push_back(a[i]);
        }
    }

    cout << ket_qua.size() << "\n";
    for (int x : ket_qua) {
        cout << x << "\n";
    }

    return 0;
}
