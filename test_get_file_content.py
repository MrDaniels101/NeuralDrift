from functions.get_file_content import get_file_content

def main():

    lorem_result =  get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(lorem_result)}")
    print(f"lorem.txt truncated: {'truncated at' in lorem_result}")
    print()


    cases = [
        ("calculator", "main.py"),
        ("calculator", "pkg/calculator.py"),
        ("calculator", "/bin/cat"),
        ("calculator", "pkg/does_not_exist.py")
    ]

    for workingdir, filepath in cases:
        print(f"---{filepath}---")
        print(get_file_content(workingdir, filepath))
        print()

    
if __name__ == "__main__":
    main()