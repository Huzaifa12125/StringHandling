#   __contains__()   -->  Dunder Function  or  magic function


s="rossum"
print(s,type(s))
s=s.__contains__("o")
print(s,type(s))

print("----------------------------")

s="java"
print(s,type(s))
s=s.__contains__("o")
print(s,type(s))