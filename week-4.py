# File Handling + Error Handling Assignment
# Week 4 - Kerandi

def process_file():
    # Step 1: Ask the user for the input filename
    input_file = input("Enter the filename to read: ")

    try:
        # Step 2: Try opening and reading the file
        with open(input_file, 'r') as f:
            content = f.read()

        # Step 3: Modify content (example: convert to uppercase)
        modified_content = content.upper()

        # Step 4: Ask for an output filename
        output_file = input("Enter the filename to save modified content: ")

        # Step 5: Write the modified content to a new file
        with open(output_file, 'w') as f:
            f.write(modified_content)

        print(f"✅ File processed successfully!")
        print(f"Modified content has been written to '{output_file}'.")

    # --- Error Handling Section ---
    except FileNotFoundError:
        print(f"❌ Error: The file '{input_file}' was not found.")
    except PermissionError:
        print(f"❌ Error: You don’t have permission to access '{input_file}'.")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")


# Run the program
process_file()
