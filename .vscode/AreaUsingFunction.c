// area of rectangle using function
#include <stdio.h>
float area(float length, float width) {
    return length * width;
}
int main() {
    float length, width, rect_area;
    printf("Enter length and width of the rectangle: ");
    scanf("%f %f", &length, &width);
    rect_area = area(length, width);
    printf("Area of the rectangle: %.2f\n", rect_area);
    return 0;
}