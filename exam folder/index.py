

a = input("enter a word : " ).lower()
count = 0
alpha=0
for char in a:
    if char in {'a','i',"e","o","u"}:
        count = count + 1
for char in a:
    if char not in {'a','i',"e","o","u"}:
        alpha = alpha + 1   
print("the number of consonent in this word is :",alpha)        
print("the number of vowels in this word is :",count)









