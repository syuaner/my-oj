#include <stdio.h>
#include <string.h>

int main(void) {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    char a[1005], b[1005], sum[1006];
    for (int tc = 1; tc <= T; tc++) {
        if (scanf("%1000s %1000s", a, b) != 2) return 0;
        int la = (int)strlen(a), lb = (int)strlen(b);
        int i = la - 1, j = lb - 1, k = 0, carry = 0;
        while (i >= 0 || j >= 0 || carry > 0) {
            int da = i >= 0 ? a[i--] - '0' : 0;
            int db = j >= 0 ? b[j--] - '0' : 0;
            int v = da + db + carry;
            sum[k++] = (char)('0' + v % 10);
            carry = v / 10;
        }
        sum[k] = '\0';
        printf("Case %d:\n%s + %s = ", tc, a, b);
        for (int p = k - 1; p >= 0; p--) putchar(sum[p]);
        putchar('\n');
    }
    return 0;
}
