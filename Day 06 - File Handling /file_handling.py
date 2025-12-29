# file Handling

print("\n-----R Mode-----")
# read mode
f1 = open("file1.txt", "r")
print(f1.read())


print("\n-----W Mode-----")
# Write mode
f2 = open("file2.txt", "w")
f2.write("Hardwork beats Talent")

f2 = open("file2.txt", "r")
print(f2.read())


print("\n-----R+ Mode-----")
# r+ mode --> file should exits already else I/O error
# flow: read operation --> write operation
f3 = open("file1.txt", "r+")
f3.read()
f3.write("\nI am very happy today")

f3 = open("file1.txt", "r+")
print(f3.tell())  # tells the file handler pointer position
print(f3.read())
print(f3.tell())
f3.write("\nI am very happy today")
print(f3.tell())
print(f3.read())
print(f3.tell())


print("\n-----W+ Mode-----")
# w+ mode --> if file exists ...it overwrites it
f4 = open("file2.txt", "w+")
f4.close()  # it will make the file empty

f5 = open("file2.txt", "w+")
print(f5.tell())
f5.write("Some Inspirational Quote...")
print(f5.tell())
f5.write('\n"HARDWORK BEATS TALENT"')
print(f5.tell())
f5.seek(0) # moves file handler to the beginning of file
print(f5.read())  # but we wont get any msg in the console
# because file handler is at the end of the file
print(f5.tell())
f5.close()


print("]n------a mode------")
# append mode
f6 = open("file2.txt", "a")
f6.write("\n\"BUT YOU HAVE HARDWORK + TALENT THEN NOONE CAN BEAT YOU\"")
# no read operation in a mode
print("a mode cannot be read()...so no output here")


print("\n------A+ mode------")
# a+ mode --> you can read the file after appending
f6 = open("file2.txt", "a+")
f6.write("\nNow you can read the file...")
f6.seek(0)
print(f6.read())


print("\n------rb mode------")
# read binary mode
f7 = open("flower.jpeg", "rb")
print(f7.read())


print("\n------wb mode------")
# write binary mode
f8 = open("flower_wb.jpeg", "wb")
for i in f7:
    f8.write(i)
f7.close()
f8.close()

f9 = open("flower_wb.jpeg", "rb")
print(f9.read())
f9.close()