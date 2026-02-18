// Given n tasks, where each task has a start time and an end time, 
// the objective is to select and execute the maximum number of non-overlapping tasks.
// A task can only be performed if its start time is greater than or equal to the finish time of the previously selected task.
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

bool compare(pair<int,int> a, pair<int,int> b) {
    return a.second < b.second; // sort by end time
}

int main() {
    int n;
    cout << "Enter number of tasks: ";
    cin >> n;

    vector<pair<int,int>> tasks(n);

    for(int i = 0; i < n; i++) {
        cout << "Enter start and end time: ";
        cin >> tasks[i].first >> tasks[i].second;
    }

    // Sort tasks by end time
    sort(tasks.begin(), tasks.end(), compare);

    int count = 0;
    int last_end = 0;

    for(int i = 0; i < n; i++) {
        if(tasks[i].first >= last_end) {
            count++;
            last_end = tasks[i].second;
        }
    }

    cout << "Maximum number of non-overlapping tasks: " << count << endl;

    return 0;
}