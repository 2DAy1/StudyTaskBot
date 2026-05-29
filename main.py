from handlers.command_handler import handle_command


def main():
    print("StudyTaskBot started.")
    print("Type 'help' to see available commands.")

    while True:
        command = input("Enter command: ").strip().lower()

        if command == "exit":
            print("Goodbye.")
            break

        handle_command(command)


if __name__ == "__main__":
    main()
