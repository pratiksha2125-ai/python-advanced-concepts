# def introduction(name,age):
#     print("Name",name,"Age",age)
# introduction(age=25,name="Aman") 
# # # if squence of values are not assing propery accessing also a wrong


# def add(*number):
#     total=0
#     for n in number:
#         total+=n
#     return total
# print(add(12,23,33,44,5,67))

# # *aregs :multiple arguments and only one paramerter


def create_user(**details):
    print(type(details))
print(create_user(name=["Pratiksha","Akansha"],age=[18,18],country=["India","USA"],city=["Pune","Delhi"]))
