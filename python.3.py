#LISTS IN PYTHON 
# ye value ko store karta hai
marks = [21 , 22 , 25 , 30 , 29]
print(marks)
print(type(marks))
print(len(marks))
print(marks[0])
print(marks[1])

# ek list me mutiple data store kaise kare
student = ["mantu" , 12 , "dhanbad"]
print(student)

# string or list same nhi hota hai
#STRING = immutable hota hai ( immutable matlb jo change nhi hota hai)
# LIST = mutable hota hai (mutable matlb jo change hota hai)

# string change nhi hota hai
# list me changing hota hai

student = ["karan", 95.4 , "delhi"]
print(student[0])
student[0] = "arjun"
print(student)

# LIST SLICING ---> similar to string slicing
# list_name[starting_idx : ending_edx]  #ending idx is not included

marks = [87 , 64 , 33 , 41 , 55]
print(marks[1:4])
print(marks[1:])
print(marks[ :3])
print(marks[-3:-1])

#LIST METHODS
# list me big bracket use hota hai 
list = [6 , 3 , 4]
list.append(5)  # add one elementat the end  [2,3,4,5]
print(list)

list= [4,3,6]
list.sort() #short in ascending order [3,4,6] 
print(list)
list = ["mango" , "apple" , "bananna" ]  # jo alphabet pahle aata hai wo pahle likhayga
list.sort()
print(list)

list = [3,2,4]
list.sort(reverse = True)  # sort in decending order [2,3,4]
print(list)
list = ["mango" , "apple" , "bananna" ] # alphabet decending order
list.sort(reverse = True)
print(list) 

list = [2,1,3]
list.reverse()  #reverse kar deta hai list ko
print(list)
list = ["a","b","c","d"]
list.reverse()
print(list)

list = [2 , 1 , 3]
# list.insert(idx, el)---> endex ya element ko bich me insert karte hai 
list.insert (1,5)
print(list)  #answer (2,5,1,3)

list = [2,1,3,1]
list.remove(1) #remove first occurrence element
print(list) # answer (2,3,1)
list.pop(2) # ye jo 2 hai wo list no. hai
print(list) #answer (2,3,1)

# TUPLES IN PYHTON
# tuple are similar to the list but it is immutable
#list me big brecked use hota hai tuple me small bracket
num = (2,3,4,5)
print(type(num)) #answer tuple
#tuples ke last me comma , lagaya jata hai small bracked v () print karane k liye
print(num[1:3])
 
# tuple methods
tup=(1,2,3,4)
print (tup.index(3)) # return index of first occurrence
#answer me index no. aayga

tup= (1,2,3,4,2)
print(tup.count(2))
print(tup.count(3))


#COMPLETE CHAPTER 3