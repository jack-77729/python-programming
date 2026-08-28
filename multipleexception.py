try:
    dict={"berry:1","cherry":2}
    print(dict["kivi"])
except ZeroDivisionError:
    print("error cant be divisible by zero")
except  ValueError:
    print("error:invalid input")
except KeyError:
else:
    print("no error",a/b)
finally:
    print("exception completed")