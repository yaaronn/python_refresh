file handling
modes
mode description
'r'   read only(file must exist)
'w'   write only (overwrites or creates)
'a'   append-only(adds to end of life)
'r+' read+write (file must exist)
'w+' write+read (overwrites or creates)
'a+' append+read(creates if not exists)
'rb' read binary
'wb' write binary
'ab' append binary

w
file = open("notes.txt","w")
file.write("welcome to python file handling!\n")
file.write("this is a new file.\n")
file.close()
r
file =open("notes.txt","r")
content = file.read()
print("file content:\n", content)
file.close()
a
file = open("notes.txt", "a")
file.write("adding a new line. \n")
file.close()
---
with usage(no need to close the file each time)
with open("notes.txt", "r") as file:
    for line in file:
        print(line.strip())
        
feedback = input("enter your feedback: ")

with open("feedback_log.txt", "a") as log:
    log.write(feedback + "\n")
print("thanks! your feedback is saved.")

with open("dta.txt", "r") as file:
    print(file.readline().strip())
    print(file.readline().strip())
--
using while loop
with open("file.txt") as f:
    while True:
        line = f.readline()
        if not line:
            break
        if "ERROR" in line:
            print("Found error:", line.strip())
----
to transfer data from one file to another file
with open("input_file.csv", "r") as infile, open("output_file.csv", "w") as outfile:
    for line in infile:
        print(line.strip())
        outfile.write(line)
----
to take particular data from a file
 import csv
with open ("input_file.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["age"])        