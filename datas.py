
num1=int(input("Num1"))
num2=int(input("Num2"))
sum=num1+num2
sub=num1-num2
div=num1/num2
mul=num1*num2
floor_division=num1//num2
modulus=num1%num2
ex_a=num1**3
print("Sum",sum)
print("Div",div)
print("sub",sub)
print("mul",mul)
print("floor_divison",floor_division)
print("modulus",modulus)
print("ex_a",ex_a)



first_name="Codingal"
middle_name="Educations"
last_name="Pvt.Ltd"
full_name= first_name+" " + middle_name+" "+last_name
print("First name :", first_name)
print("Middle name :", middle_name)
print("Last name :", last_name)
print("Full name :", full_name)



string1="Lionel Messi,Argentina"
print(len(string1))
print(string1[5])
print(string1[-1])



coding_lang="Python"
remark="Interesting"
comment=coding_lang+" "+remark
print(comment)

s1=string1[13:22]
print(s1)
s2=string1[7:1]
print(s2)
rev=string1[::-1]
print(rev)



x=input("Enter value of x :")
y=input("Enter value of y :")

temp=x
x=y
y=temp

print("Value of x after swapping :",x)
print("Value of y after swapping :",y)