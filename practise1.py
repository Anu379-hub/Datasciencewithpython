#1. Write a Python program to print your name, college name and branch.
'''name = input("enter your name")
college = input("enter your college")
branch = input("enter your branch")
print(f" this is {name} and i\'m pursuing my college at {college} branch is {branch} ")'''

#2. Write a program to perform addition, subtraction, multiplication and division of two numbers.
'''num1 = int(input("enter first number "))
num2 = int (input("enter second number"))
add = num1 + num2
sub = num2 - num1
mul = num1 * num2
div = num1//num2
rem = num2 % num1
print(f"addition:{add}, substraction{sub}, multiplication {mul} division {div} reminder {rem}")'''
#3. Write a program to calculate the area and perimeter of a rectangle.
'''l = int(input("enter the lenght "))
b = int(input("enter the bredth"))
area = l *b
perimeter = 2*(l+b)
print(f" area {area} , primerter{perimeter}")'''
#4. Write a program to convert Celsius temperature into Fahrenheit.
'''celcuis = int(input("enter the celcius"))
fahrenhit =( (9/5)*celcuis) + 32
print(f"the fahrenhit {fahrenhit}") '''
#5. Write a program to swap two variables.
"""a = int(input("enter a number"))
b = int(input("enter a number"))
a = a + b
b = a - b 
a = a - b
print(f" a is the {a}  then b is {b} ")"""
#6. Write a program to calculate the simple interest using principal, rate and time.
"""p = int(input("enter principle"))
t = int(input("enter time "))
r = int(input("rate of intreset"))
simpleinterest = (p*t*r)/100
print(f"simple interest {simpleinterest}")"""
# print function
'''a = 10
b = 20
c = 30
print(a,b,c, sep="-")
print(f"{a} {b} {c}")
print(a,b,c,sep="|")
name = "Anusha"
age = 19
print("My name is {} and my age is {}".format(name, age))'''

#7. Write a program to accept different data types and display their types using type().
# numeric(int,float,complex),bool,sequence(str,list,tuple,range,)dict,none
#- Mutable: list, dict, set
#- Immutable: int, float, complex, bool, str, tuple
"""a = int(input("entr a number"))
print(f"a{a} ",type(a))
b = float(input("enter a number"))
print(f"b {b} ",type(b))
c = 2+5j
print(f"{c} ",type(c))
d = True
print(d,type(d))
a = "anusha"
print(a,type(a))
l =[1,2,3,4]
print(l,type(l))
l = (2,3,4,5)
print(l,type(l))
l = { 3,4,5,3,4,3,6}
print(l,type(l))
l = {1:"anusha", 2:"bharathi", 3:"jesus"}
print(l,type(l))
a = None
print(a,type(a))"""
"""8. Write a program to find the length of a given string.
9. Write a program to reverse a string.
13. Write a program to convert a string into uppercase and lowercase.
14. Write a program to check whether two strings are equal."""
'''a = input("enter a name ")
print(len(a))'''

# text = "i love python language"
# result = text.split(" ",2)
# result = text.split(" ")
# print(result)

# 9. Write a program to reverse a string.
"""a = "anusha"
rev = a[::-1]
print(rev)"""
#10. Write a program to check whether a string is a palindrome.
"""text = "jesus i love you "
rev = ""
for ch in text:
    rev = ch + rev
if rev == text :
    print("palindrome")
print(rev)"""

#11. Write a program to count vowels and consonants in a string.
# text = "mom"
# vowels = 0
# consonants = 0
# for i in text.lower() :
#     if i in "aeiou":
#         vowels +=1
# #isalpha() is a built-in string method used to check whether all characters in a string are alphabet letters (A–Z or a–z).
#     elif text.isalpha(): 
#         consonants += 1
# print(f"vowels:{vowels}, consonants{consonants}")
#12. Write a program to count the number of words in a sentence.
# text = "jesus i love you lord"
# words = text.split()
# print(words)
# count = 0
# for word in words:
#     count = count + 1
# print(f" text in count {count}")
# 13. Write a program to convert a string into uppercase and lowercase.
text  = " anusah hello "
print(text.upper())
print(text.lower())
b = 'A'
print(ord(b))
