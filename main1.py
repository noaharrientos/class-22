dic = {
    "codingal" : 2,
    "is" : 2,
    "good" : 2,
    "for" : 1,
    "kids" : 1
}
k = 2
count = 0
for key , value in dic.items():
    if value == k:
        count = count + 1
print(f"{k} is coming in dictionary {count} times")