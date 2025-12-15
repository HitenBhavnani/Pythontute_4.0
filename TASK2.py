#TASK2
text = input("Enter some text to write to the file: ")

with open("output.txt", "w") as file:
    file.write(text + "\n")

extra_text = input("Enter additional text to append: ")

with open("output.txt", "a") as file:
    file.write(extra_text + "\n")

print("\nFinal content of output.txt:")
with open("output.txt", "r") as file:
    for line in file:
        print(line.strip())
