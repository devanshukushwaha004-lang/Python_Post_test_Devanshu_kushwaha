filename = input("Enter filename: ")

try:
    with open(filename, "r") as file:
        lines = file.readlines()
        if not lines:
            print("File is empty!")
        else:
            print("Total lines:", len(lines))
except FileNotFoundError:
    print("File does not exist!")
finally:
    print("Operation complete!")
