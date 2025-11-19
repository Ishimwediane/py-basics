x=2
y=3
print(x + y)


price=19.99
quantity=3
total=price * quantity
print(total)

multiline = "This is a 5\n multi-line"
print(multiline)

message= 'hello"jj" ,D'
print(message)

message2="hello jsj' d"
print(message2)

firstname = "Diane"
lastname = "  Ishimwe"
fullname = firstname + " " +lastname
print(
fullname
)
print(lastname)
print(lastname.strip())
print(firstname.upper())
print(lastname.lower())

print(fullname.title())
print(firstname.replace("i","a"))
print(lastname.replace("Ishimwe","Mukamusoni"))

word="python"
print(word[0])
print(word[-1])
print(word[0:3])
print(word[0:1])
print(word[4:2:-1])
print(word[3:0:-1])
print(word[:3])
print(word[2:])

me="Diane"
age=23
print(f"hey' my name is {me} i am {age} years old")
print("my name is {} and i am {} years old".format(me,age))
print("me %s and %d years" %(me,age))   
print("Name: {0:>5} | Age: {1:<9}".format(me, age))

z=10
name="sis"
is_valid=True

a,b,c=1,2,3
print(a,b,c)
a,b,c=c,a,b
print(a,b,c)

fruit_orange=5
fruit_mango=10

total_fruits=fruit_orange + fruit_mango
print(total_fruits)

SIZE_OF_SOMETHING=100
print(f"size {SIZE_OF_SOMETHING} is constant")

def my_function():
    pass

class MyClass:
    pass

_internal_values=12
def _internal_function():
    pass

def string_word(name:str)->srt:
    return f"hell, my name is {name}"
string_word("diane")

def calculate_aver(numbers:integer)->float:
    return sum(numbers)/len(numbers)

def find_user(user_id:integer)->Optional[Dict[str,str]]:
    if user_id==123:
        return {"name":"Diane","age":"23"}
    return None

num=[1,2,3,4,5] 
names=["Diane","Ishimwe","Mukamusoni"]
mixes=[1,"Diane",2.5,True]

empty_list=[]
print(names[-1])
print(names[0:1])
names.append("jsj")
print(names)
names[3]="jsjs"
print(names)
names.insert(1,"new_name")
print(names)
names.extend(["name1","name2"])
print(names)
names.append(num)
print(names)

coordinates=(10,20)
print(coordinates[0])

dictionary={"name":"Diane","age":23,"training":"Amali"}
print(dictionary)
print(dictionary["name"])
print(dictionary["age"])
print(dictionary.get("training"))
print(dictionary.get("hello"))
del dictionary["name"]
print(dictionary)
print(dictionary.items())
print(dictionary.keys())
print(dictionary.values())

nested_users={
    "user1":{"name":"mugisha","email":"mugisha@gmail.com"},
    "user2":{"name":"iranzi","email":"iranzi@gmail.com"}
}
print(nested_users)
print(nested_users["user1"]["name"])