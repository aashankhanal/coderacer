// basic arithmetic using functions
#include <stdio.h>

int add(int a, int b) {
    return a + b;
}

int sub(int a, int b) {
    return a - b;
}

/* renamed from 'div' to 'mod' to avoid clashing with standard library and to return modulus */
int mod(int a, int b) {
    return a % b;
}

int main(void) {
    int num1, num2;
    int sum, difference, modulus, quotient;

    printf("Enter two integers: ");
    if (scanf("%d %d", &num1, &num2) != 2) {
        printf("Invalid input.\n");
        return 1;
    }

    sum = add(num1, num2);
    difference = sub(num1, num2);
    printf("Sum: %d\n", sum);
    printf("Difference: %d\n", difference);

    if (num2 != 0) {
        quotient = num1 / num2;
        modulus = mod(num1, num2);
        printf("Division: %d\n", quotient);
        printf("Modulus: %d\n", modulus);

        if (modulus != 0) {
            printf("There is a remainder\n");
        } else {
            printf("There is no remainder\n");
        }
    } else {
        printf("Error: Division by zero is not allowed.\n");
    }

    return 0;
}
