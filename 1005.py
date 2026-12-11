import sys

def main():
    # 读取输入数据
    data = sys.stdin.buffer.read().split()      #区域内的所有数据
    n = int(data[0])    #行数    
    m = int(data[1])    #列数
    fm = [[0] * m for _ in range(n+1)]    #创建一个二维数组

    idx = 2
    for i in range(1, n+2): 
        for j in range(0, m+1):
            fm [i][j] = int(data[idx])    #将方格内的数字存入二维数组中
            idx += 1    #每行有m个数字

    d = 0
    if m % 2 == 0:
        for j in range(1 , (m//2) + 1):
            for i in range(1, n+2):
                a = fm[i][j]
                b = fm[i][-j]
                if a > b:
                    c = b*(2**j)
                else:
                    c = a*(2**j)
                d += c
    else:
        for j in range(1 , (m//2)+2):
            for i in range(1, n+2):
                if j == (m//2)+1:
                    a = fm[i][j]
                    c = a*(2**j)
                    d += c
                    continue

                a = fm[i][j]
                b = fm[i][-j]
                if a > b:
                    c = b*(2**j)
                else:
                    c = a*(2**j)
                d += c
    print(d)

main()