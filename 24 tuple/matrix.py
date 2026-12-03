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