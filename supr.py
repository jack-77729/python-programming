class A:
    def __init__(self):
        print("hi")
class B(A):
    def __init__(self):
        print("hello")
        super().__init__()
ob=B()