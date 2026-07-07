data_file = open("data.txt", "r")
print (data_file.read())
data_file.close()

data_file = open("data.txt", "r")
print (data_file.readline())
data_file.close()

data_file = open("data.txt", "r")
print (data_file.readline())
data_file.close()


data_file = open("data.txt", "r")
print (data_file.readline())
print (data_file.readline())
data_file.close()


data_file = open("data.txt", "r")
print (data_file.readlines()[1])
data_file.close()