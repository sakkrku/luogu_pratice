"""洛谷 P1004 [NOIP2000 提高组] 方格取数

题意：
    N x N 的方格（N <= 9），某些格子里有正整数（<= 30），其余为 0。
    从左上角 (1,1) 走到右下角 (N,N)，只能向右或向下，共走两次，
    取走经过格子里的数（同一格只算一次），求两条路径取到的数字之和的最大值。

输入：
    第 1 行：N
    接下来若干行：x y v，表示第 x 行第 y 列的格子值为 v
    以一行 0 结束（兼容 "0" 和 "0 0 0" 两种写法）

输出：
    两条路径取得的最大数字和

思路（把"走两次"看成"两个人同时走"）：
    两条路径步数相同，每走一步 i+j 都增加 1，因此可以按 k = i+j 同步推进。

    f[k][i][j] = 两个人各走了 k-2 步，分别在第 i 行、第 j 行时
                 （列坐标由 k 唯一确定：列 = k - 行）取得的最大和。

    转移：每个人上一步只能来自上方或左方，组合出 4 个前驱状态取最大。
    若两人在同一格（i == j），该格的数字只能加一次。

    初值 f[2][1][1] = a[1][1]，答案 f[2N][N][N]。

复杂度：
    时间 O(N^3)，空间 O(N^3)，N <= 9 时非常小。
"""

import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return

    n = int(data[0])

    # 1-based 下标，开 (n+1) x (n+1)
    a = [[0] * (n + 1) for _ in range(n + 1)]

    # 读入所有非零格子，遇到 0 行结束
    idx = 1
    while idx < len(data):
        x = int(data[idx]); idx += 1
        if x == 0:                      # 结束标志："0" 或 "0 0 0"
            break
        y = int(data[idx]); idx += 1
        v = int(data[idx]); idx += 1
        a[x][y] = v                     # 关键：按坐标存，而不是按读入顺序

    NEG = -10 ** 9
    # f[k][i][j]：两人各走了 k-2 步，分别在第 i 行、第 j 行时的最大和
    f = [[[NEG] * (n + 1) for _ in range(n + 1)] for _ in range(2 * n + 1)]
    f[2][1][1] = a[1][1]

    for k in range(3, 2 * n + 1):
        for i in range(1, n + 1):
            c1 = k - i
            if not (1 <= c1 <= n):
                continue
            for j in range(1, n + 1):
                c2 = k - j
                if not (1 <= c2 <= n):
                    continue

                best = max(
                    f[k - 1][i - 1][j - 1],   # 两人都从上方来
                    f[k - 1][i - 1][j],       # 第一个人从上方，第二个人从左方
                    f[k - 1][i][j - 1],       # 第一个人从左方，第二个人从上方
                    f[k - 1][i][j],           # 两人都从左方来
                )
                # 两人在同一格时，数字只能算一次
                gain = a[i][c1] if i == j else a[i][c1] + a[j][c2]
                f[k][i][j] = best + gain

    print(f[2 * n][n][n])


main()
