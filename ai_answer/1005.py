# 洛谷 P1005 [NOIP 2007 提高组] 矩阵取数游戏
# 题意：n 行 m 列，每轮从每一行的行首或行尾各取一个数（共取 m 轮），
#       第 i 轮取到的数乘 2^i，求 m 轮之后的最大总得分。
# 关键：每一轮乘的 2^i 是全局轮次，各行互不影响，
#       所以可以逐行做区间 DP，把每行的最优得分相加。
# 数据：1 <= n, m <= 80，0 <= a[i][j] <= 1000；答案很大，Python 大整数天然支持。

import sys                                            # 导入 sys，借助 buffer 一次性读入全部输入

def main():                                           # 主函数：集中存放逻辑，变量作用域清晰
    data = sys.stdin.buffer.read().split()            # 一次性读入全部输入并按空白切成字符串列表
    if not data:                                      # 防御性判断：输入为空时
        return                                        # 直接结束，避免访问 data[0] 越界
    n = int(data[0])                                  # 第 1 个数是矩阵的行数 n
    m = int(data[1])                                  # 第 2 个数是矩阵的列数 m
    idx = 2                                           # 数据指针：第 3 个元素开始是矩阵内容

    pow2 = [1] * (m + 1)                              # pow2[k] 用来存 2^k（k 从 0 到 m）
    for k in range(1, m + 1):                         # 从 1 到 m 递推计算 2 的幂
        pow2[k] = pow2[k - 1] * 2                     # 递推式：2^k = 2^(k-1) * 2，省去反复调用 pow

    total = 0                                         # 总得分：所有行最优得分之和
    for _ in range(n):                                # 逐行处理，行与行之间互不影响
        a = [0] + [int(data[idx + j]) for j in range(m)]   # 读入当前行的 m 个数，下标用 1..m（0 位占位）
        idx += m                                      # 当前行读完后，数据指针后移 m 个

        dp = [[0] * (m + 1) for _ in range(m + 1)]    # dp[i][j] 表示当前行区间 [i,j] 能取得的最大得分
        for i in range(1, m + 1):                     # 初始化长度为 1 的区间
            dp[i][i] = a[i] * pow2[m]                 # 只剩一个数时它必在第 m 轮被取，乘 2^m

        for length in range(2, m + 1):                # 按区间长度从小到大枚举
            mult = pow2[m - length + 1]               # 剩余 length 个数时，本次是第 m-length+1 轮
            for i in range(1, m - length + 2):        # 枚举区间左端点 i
                j = i + length - 1                    # 由左端点和长度推出右端点 j
                left = dp[i + 1][j] + a[i] * mult     # 本轮先取左端点 a[i] 时的得分
                right = dp[i][j - 1] + a[j] * mult    # 本轮先取右端点 a[j] 时的得分
                dp[i][j] = max(left, right)           # 两种取法取较大值作为该区间的最优解

        total += dp[1][m]                             # 把当前行整个区间的最优得分累加到总分

    print(total)                                      # 输出 m 轮取完后能得到的最大总得分

main()                                                # 调用主函数，开始执行程序
