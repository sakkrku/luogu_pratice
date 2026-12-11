import sys

def main():         #传纸条
    
    data = sys.stdin.buffer.read().split()      
    n = int(data[0])    #n行
    m = int(data[1])    #m列

    idx = 2
    class_number = [[0] * m for _ in range(n+1)]    #创建一个二维数组，存放好心度
    for i in range(1, n+1):
        for j in range(1, m+1):
            if j == 1 and i == 1:    #第一行第一列的好心度为0
                class_number[i][j] = 0
                continue

            if j == m and i == n:    #最后一行最后一列的好心度为0
                class_number[i][j] = 0
                continue

            class_number[i][j] = int(data[idx])    #将好心度存入二维数组中
            idx += 1    #计数

    fm = [[[0] * n for _ in range(m+1)] for _ in range(n + m + 1)]  #创建一个三维数组，fm[k][i][j]表示第k步时，传到第i行第j列的好心度
    for k in range(2 , n + m + 1):   #k表示步数
        for i in range(1, n+1):
            for j in range(1, m+1):
                