// Problem 1: You are given a string s containing only '(' and ')'.
//  You must remove exactly one opening bracket ( and one closing bracket ) from the string.
// After removing them, determine whether the remaining string is a valid parentheses sequence.
// Output: “Valid” if the remaining string is balanced.“Invalid” otherwise.
#include<iostream>
#include<string>
using namespace std;

bool isValid(string s) {
    int balance = 0;
    for(char c : s) {
        if(c == '(') balance++;
        else balance--;
        if(balance < 0) return false;
    }
    return balance == 0;
}

int main() {
    string s;
    cout << "Enter a string containing only '(' and ')': ";
    cin >> s;
    
    bool found = false;
    
    // Try removing one '(' and one ')'
    for(int i = 0; i < s.length(); i++) {
        if(s[i] == '(') {
            for(int j = 0; j < s.length(); j++) {
                if(s[j] == ')') {
                    string temp = "";
                    for(int k = 0; k < s.length(); k++) {
                        if(k != i && k != j) {
                            temp += s[k];
                        }
                    }
                    if(isValid(temp)) {
                        found = true;
                        break;
                    }
                }
            }
            if(found) break;
        }
    }
    
    if(found) {
        cout << "Valid" << endl;
    } else {
        cout << "Invalid" << endl;
    }
    
    return 0;
}