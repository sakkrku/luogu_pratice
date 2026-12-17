"""洛谷 P1009 阶乘之和

题意：计算 S = 1! + 2! + … + n!（1 ≤ n ≤ 50）。
思路：用一个变量维护当前阶乘 fact，每轮乘上 i 就得到 i!，再加进总和；
Python 的整数是任意精度的，n ≤ 50 直接算即可，不需要手写高精度。
"""


def main():  # 主函数
    n = int(input())  # 读入 n
    total = 0  # 累加和，初始为 0
    fact = 1  # 当前阶乘，初始为 1（即 0!）
    for i in range(1, n + 1):  # i 从 1 枚举到 n
        fact *= i  # 上一次的 (i-1)! 乘 i，得到 i!
        total += fact  # 把 i! 累加到总和中
    print(total)  # 输出 1! + 2! + … + n!


main()  # 调用主函数
