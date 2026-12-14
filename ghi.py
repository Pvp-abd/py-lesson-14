file =open ("another file.txt","r")
lines=file.readlines()
file.close()
output=open("new file.txt","w")
for i in range(0,len (lines),2):
    output.write (lines[i])
output.close()