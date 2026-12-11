fx = [0, -2, -1, 1, 2, 2, 1, -1, -2]        #马在一开始拦截的点坐标，这是x的
fy = [0, 1, 2, 2, 1, -1, -2, -2, -1]        #这是y的，（0,0）是马的坐标，后面8个是马的拦截点坐标

s = input().split()  #输入的马和终点的坐标
mx, my = int(s[0]), int(s[1])  #马的坐标
tx, ty = int(s[2]), int(s[3])  #终点的坐标

mx = mx + 2     #对坐标加2是为了让坐标从(2,2)开始，方便后续的计算，防止超出范围
my = my + 2
tx = tx + 2
ty = ty + 2
f = [[0 for i in range(tx + 1)] for j in range(ty + 1)]  #创建一个二维数组，存放路径的数量
f[2][2] = 1  #起点的路径数量为1

for i in range(9):  #计算马的拦截点坐标
    fx[i] = mx + fx[i]
    fy[i] = my + fy[i]

for i in range(3, tx + 1):
    for j in range(3, ty + 1):
        if (i, j) in set(zip(fx, fy)):  #如果路径在马的拦截点坐标中
            continue
        f[i][j] = f[i - 1][j] + f[i][j - 1]

print(f[tx][ty])  #输出路径数量