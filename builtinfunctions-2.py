#Ananymous
'''anonymous functions are the are nameless functions used a keyqword called lambda to create ananymous functions'''
#write a function to calculate 2*x+5 where x=5
'''def calculate():
    x=5
    return (2*x+5)
print(calculate())'''

'''def f():
    x=int(input("value:"))
    print(2*x+5)
f()'''

'''def f(x):
    print(2*x+5)
f(5)'''

#syntax-> variable=lambda arg:expr
'''a=lambda x:2*x+5
print(a(5))'''

'''a=int(input("a value:"))
b=lambda x:2*x+5
print(b(a))'''

#multiplication program
'''a=int(input("a value:"))
b=int(input("b value:"))
c=lambda a,b:a*b
print(c(a,b))'''

'''a=lambda x,y:x*y
print(a(5,6))'''

'''a="codegnan"
b=lambda a:a.upper()
print(b(a))#print(b("codegnan"))'''

'''a="python course"
b=lambda a:a.title()
print(b(a))#print(b("python course"))'''

'''fname=input("enter first name:")
lname=input("enter last name:")
fullname=lambda faname,lname:(fname+" "+lname).title()
print(fullname(fname,lname))'''

'''a,b=input("enter firstname,lastname:").split()
c=lambda a,b:(a+" "+b).title()
print(c(a,b))'''

'''a,b=[str(x) for x in input("enter the names:").split()]
c=lambda a,b:(a+" "+b).title()
print(c(a,b))'''

#filter->filters unnecessary data and deletes the unnecessary data.
'''a=[10,20,30,40,50]
if a%2==0:
    print(a)#error'''

'''a=[10,20,30,40,50]
for i in a:
    if i%2==0:
        print(i)'''
'''a=[10,20,30,40,50]
b=list(filter(lambda x:x%2==0,a))
print(b)'''

'''a=[10,20,30,40,50]
b=list(filter(lambda x:x%2!=0,a))
print(b)'''

#[],(),set(),{}
'''a=[]
print(type(a))
b=()
print(type(b))
c=set()
print(type(c))
d={}
print(type(d))'''

'''a=[[],(),set(),{},"",None,3,6.7,"python",7+8j,True,False]
b=list(filter(None,a))
print(b)'''

'''a=[[],(),set(),{},"",None,3,6.7,"python",7+8j,True,False]
b=list(filter(None,a))
c = list(filter(lambda x: not x, a))
print(c)  # Same output: [[], (), set(), {}, '', None]
print(b)'''

#map()->each object from a collection and forms a new collection
'''a=[2,3,4,5,6,7]
b=[9,8,7,6,5,4,3]
c=list(map(max,a,b))
print(c)
d=list(map(min,a,b))
print(d)'''

'''a=input("name1")
b=input("name2")
print(a+b)'''

'''a,b=input("enter the names:").split()
print(a+b)'''

'''a,b=[x for x in input("enter the names:").split()]
print(a+b)'''

'''a,b=int(input("enter the values:")).split()
print(a+b)#error'''


'''a,b=map(int,input("enter the values:").split())
print(a+b)'''

'''a=list(map(int,input("enter values:").split()))
print(a)'''

'''a=tuple(map(int,input("enter values:").split()))
print(a)'''

'''a=set(map(int,input("enter values:").split()))
print(a)'''

'''a=dict(map(int,input("enter values:").split()))#map doesnot accepot dict values
print(a)'''

'''a,b=map(input("enter values:").split())#map should have 2 arguments 
print(a)'''
