# FILE I/O
# python can be used to perform operation on a file , (read and erite data)

f = open("sample.txt", "w")


# types of all files
# text file :- .txt ,.docx , .log , etc.
#binary files :- .mp4 , .mov , .png , .jpeg etc.

f = open("sample.txt" , "r")
data = f.read()
print(data)
print(type(data))
# file oopen karne k bad close v karna rahta hai
f.close()

# kuch character read karne k liye = f.read(15)
# line by line read karne k liye = f.readline()
# (reads a file one line at a time)

# line 1 read karne k liye 
# line 1 = f.readline()
# print(line1)

# line 2 read karne k liye 
# line2 = f.readline()
# print(line2)

# agr ham phle hi pura data read kar liye hai to readline me blank print hoga 

# writing to a file

f = open("sample.txt", "w")
f.write("i want to learn python") # over weite the file 

f= open("sample.txt" , "a")
f.write("this is a new line") # add at the end 

#character                MEANING

# r = open for reading (default)
# w = open for writing , truncating the file first 
# x = create new file and open it for writing
# a = open for writing , appending to the end of the file if it exists
# b = binary mode 
# t = text mode (default)
# + = open a disk file for updating (reading and writing)

# WITH SYNTAX
with open("demo.txt" , "a") as f:
    data = f.read()
    print(data)

#  DELETING A FILE 
# using the os module
# Module ( like a code library) is a file written by another programmer that generally has a finctions we can use

import os 


os.remove("sample.txt") # (file name)

# COMPLETE