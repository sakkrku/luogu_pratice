import sys 

def main():        #独木桥
    data = sys.stdin.buffer.read().split()
    L = int(data[0])    #独木桥长度
    N = int(data[1])    #人数
    max_distance = 0    #最大距离
    min_distance = 0    #最小距离

    location = [0] * (N+1)    #创建一个一维数组，存放每个人的位置
    for i in range(1, N + 1):
        location[i] = int(data[i + 1])

    if N == 0:  # 没有士兵，撤离时间就是 0
        print(0, 0)
        return


    for i in range(1, N+1):  
        l = L + 1
        k = location[i]
        left = k    #计算每个人到独木桥左端的距离
        right = abs(k - l)   #计算每个人到独木桥右端的距离
        if max(left, right) > max_distance:    #如果最大距离大于当前最大距离，则更新最大距离
            max_distance = max(left, right)    #更新最大距离
        if min(left, right) > min_distance:    #如果最小距离大于当前最小距离，则更新最小距离
            min_distance = min(left, right)    #更新最小距离

    print(min_distance, max_distance)    #输出最小距离和最大距离

main()