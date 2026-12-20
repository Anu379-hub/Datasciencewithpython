# # 1.Create a function that prints "Hello Python".
# # def greet():
# #     print("hello world")
# # greet()
# # Create a function that accepts a name and prints a welcome message.
# def greet(name):
#     print(f"hello {name}")
# greet("Anusha")
# # Create a function to add two numbers.
# def add(num1,num2):
#     return num1+num2
# print(add(2,3))
# #Problem 4: Subtraction
# def sub(num1,num2):
#     return num1-num2
# print(sub(10,3))
# # mul
# def mul(num1,num2):
#     return num1*num2
# print(sub(10,5))
# # Problem 6: Square of a Number
# # num = [1,2,4]
# # square = list(map(lambda x : x*x,num))
# # print(square)
# def square(n):
#     return n*n
# print(square(5))
# # Problem 7: Cube of a Number
# def cube(n):
#     return n**3
# print(cube(5))
# # Problem 8: Even or Odd
# def check(num):
#     if num % 2 == 0 :
#        return  "even"
#     else:
#         return "odd"
    
# print(check(7))
# # Problem 9: Check Voting Eligibility
# def check_age(age):
#     if age >= 18:
#         return ("Eligible")
#     else:
#         return ("Not Eligible")
    
# print(check_age(20))
# # Problem 10: Find the Largest of Two Numbers
# def largest(a,b):
#     # if a > b: 
#     #     return a
#     # else :
#     #     return b
#     return a if  a > b  else b
# print(largest(10,20))
# # Problem 11: Largest of Three Numbers
# def largest_three(a,b,c):
# #     if a > b and a > c:
# #         return a
# #     elif b > a and b > c :
# #         return b
# #     else :
# #         return c
#     # return max(a,b,c)
#     return a if a > b and a > c else (b if b > c else c)
# print(largest_three(10,25,15))

# # Problem 12: Celsius to Fahrenheit
# # def celsius_to_fahrenhiet(c):
# #     f = ((c*(9/5)) + 32)
# #     print(f)
   
# # celsius_to_fahrenhiet(0)

# # Problem 13: Factorial
# def factorial(n):
#     result = 1
#     for i in range(1,n+1):
#         result *= i 
#     return result
# print(factorial(5))
# # Problem 14: Check Prime Number
# # def is_prime(n):
# #     if n < 2:
# #         return "not prime"
# #     for i in range(2,n):
# #         if n % i == 0 :
# #             return "not prime"
    
# #     return "prime"
        
# # print(is_prime(9))
# Problem 15: Reverse a Number
def reverse_number(n):
    rev = 0
    while n > 0 :
        digit = n % 10 
        rev = rev*10 + digit
        n = n // 10
    return rev
print(reverse_number(95)) 
# Start with Practice 1: Sum of numbers.
def sum_numbers(n):
    sum  = 0
    for i in range(1,n+1):
        sum   = sum  + i
    return sum
print(sum_numbers(5))
   



