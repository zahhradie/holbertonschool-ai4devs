#include <stdio.h>

int square(int number) {
    int result = number * number;
    return result;
}

int main() {
    int number = 5;

    int result = square(number);

    printf("Square: %d\n", result);

    return 0;
}
