/* /* int age;
char eva;
int main()
{
    age = 23;
    eva = 'A';
    printf("age = %d\n", age);
    printf("eva = %c\n", eva);
    return 0;
}
 */
/* int age=23;
char eva='A';  */
/* double height, weight;
int main()
{
    height = 1.75;
    weight = 70.5;
    printf("height = %.2lf\n", height);
    printf("weight = %.2lf\n", weight);
    return 0;
} */
// int a;
// float b;
// char c;
// scanf("%d %f %c", &a, &b, &c);  
#include <stdio.h>  // 【必须添加】引入标准输入输出库，否则 printf 无法识别

int age = 24;
float weight = 70.5;
char eva = 'A';

int main() {
    printf("age = %d\n", age);      // 建议添加 \n 换行，否则输出会连在一起
    printf("weight = %f\n", weight);
    printf("eva = %c\n", eva);
    
    return 0;
}