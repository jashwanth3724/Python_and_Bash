
# Writing Data to a Text File

file = open("student_data.txt", "w")

file.write("Student Name: Jashwanth\n")
file.write("Course: Computer Science\n")
file.write("Grade: A\n")
file.write("Status: Completed\n")

file.close()

print("Data written to the file successfully!")
