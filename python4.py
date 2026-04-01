# Dictionary and sets
# dictonary ke form me save karne k liye curly bracket ka use karte hai
# they are unordered , mutable(changeable) and dont allow dublicate keys

info = {
    "name" : "apna college" , # ye string hai 
    "subjects" : ["python" , "java"] , # ye list hai kyuki big bracket laga hai 
    "topics" : ("dict" , " sets") , # ye touple hai kyuki small bracket laga hai
    "age" : 12, 
    "is_adult" : False,
    "marks" : 55.5
}
print(info) 
print(type(info))
 # dictonary me kisi ek word k bare me janna ho to 
print(info["name"])
print(info["topics"])
   
# dictonary mutable hota hai 
info["name"] = "manish"
print(info)
# ham isme new value v add kar sakte hai
info["surname"] = "kumar"
print(info)

# ham empty dictoonary v bana sakte hai 
null_dict = {}
# or baad me koi value vv add kar sakte hai 
null_dict["name"] = "apna college"
print(null_dict)

# NESTED DICTONARY
# dictonay ke andar ek or dicttonay banane ka process ko nested dictonary kahte hai

student = {
    "name" : "manish",
    "subject" : {
        "phy" : 98,
        "chem" : 97,
        "math" : 96,
    }
}
print(student)
#student dictonary k andar sirf subject ko v prit kara sakkte hai 
print(student["subject"])
#kisi ek subject ke marks ko v print kara sakte hai
print(student["subject"]["chem"])

#DICTONARY METHODS
 # myDict.keys() --> return all keys
print(student.keys())

# total no. of keys kaise pata kare
print(len(student))

# myDict.values() ---> return all values
print(student.values()) 
print(list(student.values())) # ye dictonary ke andar list store hai
# ham list k andar dictonary or deictonary k andr list store kar sakte hai

# myDict.items() ---> returns all ( key and val ) pairs as touples
print(student.items())
#ye sabse acha tarika hai apne pure dictonary ko dekhne ka 

# myDict.get("Key") ---> return the key accordng to value
#      print(student("name2")) #error
 #     print(student.get("name"))      # no error  (answer - none) 
# hame aisa code run karna chahiyee jo error na de

# myDict.update(new dict) --> insert the specified item to dictonary
# ye sayad mera kisi kam ka nhi hai

# SETS IN PYTHON
# sets is the collection of the unordered items
# each element in the set must be unique and immutable
 
collection = {1 , 2, 3, 4, "hello" , " world"} # sets banane k liye curly bracket lagta hai
print(collection)
print(type(collection))
# ek hi value ko 2 bar store nhi kar ssakte set me 
colection = {1 , 2 , 2 , 2 , "hello", "world" , "world"} 
print(colection) # python ignored the double values
print(len(colection)) # length v doublicate items ko ignored kar detaaa ha
# empty set 
new = set() # empty set 
print(type(new))

#SETS METODS
# set.add (el) ---> adds an element
# set.remove( el) ---> remove the element
# set.clear() --> empties the set
# set.pop () --> removes a random value
# set.union(set2) --> combines both set values and returns new
# set.intersection(set2) # combines common values and return new 

newset = set()
newset.add(1)
newset.add(2)
newset.add(2)
newset.add(3)

print(newset)
newset.remove(3)
print(newset)

set1 = {1,2,3}
set2 = {2,3,4}
print(set1.union(set2))
print(set1.intersection(set2))
 

 
 # COMPLETE CHAPTER 4
  


 