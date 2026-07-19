#1. *object(s): Any object, and as many as you like. Will be converted to string before printed
print("Hello, World!")

# 2. sep='separator': Specify how to separate the objects, if there is more than one. Default is `' '` (a space)
print("Python", "Java", "C++", sep=" | ")

# 3. end='end': Specify what to print at the end. Default is `'\n'` (line feed)
print("Hello", end=" !")

# 4. file: An object with a write method. Default is `sys.stdout`
print("Hello, File!", file=open("output.txt", "w"))

# Parameters 2 to 4 are optional.
