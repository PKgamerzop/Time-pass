num = int(input("Enter the number: "))

if num <= 1:
    print(f"{num} is not a Perfect number")
else:
    divisor_sum = 1
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            divisor_sum += i
            if i != num // i:
                divisor_sum += num //i

    if divisor_sum == num:
        print(f"{num} is a Perfect number")
    else:
        print(f"{num} is not a Perfect number")
