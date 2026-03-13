import sys
import os
import subprocess


def parse(user_input):
    parts = user_input.split(maxsplit=1)
    return parts[0], parts[1] if len(parts) > 1 else None


def type_command(args):
    if not args:
        return

    command, _ = parse(args)
    if command in builtins:
        print(f"{command} is a shell builtin")
        return

    exec_path = get_exec_path(command)
    if exec_path:
        print(f"{command} is {exec_path}")
        return

    print(f"{command}: not found")
    return


def get_exec_path(command) -> str | None:
    for path in os.environ["PATH"].split(os.pathsep):
        file_path = os.path.join(path, command)
        if os.path.exists(file_path) and os.access(file_path, os.X_OK):
            return file_path
    return None


builtins = {
    "exit": lambda args: sys.exit(0),
    "echo": lambda args: print(args),
    "type": lambda args: type_command(args),
    "pwd": lambda args: print(os.getcwd()),
    "cd": lambda *args: os.chdir(args[0])
    if args and os.path.isdir(args[0])
    else print(f"cd: {args[0]}: No such file or directory"),
}


def main():
    while True:
        line = input("$ ")
        command, args = parse(line)
        function = builtins.get(command)
        if function:
            function(args)
            continue

        command_exec_path = get_exec_path(command)
        if command_exec_path:
            subprocess.run([command] + args.split())
            continue

        print(f"{command}: command not found")


if __name__ == "__main__":
    main()
