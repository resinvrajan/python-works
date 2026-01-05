# multilevel inheritance
class GrandParent:
    def properties(self):
        print("50 cent and 1 huge house")
class Parent(GrandParent):
    def vehicles(self):
        print("swift car")
class Child(Parent):
    def mobile(self):
        print("i phone")
child_instance=Child()
child_instance.mobile()
child_instance.vehicles()
child_instance.properties()
