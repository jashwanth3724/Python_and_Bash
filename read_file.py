
# Reading Data from a Text File

file = open("student_data.txt", "r")

content = file.read()

print("Reading Data from File:")
print(content)

file.close()
