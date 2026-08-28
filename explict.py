try:
    a=int(input())
    b=int(input())
    print(a/b)
except ZeroDivisionError:
    print("error cant be divisible by zero")
else:
    print("no error",a/b)
finally:
    print("exception completed")