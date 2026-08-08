s = input("Enetr a string = ")
char = input('Enetr a character which you would like to remove ')

count=''

for i in s:
    if i!=char:
        count+=i
print(count)