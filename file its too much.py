n=int (input("how much characters?"))
file=open("another file.txt","r")
print(file.read(n))
file.close()