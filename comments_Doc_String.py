'''
Comments are the lines which explains what a block/line of code is doing in a program.
Comments are ignored by interpreter

there are two types:-
1.single line comments (#)
2.multi-line comments(''' ''')

uses of comments:-
1.to explain line of code
2.To Improve readability and understandability
3.To block a specific part of code from execution.(We comment out the unnecessary code).

DocStrings are the Comments which are written inside a function or class or module or method at the "beginning" of it.
it explains objective block of code, the number of methods in a class, or what each specific method is doing in a class etc..
Docstrings are written right after declaring the class, method, function.

''' 
def repeat(l): #Create the function with parameter list

    dict={} #initial empty dictionary
    for i in l: #Iterate the list
        if i not in dict: # list element is not in dictionary so that it will add and value=1
            dict[i]=1
        else:
            dict[i]+=1 #if already list element exists in dictionary it will increment the value
    # print(dict)
    for key,value in dict.items():
        print(f" The element {key} has repeated by {value} time")

repeat([3,4,5,67,89,0,2,3,4,5,6,7,9,3,3,4,3,4]) #Here we calling the function and passing argument as list


'''
Create a function with argument.check wether n is greater than 2 or not 
if condition is True   
    Take a variable count=0
    iterate the for loop to range n
    and check every number is factor of n or not 
    if factor the increment the  count by 1  and break the loop
    if count remain same then display prime number 
    else not a prime number
else display not a prime number
'''


def prime(n):
    if n>2:
        c=0
        for i in range(2,n):
            if n%2==0:
                c+=1
                break
        if c==0:
            print("Prime Number")
        else:
            print("Not prime number")
    else:
        print("Not prime number")

prime(1)

#Docstring Example

class Student:
    '''
    This class is written to stimulate student objects.This class consists methods on students marks calculation.
    Assigning grade or percentage and also displays students personal data. 
    '''
    def info(self):
        pass
obj=Student()
print(obj.__doc__)

def Student():
    '''
    This class is written to stimulate student objects.This class consists methods on students marks calculation.
    Assigning grade or percentage and also displays students personal data. 
    '''
    pass
print(Student.__doc__)#We can access doc string with  help of __doc__