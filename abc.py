file =open ("another file.txt","r")
lines=file.readlines()
file.close()
print ("lines are ",lines)
print("the number of lines are",len(lines))
for i in range (len (lines)):
    print(i+1,"-",lines [i].strip())