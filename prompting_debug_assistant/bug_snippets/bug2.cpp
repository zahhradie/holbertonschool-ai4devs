#include <iostream>
using namespace std;

void printLastN(int arr[], int size, int n) {
    if (n <= 0) {
        return;
    }

    int start = size - n;
    for (int i = start; i <= size; i++) {
        cout << arr[i] << " ";
    }
    cout << endl;
}

int main() {
    int scores[5] = {10, 20, 30, 40, 50};
    printLastN(scores, 5, 2);
    return 0;
}
