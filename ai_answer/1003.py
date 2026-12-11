import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])

    idx = 1
    rects = []
    for _ in range(n):
        a, b, g, k = map(int, data[idx:idx + 4])
        idx += 4
        rects.append((a, b, g, k))

    x, y = map(int, data[idx:idx + 2])

    # 倒序：从最上面一张开始"掀"，第一个盖住查询点的就是答案
    for i in range(n - 1, -1, -1):
        a, b, g, k = rects[i]
        if a <= x <= a + g and b <= y <= b + k:   # 边界也算覆盖
            print(i + 1)
            return

    print(-1)

main()