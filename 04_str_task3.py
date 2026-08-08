# Find the frequency from the particullar string 
email=input("Enetr the email = ")
term=input('The the character which is  you looking for ')

counter=0

for i in email:
  if  i==term:
    counter+=1

print("Frequency = " , counter)


