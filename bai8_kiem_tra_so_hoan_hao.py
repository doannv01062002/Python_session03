def is_perfect_number(n):
    if n <= 1:
        return False
    sum_divisors = 0
    for i in range(1, n):
        if n % i == 0:
            sum_divisors += i
    return sum_divisors == n

n = int(input("Nhập vào một số nguyên: "))
if is_perfect_number(n):
    print("True")
else:
    print("False")

