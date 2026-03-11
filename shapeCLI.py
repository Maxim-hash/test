from storage.shapeStorage import ShapeStorage
from factory import PointFactory, SegmentFactory, CircleFactory, SquareFactory
import os

class ShapeCLI:
    def __init__(self):
        self.storage = ShapeStorage()
        self.creator = {
            "point": PointFactory(),
            "segment": SegmentFactory(),
            "circle": CircleFactory(),
            "square": SquareFactory()
        }

    def clear_console(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        self.print_command_list()

    def print_command_list(self):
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

    def run(self):
        self.print_command_list()
        while True:

            command = input(">> ").split()

            if not command:
                continue

            cmd = command[0].lower()
            args = command[1:]

            try:

                if cmd in self.creator.keys():
                    shape = self.creator[cmd].create_shape(*args)
                    self.storage.add_shape(shape)

                elif cmd == "list":
                    self.storage.list_shapes()

                elif cmd == "delete":

                    if not args:
                        print("delete <id>")
                        continue

                    self.storage.remove_shape(args[0])

                elif cmd == "exit":
                    break
                elif cmd == "clear":
                    self.clear_console()

                else:
                    print("Unknown command")
            except Exception:
                print("Invalid input")