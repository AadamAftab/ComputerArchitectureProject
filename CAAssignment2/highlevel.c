#include <stdio.h>

int main(){
        int A[10] = {10,10,10,10,10,10,10,10, 10,100};
    int sum = 0;

    for(int i = 0; i < 10; i++) {
        sum += A[i];
    }

    printf("%d", sum);

}