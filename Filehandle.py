with open("file7.txt", "w") as file:
    file.write("Hello World")
    
with open("file7.txt", "r") as file:
    print(file.read())

with open("file7.txt", "a") as file:
    file.write(", How are you?")