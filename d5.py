# def add(x,y):
#     print(x+y)

# a = int(input())
# b = int(input())
# c = add(a,b)
# print(c) #returning a value

# def add(x,y):
#     return(x+y)
#                  #if we write return we dont get word none otherwise for print case like above we get none.
# a = int(input())
# b = int(input())
# c = add(a,b)
# print(c) #returning a value

#we have to writ non default arguments first then default arguements

# def greet(arg_1="Hi",arg_2="shrenitha"):
#     print(arg_1+" "+arg_2)
# greeting = input()
# name = input()
# greet(arg_2=name) #default arguments 

# def fact(n):
#     if n == 1:
#         return 1
#     return n * fact(n - 1) 
# n = int(input())
# print(fact(n)) #factorial using recursion

# def sum(n):
#     if n ==0:
#         return 0
#     return n+sum(n-1)
# n = int(input())
# print(sum(n)) #sum of n natural numbers using recursion

# def fib(n):
#     if n <= 1:
#         return n
#     else:
#         return fib(n-1) + fib(n-2)

# n = int(input())
# for i in range(n):
#     print(fib(i))  # Fibonacci series using recursion

# a = 2
# set_a = {5,"six",a,8.2}
# print(type(set_a))
# print(set_a) #set is unordered and unindexed


# class Iphone:
#     def icloud(self):
#         print("free 5gb space")
#     def call(self,number):
#         print("calling...",number)
# iphone16pro = Iphone()#obj creation
# no = int(input())
# print(type(iphone16pro))    
# iphone16pro.call(no) #calling method

class AmazonService:
    def __init__(self, Agentname, Agentid, custid):
        self.Agentname = Agentname
        self.Agentid = Agentid
        self.custid = custid

Agentname = "shrenitha"
Agentid = 1

complaint = input("Enter your complaint: ")
custid = int(input("Enter your customer ID: "))

if complaint:
    Agent1 = AmazonService(Agentname, Agentid, custid)
    print("Agent", Agent1.Agentid, "is assigned to customer", Agent1.custid)
    print("Agent name:", Agent1.Agentname)
    print("Complaint registered:", complaint)
else:
    print("No complaint registered.")