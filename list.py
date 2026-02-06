name=[25,23,34,45]
print(name[0])
print(name[2:])
print(name[-2])         #list 1 end

value=[12,3.2,'meet']
print(value[2])         #list 2 end

mil=[name,value]
print(mil)               # both list are combine


value.append(45)
print(value)              # aa last ma add thay list na 

value.insert(2,23)
print(value)

value.remove(45)
print(value)              # je number delete karvo hoi e lakhva nu

value.pop(2)
print(value)              #aa pan delete kare but index value nakhvi pade 

value.pop()
print(value)               #aa ds na stack per work kare je last enter thayu hoi e delete thai jay

#del : delete karva 

value.extend([1,2,3,4,5])
print(value)