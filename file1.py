file = open("data.txt", "r")
lines = file.readlines()
print("Number of lines:", len(lines))
file.close()
