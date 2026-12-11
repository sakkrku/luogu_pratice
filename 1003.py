n = input().split()  #输入地毯的数量和地毯的坐标，和地毯x轴长度和y轴长度，以及终点的坐标

f = [[0 for i in range(20)] for j in range(20)]  #创建一个二维数组，存放地毯坐标

for i in range(int(n[0])):
    x, y, a, b = int(n[i][0]), int(n[i][1]), int(n[i][2]), int(n[i][3])
    for j in range(x, x + a):
        for k in range(y, y + b):
            f[k][j] = n  #将最上层的地毯编号存入二维数组中

gx, gy = int(n[-1][0]), int(n[-1][1])  #终点的坐标

print(f[gy][gx])  #输出终点的地毯编号
