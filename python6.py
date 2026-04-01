# FUNCTION  
#functiioin defination 
def calc_sum( a , b ):  #parameters 
    sum = (a+b)
    print(sum)

calc_sum(5,10)  # function calls ; arguments 
calc_sum(2,10)

# types of python
# 1) built-in functions (jo function pahle se python me pahle se likha hua hai usko built-in function kahte hai )
# print() , len() , type() , range()

print("apna collage" , end = " ") #sep = " "
print("manish") #end = "\n"

# 2) jo function ham khud liikhte hai use user defined function kahte hai 


# jab ham function me kam kar rhe hai or A ya B ka value nhi likhte hai or error se bacne k liye 
def calc_sum (a , b=1):
     print (a+b)   
calc_sum(1)

# RECURSION 
# when a function call itself repeatedly
def show(n):
     print(n)
show(5)
# recursive function
def show(n): 
     if (n == 0):
          return
     print(n)
     show(n-1)
     print("end") #jitna bar show print hoga utna bar (end ) print hoga
show(5)

# recurance relation
def fact(n):
     if (n == 1 or n == 0):
          return 1 
     return fact(n-1) * n

print(fact(5))




