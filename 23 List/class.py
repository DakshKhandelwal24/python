# numbers = [10, 20, 30]

# numbers.append(40)

# print(numbers)

# fruits= ["apple","banana","grape","orange"]
# print(fruits[1])


# numbers= [10,20]
# numbers.append([3,4])
# print(numbers)



# numbers = [10, 20]

# numbers.extend([30, 40])

# print(numbers)


# numbers=[10,20,30,40]
# numbers.remove(20)
# print(numbers)

# numbers=[10,20,30,40]
# least_value= numbers.pop()
# print(least_value)
# print(numbers)

# remove_value=numbers.pop(1)
# print(remove_value)
# print(numbers)

# number=[10,45,5,63]
# number.sort()
# print(number)
# number.reverse()
# print(number)
# print(number.count(0))


def mystery(n):
    if n <= 1:
        return n

    return mystery(n - 1) + mystery(n - 2)