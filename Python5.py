   #LOOPS IN PYTHON 
# loops are used to repeat instruction
# 1) while loop

count = 1 
while count <= 5 :
    print("hello")
    count += 1

i = 1 
while i <= 100:
     print("manish" , i)
     i += 1

# i want print no. froom 1 to 50
i = 2
while i <= 50:
    print(i)
    i+=1

# print no. from 5 to 1
i = 5
while i >= 0:
    print(i)
    i -= 1 
 
# print the multiplication table of a no. n
i = 1
while i <= 10:
    print(3*i)
    i += 1
 
# BREAK AND CONTINUE
i = 1 
while i <= 5:
    print(i)
    if(i == 4):
        break
    i += 1

i = 0
while i <= 5:
    if(i == 3):
        i += 1
        continue  #continue matlb skip karrna
    print(i)
    i += 1

# loops are used for sequential traversal. for traversiing list , string , tuples etc.
list = [1,2,3,4,5]
for val in list:
    print(list)

veg = [ "potato" , "tomato" , " onion"]
for val in veg:
    print(veg)


str = "apnacolllege"
for char in str:
    print(char)

else: 
    print("end")

# range()
seq = range(5)
for i in seq:
    print(i)

# range ( start ? , stop , step ? )
for i in  range (10): # range (stop)
    print(i)

for i in range (2 , 10): #range ( start , stop)
    print(i)

for i in range(2 , 10 , 2): # range ( start , stop , step size) step size matlb utna no. badha kar print hoga
    print(i)

# pass statement
# pass is a null statement thhat does nothing. it is used as a placeholder for future code.
for i in range (5):
    pass
print("some other work")


