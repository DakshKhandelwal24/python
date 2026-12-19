# QUESTION 1
# with open("student.txt","w",encoding="utf-8")as file:
#     file.write("rahul")

# Question 2
# with open("message.txt","r",encoding="utf-8")as file:
#     print(file.read())

# Question 3
# with open("subjects.txt","r",encoding="utf-8")as file:
#     print(file.readline(),end="")
#     print(file.readline(),end="")

# Question 4
# with open("colors.txt","r",encoding="utf-8")as file:
#     print(file.readlines())

# Question 5
# with open("students.txt","a",encoding="utf-8")as file:
#     file.write("Amit")

# Question 6
# count = 0
# with open("notes.txt","r",encoding="utf-8")as file:
#     for i in file:
#         count += 1
# print(f"total number of lines is - {count}")

# Question 7
# with open("story.txt","r",encoding="utf-8")as file:
#     text=file.read()
#     word=text.split()
#     print(len(word))

# Question 8
# total=int(0)
# total3=int(0)
# with open("marks.txt","r",encoding="utf-8")as file:
#     for i in file:
#         total=(total) +int(i)
#     print(f"total marks is {(total)}")
#     text=file.read()
#     word=text.split()
#     print(text)

#     if len(word) != 0:
#         (total3)=int(total3+1)
#     else:
#         total3==total3    
#         print(f"average is {total/total3}")



# total = 0
# total3 = 0

# with open("marks.txt", "r", encoding="utf-8") as file:
#     for i in file:
#         i = i.strip()

#         if i != "":
#             total = total + int(i)
#             total3 = total3 + 1

# if total3 != 0:
#     print(f"Total: {total}")
#     print(f"Average: {total / total3}")
# else:
#     print("No marks available")
