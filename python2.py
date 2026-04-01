str1 = 'this is a string' #type 1
str2 = "this is a string" #type 2 
str3 = ''' this is a string''' #type 3 

print(type("str1"))
# " this is my book's " (# comma is important )

str = "this is a string . \n we creating python"
print(str)
# ek sentence ko do line me likhne k liye ( \n ) ka upyog karenge
str = "this is a string . \t we creating python"
print(str)
#bich me thora jada jagah chhorne k liye (\t) ka paryog karenge jisko tab kahte hai

 #BASIC STRINGS
 # CONCATENATION OPERATION
str1 = "mantu"
str2 = "kumari"
print (str1+str2) # type 1
final_str =(str1+str2) #type 2

#LENGTH OF Str
len1 = len(str1) 
print(len1) #type 1
print(len(str2)) #type 2 
final_str = str1 + " " + str2
print(len(final_str)) #type3

#INDEXING ---> position 
string1 =("mantu _ lal")
ch  = string1[0]  # ch matlab character
print(ch)

#SLICING ---> case 1 positive
#str [starting_idx : ending idx ] #ending idx is not included
str = "nayan class "
print (str[1:6]) #type 1
print(str[6:len(str)])# type 2
print (str[ :7]) #suru me kuch nhi likhne ka matlb 0 se start hoga
print  (str[2: ]) #last me kuch nhi likhne ka matlab last tak slicing hoga 
#SLICING ----> case 2 negitive
str  =  "mango"
print(str[-5:-3])

#STRING FUNCTIONS 
# 1st type str.endswith
str= "I am studing python from apnacollege"
print(str.endswith("ge")) #true [(str.endswith boolen value ko battaa hai )]
print(str.endswith("app")) #false [(str.endswith boolen value ko battaa hai )]

#2nd type str.capitalize
str = "i am studing python from apnacollege" 
print(str.capitalize()) #first letter ko bara karta ha bas ek bar
print(str) # dubara print karne par jaisa pahle tha waise hi kar deta hai 

# i ko hamesa ka liye bara karne k liye = ka upyog karte hai 
str = str.capitalize()
print(str )

#3rd type  str.replaced
# replace function ka kam hai ki old value ko new value k sath replace kar deta hai
str = "i am studing python from apnacollege"
print(str.replace("o" , "a"))
print(str.replace("o", "n"))
print(str.replace("python", "javascript"))

#4th type str.find 
# find function ka kam hai khojna
str= "i am studing python from apna college"
print(str.find("from"))  #answer me position pata chalega
print(str.find("m"))
print(str.find("Q")) #koi aisa find karenge jo hai hi nhi to answer -1 aayga

#5th type str.count 
#koi v word ya alphabet kitna bar likha gya hai usko pata karne k liye str.count use hota hai
str = "i am using python from phone"
print(str.count("p"))

# COMPLETE STRING

#CONDITIONAL STATEMENTS
# SYNTAX ---> Likhne ka sahi tarika ko syntax kahte hai
# if , elif , else --> ye tino conditional statement hota ha
age = 21
if(age>=18): # agar if wala condition sahi hai to print hoga warna nahi hoga print
    print("can vote ")
    print("can drive")

num = 4
if(num>2): #if condition sirf check karta hai true hai ya false
    print("grater then 2")
elif(num>3): # elif ka paryog tab karte hai jab if statement true nhi hota hai
    print("grater then 3") #agar pahla statement true ho gya to dusra statement print nhi hoga

light = "green" 
if(light == "red"): # agar if condition sahi nhi hoga tab hi elif condition work karega
    print("stop")
elif(light == "green"): #agar dusra condition sahi hojayga to uske baad koi v condition check nhi hoga
    print("go")
elif(light == "yellow"): #second condition sahi hai isliye ye check nhi hoga
    print("wait")
# agar har bar if rahta to har bar check hota 
# or agar elif ka upyog hua hai to jaha true hoga wahi tak check hoga

# else ka paryog sirf ek bar hota hai jab if or elif ka sara condition false hota hai
light = "pink"
if(light == "red"):
    print("stop")
elif(light == "green"):
    print("go")
elif(light == "yellow"):
    print("wait")

else:print("light is broken")

age = 14
if(age>= 18):
    print("can vote")
else: print("can not vote")
# if ya elif k niche jo 4tab space hota hai use indentation kahte hai 
# indentation matlb properspacing

#COMPLETE CHAPTER 2