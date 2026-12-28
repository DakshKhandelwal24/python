
A=[85,92,78,85,92,70,85]
highest_score=A[0]
count = 0
for score in A:
    if score > highest_score:
        highest_score = score


for score in A:
    if score == highest_score:
        count += 1

print("The highest score is:", highest_score)
print("The number of students with the highest score is:", count)