# OOPS 
class Student :  # ye ban gya class
    name = " karan"
    
s1 = Student() # or ye class ka object hai 
print(s1.name)

# ek or example dekhte hai

class Car :           # ye ho gya class 
    color = " blue "
    brand = " mercedes"
    
c1 = Car()      # or ye calss ka object 
print(c1.color)
print(c1.brand)
print(Car)

# __init__() function 
# all classes have a function called __init__() , which is always executed when the classes is being initiated 

class Student :        # class
    name = " karan"
    
# ye jo init function hai use CONSTRUCTOR kahte hai to constructor me hamesa ek argument paas karna hota hai self

    def __init__(self , fullname , marks):      # self , fullname ye sab ham method bana rhe hai
        self.name = fullname  #name naam ka veriable ban gya isme
        self.marks = marks
        
        print(self)
        print("new student adding..")
        
s2 = Student(" raju" , 97)       # object
print(s2.name , s2.marks)

s3 = Student("dhoni" , 88)
print(s3.name , s3.marks)

 # init function apne aap call ho jata hai jab ham class ko call karte ha to
 
print(Student)
print(s2)

# The deta store inside the class and objects is called attributes 

#Ham jab v class or object banayge tab usme init function hoga lekin init function ka self method  dena sarta hai hamesa 

#self ko object ke liye diya jata hai lekin jab ham object banaye hi na example

#staticmethod ko decorator v kahta hai iske alawa or v decorator hote hai lekin ye v ek decorator hai

class hii:
    @staticmethod
    def hello():
        print("hello")
h1= hii()
h1.hello()

