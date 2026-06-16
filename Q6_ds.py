l = ["bhopal", "indore", "pune" , "seoni", "chhidwara", "jabalpur","rewa","mumbai"]


print("First four:", l[:4])
print("Last four:", l[-4:])
l.append("raipur")
print( l)
l.remove("indore")
print(l)


t = tuple(l)
print("Tuple ", t)
