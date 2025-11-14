#read the file and store all the lines in a list
#reverse the list
#write the reversed list to the file
with open('test.txt','r') as file:
    content=file.readlines()

    content.reverse()
    # alternatively you can use
    #reversed(content)

    with open('test.txt','w') as file:
        # for line in reversed(content):
        for line in content:
            file.write(line)