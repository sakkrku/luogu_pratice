import sys

def main():         #方格取数

    data = sys.stdin.buffer.read().split()      #区域内的所有数据
    n = int(data[0])    #nxn的方格
    fm = [[0] * (n+1) for _ in range(n+1)]    #创建一个二维数组，存放方格内的数字
    f = [[0] * (n+1) for _ in range(n+1)]    #创建一个二维数组，存放每个方格的数字和

    idx = 1
    for i in range(1, n+1):
        for j in range(1, n+1):
            if i == int(data[1]) and j == int(data[2]): #在指定的坐标位置存入数字
                fm[i][j] = int(data[idx+2])    #将方格内的数字存入二维数组中
                idx += 3    #一行有三个数字，前两个是坐标，第三个是数字

    for i in range(1, n+1):
        for j in range(1, n+1):
            a = fm[i][j-1] + fm[i][j]   
            b = fm[i-1][j] + fm[i][j]
            if a > b:
                f[i][j] = a
            else:
                f[i][j] = b
#我现在不知道如果a=b的情况该如何处理