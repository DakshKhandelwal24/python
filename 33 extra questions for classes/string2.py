# Question 5

# n = int(input("enter a number then name of the country: "))
# for i in range(n):
#     country = input().strip()
#     if country == "India":
#         print(i + 1)
        

# question 1

# s=input("""Enter string:""")
# W=[]
# I=[]
# S=[]
# H=[]
# make=0

# for i in s:
#     if i=="w":
#         W.append(i)

#     if i=="i":
#         I.append(i)

#     if i=="s":
#             S.append(i)

#     if i=="h":
#             H.append(i)


# for a in range(len(W)):
#     for b in range(len(I)):
#           for c in range(len(S)):
#                 for d in range(len(H)):
#                     if a==b==c==d:
#                           make+=1

      
# print(make)


# Question 2
# s = input("enter a string").lower().strip()

# a = "abcdefghijklmnopqrstuvwxyz"
# total = 0

# for i in s:
#     total = total + a.index(i) + 1

# print(total)



# Question 3
string="abcab"
count=0
string = "abcab"

for i in range(len(string)):
    for j in range(i, len(string)):
        print(string[i:j+1])
        
    print()



