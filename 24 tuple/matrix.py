row=int(input("enter the number of rows"))
column=int(input("enter the number of col :"))
matrix=[]
for i in range(row):
    list=[]
    for j in range(column):
        element=int(input(f"enter the element at {i,j} : "))
        list.append(element)
    matrix.append(list)    




    print(matrix[i], end=" ")


string = input("Enter a string: ")

i = 0
j = len(string) - 1
is_palindrome = True

while i < j:
    if string[i] != string[j]:
        is_palindrome = False
        break

    i += 1
    j -= 1

if is_palindrome:
    print("Palindrome")
else:
    print("Not Palindrome")
