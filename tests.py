from functions.get_files_info import get_files_info
from functions.write_file import write_file
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file


def output_results(directory, output):
    output_dir = directory
    if directory == "." or directory is None:
        output_dir = "current"
    else:
        output_dir = f"'{directory}'"

    print(f"Result for {output_dir} directory:")
    print(f"{output}")
    print("")


def output_simple_results(output):
    print(f"{output}")
    print("")


def test_get_files():
    test1 = get_files_info("calculator", ".")
    output_results(".", test1)

    test2 = get_files_info("calculator", "pkg")
    output_results("pkg", test2)

    test3 = get_files_info("calculator", "/bin")
    output_results("/bin", test3)

    test4 = get_files_info("calculator", "../")
    output_results("../", test4)


def test_write_files():
    output_simple_results(write_file("calculator", "lorem.txt",
                                     "wait, this isn't lorem ipsum"))
    output_simple_results(write_file("calculator", "pkg/morelorem.txt",
                                     "lorem ipsum dolor sit amet"))
    output_simple_results(write_file("calculator", "/tmp/temp.txt",
                                     "this should not be allowed"))


def test_read_file():
    output_simple_results(get_file_content("calculator", "main.py"))
    output_simple_results(get_file_content("calculator", "pkg/calculator.py"))
    output_simple_results(get_file_content("calculator", "/bin/cat"))
    output_simple_results(get_file_content(
        "calculator", "pkg/does_not_exist.py"))


def test_run_code():
    output_simple_results(run_python_file("calculator", "main.py"))
    output_simple_results(run_python_file("calculator", "main.py", ["3 + 5"]))
    output_simple_results(run_python_file("calculator", "tests.py"))
    output_simple_results(run_python_file("calculator", "../main.py"))
    output_simple_results(run_python_file("calculator", "nonexistent.py"))
    output_simple_results(run_python_file("calculator", "lorem.txt"))


if __name__ == "__main__":
    test_run_code()
