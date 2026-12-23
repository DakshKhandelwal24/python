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
  


# Question 9
# with open("source.txt","r",encoding="utf-8")as file:
#     data=file.read()

# with open("destination.txt","r",encoding="utf-8")as file2:
#     file2.write(content)

# Question 10        
# with open("marks.txt","r",encoding="utf-8")as file:
#     print(file.read())

# Question 11

# with open("number.txt","r",encoding="utf-8")as file:
#     numbers=file.readline()
# with open("even.txt","w",encoding="utf-8")as file:
#     for i in range:
#         if i.strip() != "":
#             numbers=int(i)
#             if i%2==0:
#                 even.   


# with open("numbers.txt", "r", encoding="utf-8") as file11:
#     numbers = file11.readlines()

# with open("even.txt", "w", encoding="utf-8") as even_file:
#     with open("odd.txt", "w", encoding="utf-8") as odd_file:
#         for line in numbers:
#             if line.strip() != "":
#                 number = int(line)
#                 if number % 2 == 0:
#                     even_file.write(str(number) + "\n")
#                 else:
#                     odd_file.write(str(number) + "\n")

# question number 11 wapis se kar na h 

# Question 12
with open("raw.txt","r",encoding="utf-8")as file:
    data =(file.readlines())
    with open("clean.txt","w",encoding="utf-8")as file2:
        for i in data:
            if i.strip() != "":
                file2.write(i)
