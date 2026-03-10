import sys


def main():
    while True:
        sys.stdout.write("$ ")
        command=input()
        if command=="exit":
            break
        if command.startswith("echo"):
            text=command[5:].lstrip()
            print(text)
        elif command.startswith("type"):
            text=command[5:].lstrip()
            if text=="echo" or text=="exit" or text=="type":
                print(f"{text} is a shell builtin")
            else:
                print(f"{text} not found")
        else:
            print(f"{command}: command not found")


if __name__ == "__main__":
    main()
