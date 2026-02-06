num=5
print(num)

print(id(num))    #address janva num nu

#jyare same data hoi but variable diff hoi tyare tenu box etle ke same address per j store thai
a=6
b=a
print(b)
print(id(a))
print(id(b))
#etle j py more memory efficient che 


#jo koi variable capital thi data store karva ma ave to tene change na kari sakay
PI=3.14
#typin.final method use kari ne 
from typing import final
PI:final=3.14

#variable ni type janva mate 
print(type(PI))