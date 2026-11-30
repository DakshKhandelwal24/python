# square=lambda number: number * number
# print(square(5))
# greater= lambda a,b:a if a>b else b
# print(greater(20,10))
# check_num= lambda a: "possitive"if a >0 else "negative" if a<0 else "negative"
# print(check_num(56))
# check_marks= lambda a: "a grade"if a>90 else"fail" if a>75&a<35 else"grade B"
# print(check_marks(95))                    
# check_num=lambda a :"even"if a%2==0 else"odd"
# print(check_num(56))
# words = ["apple", "kiwi", "banana", "fig"]

# result = sorted(
#     words,
#     key=lambda word: len(word),
#     reverse=True
# )

# print(result)

# words=["apple","kiwi","banana","fig"]
# result=sorted(words,key=lambda words:len(words))
# print(result)

words = ["apple", "kiwi", "banana", "fig"]

result = sorted(
    words,
    key=lambda word: len(word),
    reverse=True
)

print(result)
