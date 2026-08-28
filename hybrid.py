class Education:
    def school(self):
        print("marks")
class school(Education):
    def subject(self):
        print("percentage")
class office(Education):
    def work(self):
        print("salary")
class house(office):
    def clean(self):
        print("good")
Me=school()
Me.school()
Me.subject()
us=office()
us.work()
us=house()
us.clean()