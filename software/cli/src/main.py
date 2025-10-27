# Capillary Isoelectric Focusing Machine CLI

import sys

def main():
    print("Welcome to the Capillary Isoelectric Focusing Machine CLI!")
    print("Available commands:")
    print("1. start - Start the machine")
    print("2. stop - Stop the machine")
    print("3. status - Get the current status of the machine")
    print("4. help - Show this help message")

    while True:
        command = input("Enter command: ").strip().lower()
        
        if command == "start":
            start_machine()
        elif command == "stop":
            stop_machine()
        elif command == "status":
            get_status()
        elif command == "help":
            show_help()
        elif command == "exit":
            print("Exiting CLI. Goodbye!")
            sys.exit(0)
        else:
            print("Unknown command. Type 'help' for a list of commands.")

def start_machine():
    print("Starting the Capillary Isoelectric Focusing Machine...")

def stop_machine():
    print("Stopping the Capillary Isoelectric Focusing Machine...")

def get_status():
    print("The machine is currently running.")

def show_help():
    print("Available commands:")
    print("1. start - Start the machine")
    print("2. stop - Stop the machine")
    print("3. status - Get the current status of the machine")
    print("4. help - Show this help message")
    print("5. exit - Exit the CLI")

if __name__ == "__main__":
    main()