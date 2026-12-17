"""洛谷 P1007 独木桥 —— 相遇掉头 = 互相穿过

思路：
- 所有士兵速度都是 1。两个士兵相遇后各自掉头，等价于两人"直接穿过对方"继续走，
  只是两人身份互换了；任意时刻桥上"有人的位置集合"完全一样，所以全体撤离的时间也不变。
- 于是每个士兵的轨迹可以看成：径直走到某一端。
  在坐标 x 的士兵：向左走到 0 要 x 秒；向右走到 L+1 要 L+1-x 秒。
- 全体撤离时间 = 每个士兵离桥时间的最大值。
  最小时间：每个士兵都选较近的一端 → max(min(x, L+1-x))；
  最大时间：每个士兵都选较远的一端 → max(max(x, L+1-x))。
"""

import sys


def main():
    data = sys.stdin.buffer.read().split()  # 读入全部数据，自动忽略换行
    L = int(data[0])  # 独木桥长度
    n = int(data[1])  # 士兵数目
    pos = [int(x) for x in data[2:2 + n]]  # 每个士兵的初始坐标

    if n == 0:  # 没有士兵，撤离时间就是 0
        print(0, 0)
        return

    t_min = 0  # 全体撤离的最小时间
    t_max = 0  # 全体撤离的最大时间
    for x in pos:  # 逐个士兵考虑
        left = x  # 向左走要 x 秒到达 0 号位置（离开桥）
        right = L + 1 - x  # 向右走要 L+1-x 秒到达 L+1 号位置（离开桥）
        t_min = max(t_min, min(left, right))  # 最小时间：每人选近的一端，取最慢者
        t_max = max(t_max, max(left, right))  # 最大时间：每人选远的一端，取最慢者

    print(t_min, t_max)  # 输出两个答案，空格分隔


main()
