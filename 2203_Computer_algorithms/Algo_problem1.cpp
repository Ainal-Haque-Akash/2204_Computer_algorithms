/*Write a program that takes an array of integers as input. The program should determine the minimum and maximum elements of the array.
Then, it should evaluate whether the sum of the minimum and maximum elements is divisible by 2 (i.e., whether the sum is even).
Based on this condition, the program must compute and output the minimum and maximum number of operations required to satisfy the divisibility condition.*/
#include<iostream>
#include<vector>
#include<algorithm>
using namespace std;

int main()
{
    int a;
    cout<<"enter the number of elements: ";
    cin>>a;
    vector<int> arr(a);
    for(int i = 0; i < a; i++)
    {
        cin>>arr[i];
    }
    int mn = *min_element(arr.begin(),arr.end());
    int mx = *max_element(arr.begin(),arr.end());

    int sum = mn + mx;

    cout<<"smallest element: "<<mn<<endl;
    cout<<"largest element: "<<mx<<endl;

    if(sum % 2 ==0)
    {
                cout << "Sum is even" << endl;
        cout << "Minimum operations: 0" << endl;
        cout << "Maximum operations: 0" << endl;
    }
    else
    {
                cout << "Sum is odd" << endl;
        cout << "Minimum operations: 1" << endl;
        cout << "Maximum operations: "<<abs(mx - mn) << endl;
    }
    return 0;
}
