#Using prime number logic using oops:
'''
class Calculator:
    def __init__(self,n):
        self.num=n

    def isprime(self):
        for d in range(2,(self.num//2)+1):
            if self.num%d==0:
                return False
            else:
                return True
c=Calculator(10)
print(c.isprime())
'''


#Using prime number and perfect number logic using oops:
'''
class Calculator:
    def __init__(self,n):
        self.num=n

    def isprime(self):
        for d in range(2,(self.num//2)+1):
            if self.num%d==0:
                return False
            else:
                return True
    def isperfect(self):
        s=0
        for d in range(2,(self.num//2)+1):
            if self.num%d==0:
               if s==self.num:
                   return False
               else:
                   return True
        
        
c=Calculator(10)
c1=Calculator(11)
print(c.isprime())
print(c1.isprime())
print(c.isperfect())
'''

#10000

class Student:
    institute='VCube'
    std_fee=[]
    
    def __init__(self,n,a,m1,m2,f):
        self.name=n
        self.age=a
        self.English_marks=m1
        self.Maths_marks=m2
        Student.std_fee.append(f)

    def info(self):
       print(self.name,self.age)
       print(self.info) 
       

    def getaverage(self):
        return(self.English_marks+self.Maths_marks)/2

    def getgrade(self):
        avg=self.getaverage()
        if avg>70:
            grade="A"
        elif avg>60:
            grade="B"
        else:
            grade="C"
        msg=f'{self.name} is getting {grade} grade'
        return msg
    
    @classmethod        
    def getrevenue(cls):
       amt=0
       for i in cls.std_fee:
           amt=amt+i
       msg=f'{cls.institute} has generated {amt} revenue'
       return msg





        
S1=Student('Rama',20,50,60,45000)
S2=Student('Shiv',30,60,70,47000)
S3=Student('Anu',40,70,80,34000)
S4=Student('Venkat',30,70,80,50000)

print(S1.info())
print(S1.getaverage())
print(S1.getgrade())
        

print(S2.info())
print(S2.getaverage())
print(S2.getgrade())
        

print(S3.info())
print(S3.getaverage())
print(S3.getgrade())

print(Student.institute)
print(S1.institute)


Student.getrevenue()
S1.getrevenue()

print(Student.std_fee)

result=Student.getrevenue()
print(result)












 
