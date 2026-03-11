import sys
import os
import subprocess


def main():
    while True:
        sys.stdout.write("$ ")
        command = input()

        if command == "exit":
            break

        if command.startswith("echo"):
            text = command[5:].lstrip()
            print(text)

        elif command.startswith("type"):
            text = command[5:].lstrip()

            if text == "echo" or text == "exit" or text == "type":
                print(f"{text} is a shell builtin")

            else:
                path_dirs = os.environ["PATH"].split(":")
                found = False

                for directory in path_dirs:
                    full_path = os.path.join(directory, text)

                    if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
                        print(f"{text} is {full_path}")
                        found = True
                        break

                if not found:
                    print(f"{text}: not found")

        else:
            parts = command.split()
            cmd = parts[0]
            args = parts[1:]

            path_dirs = os.environ["PATH"].split(":")
            found = False

            for directory in path_dirs:
                full_path = os.path.join(directory, cmd)

                if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
                    subprocess.run([full_path] + args)
                    found = True
                    break

            if not found:
                print(f"{cmd}: command not found")


if __name__ == "__main__":
    main()

