#generators
'''a=[i for i in range(16)]
print(a)
print(type(a))'''

'''a=(i for i in range(16))
print(a)
print(type(a))'''

'''a=(i for i in range(16))
print(list(a))
print(type(a))'''

'''a=(i for i in range(16))
print(tuple(a))
print(type(a))'''

'''a=(i for i in range(16))
print(set(a))
print(type(a))'''

'''a,b=[int(x) for x in input("enter the values").split(",")]
def check(a,b):
    while a<b:
        yield a
        a=a+1
        yield a
print(*check(a,b))'''

'''a,b=[int(x) for x in input("enter the values").split(",")]
def check(a,b):
    while a<b:
        a=a+1
        return a
print(check(a,b))'''

#yield v/s return
''''def mygen():
    return "python"
    return "java"
    return "c"
print(*mygen())'''

'''def mygen():
    return "python","java","c"
print(*mygen())'''

'''def mygen():
    yield "apple"
    yield "orange"
    yield "grapes"
print(*mygen())'''

#next()
'''def mygen():
    yield "apple"
    yield "orange"
    yield "grapes"
d=mygen()
print(next(d))
print(next(d))
print(next(d))'''

rows=int(input("enter no.of rows"))
for i in range(1,rows+1):
     print("*"*i)

rows=int(input("enter no.of rows"))
for i in range(rows-1):
     print("*"*i)

               

    























