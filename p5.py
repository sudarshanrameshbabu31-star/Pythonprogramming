'''my_list =[1,2,3,4,[1,2,3,[1,2,3,4,[7,8,7,["helo"],2,3,4],11],12],12,14]
my_list[4][3][4][3][0]="hello"
print(my_list)

my_tuple= (1,2,3,4,5,(2,5,6,7,(("name","age","location")),9),8,9,10)

updated_details =("Sudarshan",24,"Avadi")
middle_tuple = my_tuple[5][:4] + (updated_details,) + my_tuple[5][5:]
my_tuple = my_tuple[:5] + (middle_tuple,) + my_tuple[6:]
print(my_tuple)

import time
for i in range(10,-1,-1):
    print(i)
    time.sleep(1)
print("Happy New Year")

my_list = [[1,2,3,4,5],[1,2,3]]

for x in my_list:
   for y in x:
     print(y)'''
# my_list = [1,2,3,4,5]
# count=0
# for i in my_list:
#    print("idx",count, i)
#    count=+1

# # #Enumerator syntax:
# # my_str="Hello, World"
# # for idx, i in enumerate(my_str):
# #    print("index", idx,"value", i)

# # num=0
# # while num <= 30:
# #    print("count", num , "Hello world")
# #    num=+1

# my_tuple = (("1","2","3"),("1","2","3"))
# outer_list = []
# for inner in my_tuple:
#     inner_list = []
#     for item in inner:
#         inner_list.append(str(int(item) + 1))
#     outer_list.append(tuple(inner_list))

# regrouped_tuple = tuple(outer_list)
# print(regrouped_tuple)

# my_dict={"user_data":{"number":[1,2,3,[4,5,6]]}}

# my_dict["user_data"]["number"][3][1]= 10
# # my_dict["user_data"]["age"]="24"
# # my_dict["user_data"]["loc"]="avadi"
# print (my_dict)

# mylist=["dinesh","23","chennai"]

def calc(n1,n2,o):
    match o:
        case"+":
            print(a+b)
        case"-":
            print(a*b)
        case"*":
            print(a*b)
        case"/":
            print(a/b)

a=int(input("enter a num "))
b=int(input("enter a num "))
o=input("enter an operations of +,_,*,/")
calc(a,b,o)



           

