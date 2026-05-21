digits = ["Zero", "One", "Two", "Three", "Four",
          "Five", "Six", "Seven", "Eight",
          "Nine", "Ten"]

def say_number(n, digits):
    if n == 0:   # base case
        return
    
    rem = n % 10
    next_digit = n // 10

    say_number(next_digit, digits)   # recursive call

    print(digits[rem], end=" ")   # print while returning

n = int(input())

if n == 0:
    print("Zero")
else:
    say_number(n, digits)