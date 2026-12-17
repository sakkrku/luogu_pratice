import sys

def main():         #传纸条
    
    data = sys.stdin.buffer.read().split()      
    n = int(data[0])    #n行
    m = int(data[1])    #m列

    idx = 2
    class_number = [[0] * (m+1) for _ in range(n+1)]    #创建一个二维数组，存放好心度
    for i in range(1, n+1):
        for j in range(1, m+1):
            if j == 1 and i == 1:    #第一行第一列的好心度为0
                idx += 1    #计数
                continue

            if j == m and i == n:    #最后一行最后一列的好心度为0
                idx += 1    #计数
                continue

            class_number[i][j] = int(data[idx])    #将好心度存入二维数组中
            idx += 1    #计数

    fm = [[[0] * (m+1) for _ in range(n+1)] for _ in range(n + m + 1)]  #创建一个三维数组
    fm[2][1][1] = class_number[1][1]    #第一步两个人都在(1,1)，只算一次好感度
    for k in range(2 , n + m + 1):   #k表示步数
        lo = max(1, k - m)  # 由 j = k-i 在 1..m 推出 i 的下界
        hi = min(n, k - 1)  # 由 j >= 1

        for i1 in range(lo, hi + 1):
            j1 = k - i1
            for i2 in range(lo , hi + 1):
                j2 = k - i2
                best = max(
                    fm[k - 1][i1][i2],  # 甲从左来、乙从左来（两人都向右走）
                    fm[k - 1][i1 - 1][i2],  # 甲从上来、乙从左来（甲向下走）
                    fm[k - 1][i1][i2 - 1],  # 甲从左来、乙从上来（乙向下走）
                    fm[k - 1][i1 - 1][i2 - 1],  # 两人都从上来（两人都向下走）
                )  # 四种来源取最大
                if i1 == i2:  # 两人落在同一格
                    best += class_number[i1][j1]  # 同一格只加一次好感度
                else:  # 两人在不同格
                    best += class_number[i1][j1] + class_number[i2][j2]  # 两格好感度都加上
                fm[k][i1][i2] = best  # 记录该状态的最优解
    print(fm[n+m][n][m])
 
main()