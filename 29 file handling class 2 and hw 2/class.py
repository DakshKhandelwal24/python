# file = open("practise.txt", "r", encoding="utf-8")
# print(repr(file.readline()))
# print(repr(file.readline()))
# print(repr(file.readline()))
# print(repr(file.readline()))
# file.close()

# file = open("data.txt", "r", encoding="utf-8")
# total = 0
# count = 0
# for line in file:
#     text = line.strip()
#     if text != "":
#         marks = int(text)
#         total += marks
#         count += 1
# file.close()
# print("Total:", total)
# if count > 0:
#     print("Average:", total / count)
# else:
#     print("No marks available")
# with open("data.txt", "w", encoding="utf-8") as file:
#     total=0
#     for i in file.readline():
#         for ch in i:
# num = int(input("Enter a number: "))

# if num <= 1:
#     print(num, "is not a prime number")
# else:
#     is_prime = True
#     # Check divisors from 2 up to the square root of num
#     for i in range(2, int(num ** 0.5) + 1):
#         if num % i == 0:
#             is_prime = False
#             break  # Stop checking once a factor is found

#     if is_prime:
#         print(num, "is a prime number")
#     else:
#         print(num, "is not a prime number")
# import json

# with open('student.json', 'r', encoding='utf-8') as file:
#     student = json.load(file)

# print(student['name'])
# print(student['marks'])
# print(student['passed'])
# print(student['remark'])

# with open('story.txt', 'r', encoding='utf-8') as file:
#     lines = file.readlines()
#     print(len(lines))

# import csv
# with open('students.csv',"r",encoding="utf-8",) as file:
#     reader=csv.reader(file)
#     for i in reader:
#         print(i)



# SYNATX FOR jSON
# json.dump(data,file,indent=4,ensure_ascii=false)


# import json,csv
# with open("data.csv","r",encoding="utf-8")as file:
#     data=json.load(file)
#     all_rows=[]
#     all_rows.append(data[0].keys())
#     for j in data:
#         all_rows.append(j.value())

# with open("output.csv","w",encoding="utf-8")as file:
#     write=csv.writer(file)
#     write.writerows(all_rows)        


                                                                                                     