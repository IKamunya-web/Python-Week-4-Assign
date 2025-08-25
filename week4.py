# Ask the user for file names
in_name = input("Enter the name of the file to read: ").strip()
out_name = input("Enter the name of the new file to save to: ").strip()
# Show menu for modifications
print("\nChoose a transformation:")
print("1) Convert text to UPPERCASE")
print("2) Convert text to lowercase")
print("3) Add line numbers")
print("4) Replace a word")
choice = input("Enter 1, 2, 3, or 4: ").strip()

try:
    # Try to open the input file
    with open(in_name, "r") as f:
        data = f.read()

    # Apply chosen modification
    if choice == "1":
        result = data.upper()
    elif choice == "2":
        result = data.lower()
    elif choice == "3":
        lines = data.splitlines()
        result = "\n".join(f"{i+1}: {line}" for i, line in enumerate(lines))
    elif choice == "4":
        old_word = input("Enter the word to replace: ")
        new_word = input("Enter the new word: ")
        result = data.replace(old_word, new_word)
    else:
        print(" Invalid choice, defaulting to UPPERCASE.")
        result = data.upper()

    # Write to the output file
    with open(out_name, "w") as f:
        f.write(result)

    # Print a success message
    print(f"\nSuccess! The modified content has been saved in '{out_name}'.")

except FileNotFoundError:
    print(" Error: The input file was not found. Please check the name and try again.")
except PermissionError:
    print("Error: You don't have permission to read/write that file.")
except IsADirectoryError:
    print(" Error: You entered a folder name, not a file name.")
except Exception as e:
    print(" Unexpected error:", e)