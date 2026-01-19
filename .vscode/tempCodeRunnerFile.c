// //printing patterns in a line
// //#include <stdio.h>
// //int main() {
// //    int i, j, rows;
// //    for(i = 1; i <= 5; ++i) {
// //        for(j = 1; j <= 3; ++j) {
// //            printf("* ");
// //        }
// //        printf("\n");
// //    }
// //    return 0;
// //}


// //printing patterns in a liine
// //#include <stdio.h>
// //int main() {
// //    int i, j, rows;
// //    for(i = 1; i <= 5; ++i) {
// //        for(j = 1; j <= i; ++j) {
// //            printf("* ");
// //        }
// //        printf("\n");
// //    }
// //    return 0;
// //}


// //printing number patterns
// #include <stdio.h>
// int main() {
//     int i, j, rows=1;
//     for(i = 1; i <= 3; ++i) {
//         for(j = 1; j<=3; ++j) {
//             printf("%d ", rows);
//             rows++;
//         }
//         printf("\n");
//     }
//    return 0;
// }


//using break statement
//#include<stdio.h>
//int main() {
// int i;
// for(i = 1; i <= 10; i++) {
//     if(i == 5) {
//         break;
//     }
//     printf("%d\n", i);
// }   
// return 0;
//}

// using flag in array
#include<stdio.h>
int main() {
 int numbers[] = {10, 20, 30, 40, 50};
 int i, flag = 0, search = 30;
 for(i = 0; i < 5; i++) {
     if(numbers[i] == search) {
         flag = 1;
         break;
     }
 }
 if(flag == 1) {
     printf("Element found\n");
 } else {
     printf("Element not found\n");
 }
 return 0;
}


