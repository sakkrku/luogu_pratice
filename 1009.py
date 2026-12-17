def function(n):
    N = 1
    if n == 1:
        return N
    for i in range(1, int(n) + 1 ):
        N *= i
    return N

def main():
    n = input()
    all = 0
    for j in range(1 , int(n) + 1 ):
        number = function(j)
        all += number
    print(all)

main()
