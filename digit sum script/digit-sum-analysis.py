n = 1
my_list = []

for i in range(2026):
    num_digits = len(str(abs(n)))

    if num_digits == 1:
        sum_digits = n
        my_list.append(sum_digits)
        print(f"The sum of the digits is {sum_digits}.")

    elif num_digits == 2:
        tens = n // 10
        ones = n % 10
        sum_digits = tens + ones
        my_list.append(sum_digits)
        print(f"The sum of the digits is {sum_digits}.")

    elif num_digits == 3:
        hundreds = n // 100
        tens = (n // 10) % 10
        ones = n % 10
        sum_digits = hundreds + tens + ones
        my_list.append(sum_digits)
        print(f"The sum of the digits is {sum_digits}.")

    elif num_digits == 4:
        thousands = n // 1000
        hundreds = (n // 100) % 10
        tens = (n // 10) % 10
        ones = n % 10
        sum_digits = thousands + hundreds + tens + ones
        my_list.append(sum_digits)
        print(f"The sum of the digits is {sum_digits}.")

    n += 1

print("Total unique colors:", len(set(my_list)))
