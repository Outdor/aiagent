from functions.run_python_file import run_python_file

def print_results(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    result = run_python_file(working_directory, file_path, args)
    print(result)

print_results("calculator", "main.py")
print_results("calculator", "main.py", ["3 + 5"])
print_results("calculator", "tests.py")
print_results("calculator", "../main.py")
print_results("calculator", "nonexistent.py")
print_results("calculator", "lorem.txt")
