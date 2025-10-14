from functions.get_files_info import get_files_info
from functions.write_file import write_file


def output_results(directory, output):
    output_dir = directory
    if directory == "." or directory is None:
        output_dir = "current"
    else:
        output_dir = f"'{directory}'"

    print(f"Result for {output_dir} directory:")
    print(f"{output}")
    print("")


def output_write_results(output):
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
    output_write_results(write_file("calculator", "lorem.txt",
                                    "wait, this isn't lorem ipsum"))
    output_write_results(write_file("calculator", "pkg/morelorem.txt",
                                    "lorem ipsum dolor sit amet"))
    output_write_results(write_file("calculator", "/tmp/temp.txt",
                                    "this should not be allowed"))


if __name__ == "__main__":
    test_write_files()
