word=input ("enter the word you like to skip")
file=open("another file.txt","r")
for line in file :
    if line.startswith(word):
        print("skip",line.strip())
    else :
        print("keep",line.strip())
file.close()
