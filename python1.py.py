name = "manish"
age = 12
value =2.0
print(type(name))
print(type(age))
print(type(value))

old = False 
a = None
print(type(old))
print(type(a))

a= 2
b=3
sum = a+b
diff = b-a
print (sum)
print (diff)

#comment
"""comment"""
# comment print nhi hota hai

# arithmetic operators
a = 5
b= 2
print (a+b) #add
print (a-b) # subtract
print (a*b)# multiply
print (a/b) # divide
print (a**b) # double star matlb ( a ka power b ) {a^b}
print (a%b) #( %percetant ka sign ko modulo kahte hai) {ye remainder batata hai}

#relational operators
# relational operators true ya false me jabbab deta hai bass
a = 20
b = 50
print (a==b) #equal too puchne k liye double equal too (==) ka use karna hota hai
print (a!=b) # (!=) ye not equal too ka sign hai
print (a>=b)
print (a>b) # (>=) (>) ye dono grater then ka sign hai 
print (a<=b)
print (a<b) # (<=) (<) ye dono less then ka sign hai

#assigment operators
# arithmetic operator me jo jo sign use hota hai usko assignment operator kahte ha

# shortcut 
num = 10
num = num + 10
num = 20
num += 10 #( += ka use karte hai to num ka value me likha gya value add ho jata hai)
num *= 10 # ( *= is sign ka upyog karne se num ka value me 10 multiply ho jayga
num -= 10 #(-= is sign ka use se num ka value me likha gya value subtract ho jayga )
num /= 10 #( /= iska use se num ka value se likha gya value divide ho jayga )
num %= 10 # remainder show 
num **= 10  # power matlb square
print (num)

# logical operator
#logical operator bollen value ka upar kam karta hai
#logical operator me ( not , and , or ) hota ha bass
# 1. Not ka use karne se opposite value milta hai
# EXAMPLE
a = 10 
b = 20
# a smaller hai b se lekin logical operater ka use kare se opposite value milega
print (not (a>b)) # ANSWER ( True )

# 2. and operator 2 do value ke upar kam karta hai
# and operator ka value true tabhi aayga jab dono value ka answer true hoga 
#EXAMPLE
value1 = True
value2 = True
print ("and " , (value1 and value2))

# 3. or operator v do value par kam karta hai
# or operator me donome se koi v value true hoga to true show karega
# aur agar dono value false hoga tabhi false show karega
#EXAMPLE
value1 = False
value2 = True
print ("or ", value1 or value2)

#NOTE :- and operator me koi v value false hoga to answer false show hoga
# true answer lane k liye dono value ko true hona parega
#NOTE :- or operator me koi v value true hoga to answer true show hoga 
# false answeer lane k liye dono value ko false hona parega

# TYPE CONVERSION 
a = 2 # integer
b = 2.5 #float
# python apne aap integer ko float me change kake add kar dega 
print (a+b) # answer 4.5

# string ke sath integer ya float add nhi kar sakte 
# string ko integer ya float ke sath add karrne k liye type casting karna hoga 

#TYPE CASTING 
a = int("2") # yaha string ko integer me change kiya gya ha 
b = 2.5 
print (a+b) # ANSWER 4.5
print (type(a))  # integer

# INPUT IN PYTHON 
# input statement is used to accept values (using keyboard) from user

name = input("enter name:")
print ("welcome", name)
age = input("enter your age:")
print ("welcpme", age)
#user se liya gya value string hota hai agarr usko integer me change karna hai to type casting ka use karte ha
print(type(age) , age ) #string 
# cahnge string into integer
age = int(input("age "))
print(type(age),age) # ab ye integer ho gya type casting se

#COMPLETE CHAPTER 1




