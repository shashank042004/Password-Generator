letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 
        't', 'u', 'v', 'w', 'x', 'y', 'z','A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 
        'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
number_list=['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
sp=['#','@','!','$','^','&','*']

import random

print("Welcome to pass generator ")
li=int(input("How many letters do you like in pass: \n"))
ni=int(input("How many number do you like in pass: \n"))
si=int(input("How many special characters do you like in pass: \n"))

pl=[]

for i in range(li):
    pl.append(random.choice(letters))

for i in range(ni):
    pl.append(random.choice(number_list))
    
for i in range(si):
    pl.append(random.choice(sp))
    
print(pl)
random.shuffle(pl)
print(pl)

gp=''.join(pl)
print(f"Password Generated is {gp} .")