import os

f = open("employees.txt", "w")
f.write("Amit - 50000\n")
f.write("Rahul - 60000\n")
f.write("Priya - 55000\n")
f.write("Sonia - 45000\n")
f.write("Karan - 70000\n")
f.close()

f = open("employees.txt", "r")
print(f.read())
f.close()

f = open("employees.txt", "a")
f.write("Sneha - 65000\n")
f.write("Pooja - 48000\n")
f.close()

f = open("employees.txt", "r")
print(f.read())
f.close()

if os.path.exists("employees.txt"):
    print("File is there")

os.remove("employees.txt")
