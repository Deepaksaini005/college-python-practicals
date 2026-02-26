#this is for file open , read and close the third.txt file and count the lines inside the file
file = open("third.txt","r")
content = file.read()
#count the lines in the file and print the tootal lines in the file
lines = content.split("\n")
print("Total lines in the file :",len(lines))
print(content)
file.close()
