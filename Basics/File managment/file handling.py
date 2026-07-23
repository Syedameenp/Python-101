file1 = open("test file.txt", "r")
# print(file1.read())
# print(file1.readline())
# print(file1.readlines())
# print(file1.read(5))

# f1 = open("create_new", "w")
# # print(f1)
# f1.write("I don't know...")

# f1 = open("create_new", "a")
# # print(f1)
# f1.write("\nBut why?")

# f1 = open("create_new" , "r")

# for data in f1:
#     print(data)


img = open("WhatsApp Image 2026-07-23 at 12.12.08.jpeg", "rb")# "rb" stand's for read binary language
# for data in img:
#     print(data)

f = open("WhatsApp Image 2026-07-23 at 12.12.08.jpeg", "rb")

f1 = open("New_im.jpeg", "w")

for i in f:
    f1.write(i)
