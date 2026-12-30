#include <iostream>
#include <string>
using namespace std;

int main() {
    string grades[3] = {"80", "90", "100"};
    string total = "0";

    for (int i = 0; i < 3; i++) {
        total = total + grades[i];
    }

    cout << "Total: " << total << endl;
    return 0;
}
