# #empty dic
# dict={}
#print(type(dict))

##key immutable    value mutable

dict = {
      "name":"himu" ,
      "roll":23 ,
      "class":"btech"}
print(dict["age"]) 
# print(dict)
# dict["name"]="hek"           #override key value or to add or update value 
# print(dict)
# print(len(dict))             #count only unique values
#print(dict["age"])          #access dict values
# print(dict.get("age"))       #value na ho to error na de returns none
# print(dict.get("age","age not found"))       #none ki jga vo chiye vo return krvye ge
# dict.update({"age":21})
# print(dict)
#print(dict.pop("age"))       #specify krni pde gi value jo pop krni h
# del dict["age"]
# print(dict)
# del dict                      #to delete complete dict
# dict.clear()
# print(dict.keys())
# print(dict.values())
# print(dict.items())

# #dict() constructor
# hel=dict(name="rahul",age=25)

# #tuple list into dict
# pairs={("a",1),("b",2)}
# d=dict(pairs)
# print(d)

# #loops
# dict ={
#     "name":"himu" ,
#     "roll":23 ,
#     "class":"btech"}

# for key in dict:
#     print(key)

# for value in dict.values():
#     print(value)    

# for key in dict.items():
#     print(key,":",value)    

# nested dict    