# 洛谷 P1002 过河卒
# 输入：B 点坐标 n m，然后是马的坐标 hx hy
n, m, hx, hy = map(int, input().split())

N, M = n + 2, m + 2          # 整体平移 2 格，避免下标为负
HX, HY = hx + 2, hy + 2

dx = [0, -2, -1, 1, 2, 2, 1, -1, -2]
dy = [0, 1, 2, 2, 1, -1, -2, -2, -1]

# f[x][y]：从 (2,2) 走到 (x,y) 的路径数（第一维是 x）
f = [[0] * (M + 1) for _ in range(N + 1)]
blocked = [[False] * (M + 1) for _ in range(N + 1)]

for k in range(9):                       # 马所在点 + 8 个控制点
    x, y = HX + dx[k], HY + dy[k]
    if 0 <= x <= N and 0 <= y <= M:      # 只标记棋盘内的点
        blocked[x][y] = True

f[2][2] = 1
for i in range(2, N + 1):
    for j in range(2, M + 1):
        if i == 2 and j == 2:            # 起点已经初始化
            continue
        if blocked[i][j]:
            f[i][j] = 0
        else:
            f[i][j] = f[i - 1][j] + f[i][j - 1]

print(f[N][M])