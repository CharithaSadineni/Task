#Swapping of two variables without using Third variable:
'''a=20
b=10
a=a+b
b=a-b
a=a-b
print('a=',a,'b=',b)'''


#python program to print range of perfect numbers between 1-100 using the while loop:

'''
num=int(input('Enter a number: '))
s=0
d=1
i=1
while i<=100:
    while d<=num//2:
            if i%d==0:
                s=s+d
            d=d+1
    
    if s==num:
        print('Perfect number')
    else:
        print('Not perfect number ')
    i=i+1
'''


'''i=1
while i<=100:
    s=0
    d=1
    while d<i:
        if i%d==0:
            s=s+d
        d=d+1
    if i==s:
        print(i)

    i=i+1'''



#python program to print sum of prime numbers between 1-100 using while loop:


'''s=0
cnt=0
i=1
while 1<=100:
    d=1
    while i<=d:
        if i%d==0:
            cnt=cnt+1
        d=d+1
        break
       
    else:
        print(i)
        s=s+i
    i=i+1'''




            

            
            






    
