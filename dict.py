d4={"apple":7,"cherry":8,"berry":9}
for value in d4.values():
    print(value)
    for key in d4:
        print(key)
    for key,value in d4.items():
        print(key,value)