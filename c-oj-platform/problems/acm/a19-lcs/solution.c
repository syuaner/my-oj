#include <stdio.h>
#include <string.h>

static char a[1005], b[1005];
static int dp[2][1005];

int main(void) {
    while (fgets(a, sizeof a, stdin) != NULL) {
        if (fgets(b, sizeof b, stdin) == NULL) break;
        size_t la = strlen(a);
        size_t lb = strlen(b);
        while (la > 0 && (a[la - 1] == '\n' || a[la - 1] == '\r')) a[--la] = '\0';
        while (lb > 0 && (b[lb - 1] == '\n' || b[lb - 1] == '\r')) b[--lb] = '\0';

        for (size_t j = 0; j <= lb; j++) dp[0][j] = 0;
        int cur = 0;
        for (size_t i = 1; i <= la; i++) {
            int now = cur ^ 1;
            dp[now][0] = 0;
            for (size_t j = 1; j <= lb; j++) {
                if (a[i - 1] == b[j - 1]) {
                    dp[now][j] = dp[cur][j - 1] + 1;
                } else {
                    int x = dp[cur][j];
                    int y = dp[now][j - 1];
                    dp[now][j] = x > y ? x : y;
                }
            }
            cur = now;
        }
        printf("%d\n", dp[cur][lb]);
    }
    return 0;
}
