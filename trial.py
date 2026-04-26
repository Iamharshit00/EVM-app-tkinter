
def genreate_file(filename, number_of_files):
    for i in range(1, number_of_files + 1):
        with open(f"{filename}{i}.txt", "w") as file:
            print(f"{filename}{i}.txt created successfully.")

file_name = input("Enter the base name for the files: ")
number_of_files = int(input("Enter the number of files to create: "))

genreate_file(file_name, number_of_files)

