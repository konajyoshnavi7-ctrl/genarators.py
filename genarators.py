#genarators
#no tuple comprension in above cases if we remove those braces and keep parathaties then the outcome is genarator
'''a=[i for i in range(21)]
print(a)
print(type(a))'''
'''a=(i for i in range(21))
print(*a)
print(type(a))'''

'''a=(i for i in range(16))
print(set(a))'''

#a genarator is also a function which can  be use an iterator (loop) by producing group of values where we use yield keyword
#yeild av retrun
#retrun will terminate the function where as yield can pass the function and gone with every succesive itaration

'''a,b=[int(x) for x in input("enter the values")
     .split(",")]
def check(a,b):
    while a<b:
        yield a
        a=a+1
        yield a
print(*check(a,b))'''

'''a,b=[int(x) for x in input("enter the values")
     .split(",")]
def check(a,b):
    while a<b:
        a=a+1
        return a
print(check(a,b))'''


'''def mygen():
    #return"python"
    #return"java"
    #return"dsa"
    return "python","java","dsa"
print(*mygen())'''

'''def mygen():
    yield "python"
    yield "java"
print(*mygen())
d=mygen()
print(next(d))
print(next(d))'''













           
