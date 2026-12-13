#sum
#include <stdio.h>
int main(){
    printf("hello world\n");
    int a = 10; 
    int b = 20;
    int c = a + b;
    printf("The sum of a and b is: %d\n", c);
    return 0;

}
#swapping
#include <stdio.h>

int main() {
    int a = 10;
    int b = 20;
    int c = a;
    a = b;
    b = c;

    printf("swapping the values of a and b\n");
    return 0;
}
#simpleinterest
#include <stdio.h>
int main() {
    float principal, rate, time, si;

    printf("Enter Principal amount: ");
    scanf("%f", &principal);

    printf("Enter Rate of interest: ");
    scanf("%f", &rate);

    printf("Enter Time (in years): ");
    scanf("%f", &time);

    // Formula: SI = (P * T * R) / 100
    si = (principal * time * rate) / 100;

    printf("Simple Interest = %.2f\n", si);

    return 0;
}