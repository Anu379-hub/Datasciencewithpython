# # # print statement
# # # Start with a letter or _ the letter,digit or Nospaces , no keywords, case-sensitive
# # s1 = "Anusha"
# # age = 24
# # age = 25 # reassigned
# # print(s1,age)

# # # data types - int (wholenumber), float (decimal number), str("text in quotes") bool (true or false)
# # print(int("42")) # 42
# # print(float("3.5")) #3.5
# # print(str(100)) # "100
# # print(int(3.9)) # 3
# # # print(int("abc")) # value error input() always returns str, convert doing math
# # age = int(input("enter the number")) # convert it into integer
# # result = age + 1
# # print(result)
# # # floor division 7 // 2 = 3 round of
# # #control flow if elif else nested if for while range() break continue
# # # colon and indent :, body 4 space
# # # top to bottom , else optional runs when nothing above is true
# # marks = 72
# # if marks >= 90:
# #     print("Grade A")
# # elif marks >= 60:
# #     print("Grade B")
# # else:
# #     print("Grade c")
# # # comparision operator == , != , > , < , >= , <=
# # #nested if flatten it: if age >= 18 and  has_id:
# # # loops for, while and range()
# # # for repeat once for every item in a sequence
# # students = ["alice", "ann", "raj" ]
# # for name in students:
# #     print(name)
# # for i in range(1,7,3):
# #     print(i)
# # # while repeat as long as a condition stays true
# # count = 1
# # while count <= 3 :
# #     print(count)
# #     count += 1 # forget count += 1 and the loop never ends  range(start,stop,step)
# # # break : loop ends at 3,4,5 continue : only 3 is skipped . the loop carries on    
# # for n in range(1,6):
# #     if n == 3:
# #         break
# #     print(n)
# # for n in range(1,6):
# #     if n == 3:
# #         continue
# #     print(n)
    
# # # functions pakcage logic and reuse it every where
# # # def parameter return legb scope lambda map filter and sorted()
# # def greet(name):
# #     return name
# # def power(base, exp = 2):
# #     return base ** exp

# # def cal_status(nums):
# #     if not nums:
# #         return None , None
# #     mini = min(nums)
# #     maxx = max(nums)
# #     return mini , maxx

# # nums = [1,100,200,300]

# # mini, maxx = cal_status(nums)
# # print("mini",mini)
# # print("maxi",maxx)

# # print(greet("Asha"))
# # print(power(3))
# # print(power(exp=3,base = 3))
#  # parameters positional, keyword, default, *args, **kwargs
#  # list change tupel not change set not unique no duplicates
# def cal_status(*args):
#     total = 0
#     for nums in args:
#         total += nums
#     print("sum =",total )
    
    
# cal_status(10,20)   
# cal_status(12,20,30)    

# # 
# def add(**kwargs):
#    for key,value in kwargs.items():
#        print(key, ":",value)
# add(name = "arun",age = 21 , city="chennai")
# # l e g b built-in len print,range ->global module level name ->enclosing outrfunction -> local =local inside the current function
# # square = lambda x : x * x
# #  map() transfrom each, filter() keep match sorted custom order
# message = "hello"
# def show_message():
#     local_message = "welcome to Ds191"
#     print(message)
#     print(local_message)
    
# show_message()
# square = lambda x: x * x
# print("square",square(4))

# num = [1,2,3,4,5]
# # square = list(map(lambda x: x ** 2 , num))
# # square = list(filter(lambda x: x % 2 == 0 , num))
# # print(square)
# # w = ["pear","fig","banana"]
# # print("sort",sorted(w, key=len))
# # comprehension
# # list [] ordered,indexed,from 0, mutable,duplicates allowed -> "apple" = 0, "banaba" = 1 , "cherry"=2
# fruits = ["apple","banana","cherry"]
# fruits[0]
# fruits.append("mango")
# print(fruits)
# print(len(fruits))
# # dict {} key: value ; look up by key; keys are unique
# # key->value "name" ->"asha"
student ={"name": "asha","age":20}
student["name"]
student["city"] = "chennai"
print(len(student))
print(student)