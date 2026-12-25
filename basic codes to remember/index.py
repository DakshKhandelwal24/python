# fibonacci codes
# n = int(input("enter a number"))
# a, b = 0, 1

# for _ in range(n):
#   print(a, end=" ")
#   a, b = b, a + b


# text = input("Enter a word or number: ")

# if text == text[::-1]:
#   print("Palindrome")
# else:
#   print("Not a palindrome")


# def is_palindrome(text):
#   return text == text[::-1]


# word = input("Enter a word or number: ")
# print("Palindrome" if is_palindrome(word) else "Not a palindrome")


# def is_armstrong(num):
#     digits = str(num)
#     power = len(digits)
#     total = sum(int(digit) ** power for digit in digits)
#     return total == num

# # Example usage
# number = int(input("Enter a number: "))
# if is_armstrong(number):
#     print(f"{number} is an Armstrong number.")
# else:
#     print(f"{number} is not an Armstrong number.")


# num = int(input("Enter a number: "))
# factors = 0

# for i in range(1, num + 1):
#     if num % i == 0:
#         factors += 1

# if factors == 2:
#     print(f"{num} is a prime number.")
# else:
#     print(f"{num} is not a prime number.")


# num = int(input("Enter a number: "))

# if num <= 1:
#     print(f"{num} is not a prime number.")
# else:
#     is_prime = True
#     i = 2

#     while i * i <= num:
#         if num % i == 0:
#             is_prime = False
#             break
#         i += 1
        
#     if is_prime:
#         print(f"{num} is a prime number.")
#     else:
#         print(f"{num} is not a prime number.")


# set1 = (1, 2, 3, 4, 5, 6, 7)
# set2 = (8, 9, 10, 11, 12, 13, 14)

# for i in range(len(set1)):
#     print(set1[i] * set2[i])
