s = input()

result = ""
num = ""
letter = ""

for ch in s:
    if ch.isalpha():
        if letter:
            result += letter * int(num)

        letter = ch
        num = ""

    else:
        num += ch

result += letter * int(num)

print(result)