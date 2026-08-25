from functions.write_file import write_file

def print_results(working_directory: str, file_path: str = ".", content: str = ""):
    result = write_file(working_directory, file_path, content)
    print(result)

print_results("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
print_results("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print_results("calculator", "/tmp/temp.txt", "this should not be allowed")
