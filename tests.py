from functions.get_files_info import get_files_info


def output_results(directory, output):
    output_dir = directory
    if directory == "." or directory is None:
        output_dir = "current"
    else:
        output_dir = f"'{directory}'"

    print(f"Result for {output_dir} directory:")
    print(f"{output}")
    print("")


def test():
    test1 = get_files_info("calculator", ".")
    output_results(".", test1)

    test2 = get_files_info("calculator", "pkg")
    output_results("pkg", test2)

    test3 = get_files_info("calculator", "/bin")
    output_results("/bin", test3)

    test4 = get_files_info("calculator", "../")
    output_results("../", test4)


if __name__ == "__main__":
    test()
