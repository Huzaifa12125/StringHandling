#    join ()


s="Python is an oop lang"
print(s,type(s))
s=s.split(" ")
print(s,type(s))


print("-----------------------")

j=" "
j=j.join(s)
print(j,type(j))


print("-----------------------")

#   or

s=" ".join(s)
print(s,type(s))
