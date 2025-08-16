def counter_app():
    count = 0
    print("Simple Counter App")
    print("Commands: 'inc' to increment, 'dec' to decrement, 'reset' to reset, 'q' to quit.")

    while True:
        print(f"\nCurrent count: {count}")
        command = input("Enter command: ").lower()

        if command == 'inc':
            count += 1
        elif command == 'dec':
            count -= 1
        elif command == 'reset':
            count = 0
        elif command == 'q':
            print("Goodbye!")
            break
        else:
            print("Invalid command. Try again.")

counter_app()

