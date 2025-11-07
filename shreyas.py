#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jan 14 21:08:02 2024

@author: shreyasraj
"""

#%%
import pickle

def ADD():
    file = open('Club.dat', 'ab')
    
    Mno = int(input('Enter membership no: '))
    Mname = input('Enter member name: ')
    Memtype = input('Enter membership type (C/R): ').upper()
    
    pickle.dump([Mno, Mname, Memtype], file)
    file.close()
    
def SEARCH():
    file = open('Club.dat', 'rb')
    
    MemTypeC = []
    
    try:
        while True:
            data = pickle.load(file)
            
            if data[2] == 'C':
                MemTypeC += data
                
    except EOFError:
        print(MemTypeC)
        
    file.close()

while True:
    user = input('''Please enter the number for the corresponding action
1. Add
2. Search
3. Quit
> ''')
    
    if user == '1':
        ADD()
    elif user == '2':
        SEARCH()
    elif user == '3':
        break
    else:
        print('Invalid option')

#%%

with open('POEM.txt', 'w+') as file:
    file.write('''The land is in a constant state of birth,
Giving life to all who live on Earth.''')
    file.seek(0)

    data = file.read()
    WordsWithI = []

    for i in data.split():
        if i[0] == 'I' or i[0] == 'i':
            WordsWithI += [i]
    count = len(WordsWithI)
    print('Count of words starting with "I" or "i":', count)

#%%
stack = []

def push(element):
    stack.append(element)

def pop():
    if len(stack) != 0:
        poppedItem = stack.pop()
        print(poppedItem)
    else:
        print("Stack is empty")

def display():
    if len(stack) != 0:
        print("Stack:")
        for item in reversed(stack):
            print(item)
    else:
        print("Stack is empty.")


while True:
    print("\n1. Push\n2. Pop\n3. Display\n4. Exit")
    choice = input("Enter your choice: ")

    if choice == '1':
        element = input("Enter: ")
        push(element)
    elif choice == '2':
        pop()
    elif choice == '3':
        display()
    elif choice == '4':
        break
    else:
        print("Invalid choice. Please try again.")


#%%
List = eval(input('Enter list of 10 numbers: '))
n = len(List)

newList = List[n//2:] + List[:n//2]

print('original list:', List)
print('new list:', newList)

#%%
S = input('Enter a string: ')
D = ''

for i in S:
    if i.isdigit():
        D += i
print(S, D)

#%%
with open('POEM.txt', 'w+') as file:
    file.write('''The land is in a constant state of birth,
Giving life to all who live on Earth.''')
    file.seek(0)

    data = file.readlines()
    
    for i in data:
        if i.strip('\n')[-1] == '#':
            print(i)

#%%
List = eval(input('Enter list: '))

for i in List:
    if i == 0:
        List.remove(0)
        print(List)
        List.append(0)
        print(List)


def commonValues(dict1, dict2):
    commonKeys = []
    
    for key in dict1.keys():
        if key in dict2:
            commonKeys.append(key)

    for key in commonKeys:
        value1 = dict1[key]
        value2 = dict2[key]
        print((key, value1), (key,value2))

d1 = {1: 'a', 2: 'b', 3: 'c'}
d2 = {1: 's', 4: 'd', 3: 'j'}

commonValues(d1, d2)











