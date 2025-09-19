'''
class A:
    def display(self):
        print('logic takes the action')

    def show(self):
        print('dhow from A')
class B(A):
    pass
obj=B()
obj.display()
obj.show()
'''



'''
class A:
    def display(self):
        print('logic takes the action')

    def show(self):
        print('dhow from A')
class B(A):
    def info(self):
        print('Inform from B')
obj=B()
obj.display()
obj.show()
obj.info()
'''

'''
class A:
    def display(self):
        print('logic takes the action')

    def show(self):
        print('dhow from A')
class B(A):
    def info(self):
        print('Inform from B')

    def display(self):
        print('New Logic takes the action')
        super().display()
obj=B()
obj.display()
obj.show()
obj.info() 
'''
'''
class A:
    institute='Vcube'
    def __init__(self,a,b):
        print('Into the init method')
        self.x=a
        self.y=b
    def display(self):
        print('logic takes the action')

    def show(self):
        print('dhow from A')
        print(self.x,self.y)
class B(A):
    def __init__(self,a,b):
       print('INIT from B')
       super().__init__(a,b)
    def info(self):
        print('Inform from B')
        print(self.x,self.y)

    def display(self):
        print('New Logic takes the action')
        super().display()
obj=B(10,20)
obj.display()
obj.show()
obj.info()
print(A.institute)
'''










B.institute='Scube'
print(B.institute)
