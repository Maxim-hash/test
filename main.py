from storage.shapeStorage import ShapeStorage
from factory import PointFactory, SegmentFactory, CircleFactory, SquareFactory

def clear_console():
    import os
    os.system('cls' if os.name == 'nt' else 'clear')
    print_command_list()

def print_command_list():
    command_list = {
        "point": "point <x> <y>",
        "segment": "segment <x1> <y1> <x2> <y2>",
        "circle": "circle <x> <y> <radius>",
        "square": "square <x> <y> <side_length>",
        "list": "list",
        "delete": "delete <id>",
        "exit": "exit",
        "clear": "clear"
    }
    print("Available commands:")
    for cmd, usage in command_list.items():
        print(f"{cmd}: {usage}")

def main():
    storage = ShapeStorage()
    creator = {
        "point": PointFactory(),
        "segment": SegmentFactory(),
        "circle": CircleFactory(),
        "square": SquareFactory()
    }
    print_command_list()
    while True:

        command = input(">> ").split()

        if not command:
            continue

        cmd = command[0]
        args = command[1:]

        try:

            if cmd in creator.keys():
                shape = creator[cmd].create_shape(*args)
                storage.add_shape(shape)

            elif cmd == "list":
                storage.list_shapes()

            elif cmd == "delete":

                if not args:
                    print("delete <id>")
                    continue

                storage.remove_shape(args[0])

            elif cmd == "exit":
                break
            elif cmd == "clear":
                clear_console()

            else:
                print("Unknown command")
        except Exception:
            print("Invalid input")


if __name__ == "__main__":
    main()
