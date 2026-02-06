#break keyword:basically aano use jyare koi loop ne end karvi tyare thai 
av=10                                       #we have available only 10 candy
x=int(input("how many candies you buy" ))

i=1
while i<=x:

    if i>av:
        print("out of stock")
        break
    print("candy")
    i+=1
print("bye")    

#continue statement:

for i in range(0,10):
    if i%3==0:
        continue
    print(i)

print("bye")    


#pass statement

for i in range(0,100):

    if(i%2==0):
        pass

    else:
      print(i)
print("bye")      