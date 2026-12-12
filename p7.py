# Exception handling

try:
    a,b=10,0
    c=a/b
    print(c)
except ZeroDivisionError as e:
    print(e)


user_data={"name":"hari","age":"24"}
try:
    raise ValueError("This is a custom error message")
except KeyError:
     user_data['techpanda']="Techpanda"
except Exception as e:
     print("An error occurred")

raise ValueError("This is a custom error message")

# File Handling

with open("filename","r") as varaible_name:
    logic
file = open("filename","a")
file.read()
file.close()

with open("sample.txt","w") as file:
    content='''
    this is a sample text file 
    '''

    file.write(content)

with open("sample.txt","r") as file:
    content =file.read()
content