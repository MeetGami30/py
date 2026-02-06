i=1                #step 1 etle ke jyathi strat karvu hoi count e(initialization)

while i<=5:        #step 2 atli time print karva nu(condition)
    print("meet")
    i=i+1          #step 3 i ne increment  kartu reva mate (increment/decrement)

#jo decremenet karvu hoi step 3 ma to i=1 ni jagya e 5 and i<=1 kari deva nu
#jo meet ni sathe eno number pan lakhvo hoi to print("meet",i) kari deva nu

#second example while ni ander while(baki)
row = 1
while row <= 3:        # Outer Loop
    col = 1
    while col <= 2:    # Inner Loop
        print(f"Row {row}, Col {col}")
        col += 1       # Increment inner counter
    
    row += 1           # Increment outer counter
    print("---")       # Separator after each row