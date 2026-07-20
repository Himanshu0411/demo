# print("hello")


#print(10+20)


# a=int(input("enter number"))
# if a%2==0:
#     print("even")
# else:
#     print("odd")    


# a=int(input("enter number 1"))
# c=int(input("enter number 2"))
# b=int(input("enter number 3"))
# largest=max(a,b,c)
# print(largest)


# year=int(input("enter year"))
# if (year%400==0) or (year%4==0 and year%100 !=0):
#     print("leap year")
# else:
#     print("not")



# a=int(input("enter number "))
# fact=1
# for i in range (1,a+1):
#     fact*=i
#     print(fact)


# a=int(input("enter number "))
# if a%2!=0:
#     print(" prime number")


n=int(input("enter number "))
a,b=0,1
for i in range(n):
    print(a,end=" ")        #end ek line me print krvae ga numbers ko
    a,b=b,a+b
print()    