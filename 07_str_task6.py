s=input("Enetr a string ")
l=[]
temp=''
for i in s:

   if i != ' ':
      temp=temp+i
   else:
      l.append(temp)
      temp = ''

print(l)
      
