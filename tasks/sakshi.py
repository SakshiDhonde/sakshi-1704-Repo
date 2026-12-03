num = int(input("Enter a number: "))
total = sum(int(digit) for digit in str(abs(num)))
print("Sum of digits:", total)