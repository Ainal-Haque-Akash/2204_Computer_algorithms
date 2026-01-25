// Problem 2: You are given a string consisting only of the characters < and >.
// Your task is to assign numbers to each character following this rule:
// Let k be the number of < in the string.
// First print k + 1.
// Then assign numbers to the characters from left to right:
// For every <, assign numbers starting from k, decreasing by 1 each time.
// For every >, assign numbers starting from k + 2, increasing by 1 each time.
// Print all assigned numbers in one line, space separated.
#include<iostream>
#include<string>
#include<vector>
using namespace std;
int main() {
    string s;
    cout<<"Enter a string containing only '<' and '>' :";
    cin>>s;
    int countleft = 0;
    for ( char c : s ){
        if(c =='<') countleft++;
    }
    cout<<countleft + 1<< " ";
    int leftnum = countleft;
    int rightnum = countleft + 2;
    for (char c : s) {
        if (c == '<') {
            cout << leftnum << " ";
            leftnum--;
        } else {
            cout << rightnum << " ";
            rightnum++;
        }
    }
    cout << endl;
    return 0;}