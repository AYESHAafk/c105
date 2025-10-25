a=int(input("enter the number you want to find the sum of"))
sum=0
for i in range(a+1):
    sum=sum+i
print(sum)

string1=input("enter the word you want in reverse")
string2=""

for i in string1:
    string2=i+string2

print("word orignal : " ,string1)
print("word reversed: ", string2)

n=int(input("enter any number"))
print("numers from {0}to 1 are: ".format(n) )
for i in range(n,0,-1):
    print(i)
for i in range(7,21,3):
 print(i)