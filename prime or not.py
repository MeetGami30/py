##what we will not divide by 2 its called prime number and only divide by 2 but we will check to n-1 time 
num=7
for i in range(2,num):
    if num%i==0:
        print("not prime")
        break
else:
    print(" prime")



