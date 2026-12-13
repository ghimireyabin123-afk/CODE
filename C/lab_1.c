#include <stdio.h>
// int main(){
//     printf("Name: Biwash Ghimire\n");
//     printf("Address: chapakot_syangja\n");
//     printf("Age: 19\n");
//     printf("College: LEC\n");
//     return 0;
// }   

// Qn 2


// #include <stdio.h>
// int main()
// {
// float a, b;
// printf("20, 40 : ");
// scanf("%f %f", &a, &b);
// printf("Sum = %.2f\n", a + b);
// printf("Difference = %.2f\n", a - b);
// printf("Product = %.2f\n", a * b);
// if (b != 0)
// printf("Quotient = %.2f\n", a / b);
// else
// printf("Quotient is undefined (division by zero).\n");
// return 0;
// }
// Output 



//qn 3
// #include <stdio.h>
// int main()
// {
// float length, breadth, area, perimeter;
// printf("Enter length and breadth: ");
// scanf("%f %f", &length, &breadth);
// area = length * breadth;
// perimeter = 2 * (length + breadth);
// printf("Area = %.2f\n", area);
// printf("Perimeter = %.2f\n", perimeter);
// return 0;
// }



// qn4
// #include <stdio.h>
// int main(void)
// {
// float radius, area, circumference;
// const float PI = 3.14159f;
// printf("Enter radius: ");
// scanf("%f", &radius);
// area = PI * radius * radius;
// circumference = 2 * PI * radius;
// printf("Area = %.2f\n", area);
// printf("Circumference = %.2f\n", circumference);
// return 0;
// }



// qn5
// #include <stdio.h>
// int main(void)
// {
// float celsius, fahrenheit;
// printf("Enter temperature in Celsius: ");
// scanf("%f", &celsius);
// fahrenheit = (celsius * 9.0f / 5.0f) + 32;
// printf("Temperature in Fahrenheit = %.2f\n", fahrenheit);
// return 0;
// }


// qn6
// #include <stdio.h>
// int main(void)
// {
// int a, b, temp;
// printf("Enter two numbers: ");
// scanf("%d %d", &a, &b);
// temp = a;
// a = b;
// b = temp;
// printf("After swapping: a = %d, b = %d\n", a, b);
// return 0;
// }

// qn7
// #include <stdio.h>
// int main(void)
// {
// float principal, rate, time, si;
// printf("Enter principal, rate and time: ");
// scanf("%f %f %f", &principal, &rate, &time);
// si = (principal * rate * time) / 100;
// printf("Simple Interest = %.2f\n", si);
// return 0;
// }

// qn8
// #include <stdio.h>
// int main(void)
// {
// float n1, n2, n3, n4, n5, average;
// printf("Enter five numbers: ");
// scanf("%f %f %f %f %f", &n1, &n2, &n3, &n4, &n5);
// average = (n1 + n2 + n3 + n4 + n5) / 5;
// printf("Average = %.2f\n", average);
// return 0;
// }
// qn9
// #include <stdio.h>
// int main(void)
// {
// float n, square, cube;
// printf("Enter a number: ");
// scanf("%f", &n);
// square = n * n;
// cube = n * n * n;
// printf("Square = %.2f\n", square);
// printf("Cube = %.2f\n", cube);
// return 0;
// }
qn10
// include <stdio.h>
// int main(void)
// {
// int totalDays, years, weeks, days, remainder;
// printf("Enter total number of days: ");
// scanf("%d", &totalDays);
// years = totalDays / 365;
// remainder = totalDays % 365;
// weeks = remainder / 7;
// days = remainder % 7;
// printf("Years = %d\n", years);
// printf("Weeks = %d\n", weeks);
// printf("Days = %d\n", days);
// return 0;
// }
// qn11
// #include <stdio.h>
// int main(void)
// {
// float m1, m2, m3, m4, m5;
// float total, average, percentage;
// printf("Enter marks of five subjects (each out of 100): ");
// scanf("%f %f %f %f %f", &m1, &m2, &m3, &m4, &m5);
// total = m1 + m2 + m3 + m4 + m5;
// average = total / 5;
// percentage = (total / 500) * 100;
// printf("Total Marks = %.2f out of 500\n", total);
// printf("Average = %.2f\n", average);
// printf("Percentage = %.2f%%\n", percentage);
// return 0;
// }
// qn12
