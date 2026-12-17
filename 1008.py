def main():
    data = (1, 2, 3, 4, 5, 6, 7, 8, 9)

    for i in data:
        for j in data:
            if j == i:
                continue
            for k in data:
                if k == i or k == j:
                    continue
                number = i * 100 + j * 10 + k
                if number * 3 > 999:
                    continue
                digits = str(number) + str(number * 2) + str(number * 3)  # 拼出九个数字
                if len(set(digits)) == 9 and '0' not in digits:             # 恰好 1~9 各一次
                    print(number, number * 2, number * 3)
main()