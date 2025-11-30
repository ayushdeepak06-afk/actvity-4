word = input("Enter the word")
char = input("enter the character that you want to fine")
i = 0
count = 0
while(i<len(word)):
    if(word [i]==char):
        count = count+1
    i=i+1
print("total number of times",char,"has occured = ",count)    