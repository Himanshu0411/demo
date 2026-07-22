#use to reduce code and time complexity decreases ,code becomes efficient ,mm reduce
# use "def" keyword
# jab tk call nhi kre ge function ko code perform nhi hoga  
 #function name is case sensitive
    
# function call  :   function_name(parameters value if you have ohterwise leave empty)

#syntax  :   def function_name(parameters):

#name is parameter(function name me define ) and himu ks arguments(actual value)

# def  greet(name):                                    #function defition 
#     print(f"hello {name}  welcome to python")        #function body
# greet("himu")    
#print sirf display krvaye gi 
# return ek vakue dega jisme koi bi operation perforn kr sahkte h bd me bi

# # multiple parameters
# def addition(a,b):
#     print("sum:",a+b)
# addition(10,20)              #aagr parameter do define kiye h aur argument ek de rhi hu is error


# def student(name,age,grade):
#     print("name:",name)
#     print("age:",age)
#     print("grade:",grade)
# student("himu",21,"a")          


# # return statement
# def add(a,b):
#     return a+b
# result=add(3,4)
# print(result)
# print(result-2)


# #calculator
# def calculate(a,b):
#     add=a+b
#     sub=a-b
#     div=a/b
#     mul=a*b
#     return add,sub,div,mul
# x,y,z,m=calculate(8,2)
# print("add:",x)
# print("sub:",y)
# print("div:",z)
# print("mul:",m)
# print(x)


# #default parameters
# def greet(name="guest"):
#     print("hello",name)
# greet()                            # default arg
# greet("suman")                     # value define in arg


# # keyword arguments :
#                      #issme value parameter k sath lege aur value dete tym aage piche bi 
#                      # mtlb order bi change kr sahkte h lakin vo o/p me fun^x defination
#                      #  me jo order tha vhi print hoga 
# def student(name,age,city):
#     print("name:",name)
#     print("age:",age)
#     print("city:",city)
# student("himu",21,"delhi")           #simple fun^x call    
# student(name="himu",age=21,city="delhi")     #keyword arg
# student(age=21,city="delhi",name="himu")


# # position arguments :
#                       #issme jo order h ussi order me values dege
# def intro(name,subject):
#     print(name,"teaches",subject)
# intro("himu","math")                # position ke bases pe values dege   


# # variable length arguments 
# # *args
# def add_numbers(*numbers):       #parameter ko variable length args bna diya
#     total =0
#     for num in numbers:
#         total+=num
#     return total
# print(add_numbers(10,20))    
# print(add_numbers(10,20,5,10))    

# def name(*names):
#     for n in names:
#         print(n)
# name("himu","aman")        


# **kwargs  :
                 # keyword variable length args
def show(**details):
    for key,value in details.items():
        print(key,":",value)
show(name="himu",age=21)        
