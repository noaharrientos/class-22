dic = {
    "name" : "Jacob",
    "age" : 11,
    "gender" : "male"
}
dic["grade"] = 6
print(dic)
dic["age"] = 12
print(dic)
print(len(dic))
dic.pop("gender")
print(dic)
for key , value in dic.items():
    print(f"{key} : {value}")