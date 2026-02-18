// Given an array of integers (which may include negative numbers and duplicates), 
// you are allowed to add the same integer value k to every element of the array.
//  The goal is to choose k such that the MEX (Minimum Excluded Non-Negative Integer) of the resulting array is maximized.
//  The MEX of an array is the smallest non-negative integer that does not appear in the array.
#include <iostream>
#include <vector>
#include <set>
using namespace std;

int find_mex(vector<int> arr) {
    set<int> s(arr.begin(), arr.end());
    int mex = 0;
    while(s.count(mex)) {
        mex++;
    }
    return mex;
}

int main() {
    int n;
    cout << "Enter number of elements: ";
    cin >> n;

    vector<int> arr(n);
    for(int i = 0; i < n; i++) {
        cin >> arr[i];
    }

    int best_mex = 0;

    for(int i = 0; i < n; i++) {
        int k = -arr[i];

        vector<int> shifted;
        for(int j = 0; j < n; j++) {
            shifted.push_back(arr[j] + k);
        }

        best_mex = max(best_mex, find_mex(shifted));
    }

    cout << "Maximum possible MEX: " << best_mex << endl;

    return 0;
}
