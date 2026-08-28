class Education:
    def school(self):
        print("marks")
class house:
    def subject(self):
        print("percentage")
class office(Education,house):
    def work(self):
        print("salary")
Me=house()
Me.subject()
Me=office()
Me.work()
Me.school()