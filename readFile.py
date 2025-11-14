file=open('test.txt','r')
#read the whole file
#print(file.read())  
#read n number of lines from the file
#print(file.read(7))

# print(file.readline())  #reads only one line
# print(file.readline())  #reads only one line


#read all the lines using while loop 
# line=file.readline() 
# while line!="":
#     print(line)
#     line=file.readline()  #reads all the lines and puts them in a list


line=file.readlines()   #reads all the lines and puts them in a list
for l in line:
    print(l)


file.close()