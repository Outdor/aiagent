from functions.get_file_content import get_file_content

def print_results(working_directory: str, file_path: str = "."):
    result = get_file_content(working_directory, file_path)
    if 'truncated' in result:
        print(f"{file_path} truncated: {'truncated' in result}")
    else:
        print(result)

print_results("calculator", "lorem.txt")
print_results("calculator", "main.py")
print_results("calculator", "pkg/calculator.py")
print_results("calculator", "/bin/cat")
print_results("calculator", "pkg/does_not_exist.py")
