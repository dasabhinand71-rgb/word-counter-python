#Assignment_countwords
#07/12/2026
#Abhinand Das
"""
Program Description: This program reads a text file, counts the occurrences of each word,
                     and displays the results. It handles punctuation removal and exception
                     handling for file operations and dictionary access.
                     
                     The program demonstrates the use of sets, dictionaries, and list 
                     comprehensions while implementing proper error handling.
Author: [Your Last Name, Your First Name]
Date: 2026-07-12
"""

def get_file_name():
    """
    Prompts the user to enter the file name.
    
    Returns:
        string: The file name entered by the user
    """
    return input("Enter the name of the input file: ")


def read_file(file_name):
    """
    Opens the file in read mode and extracts all words into a list.
    Cleans up punctuation at the end of each word using list comprehension.
    
    Parameters:
        file_name (string): The name of the file to read
    
    Returns:
        list of string: All words from the file with trailing punctuation removed
    
    Note: We only remove punctuation at the end to preserve words like 
          "don't" where the apostrophe is internal
    """
    try:
        with open(file_name, 'r') as file:
            # Read the entire file content
            content = file.read()
        
        # Split the content into individual words (splits on whitespace)
        words = content.split()
        
        # Clean punctuation from the end of each word
        # We're using rstrip to only remove characters at the end of the string
        cleaned_words = [word.rstrip(',!?.') for word in words]
        
        return cleaned_words
        
    except FileNotFoundError:
        # Re-raise to be handled in main
        raise


def setup_word_dictionary(list_of_string):
    """
    Creates a dictionary with each unique word as a key and 0 as initial value.
    
    Parameters:
        list_of_string (list): List of all words from the file
    
    Returns:
        dict: Dictionary with unique words as keys and 0 as initial values
    
    Note: Converting to a set automatically removes duplicates, giving us
          only unique words to use as dictionary keys.
    """
    # Get unique words by converting the list to a set
    unique_words = set(list_of_string)
    
    # Create dictionary comprehension: each unique word maps to 0
    # This ensures every possible word in the file has a valid key
    word_counter = {word: 0 for word in unique_words}
    
    return word_counter


def count_words(list_of_string, word_counter):
    """
    Counts the occurrence of each word and updates the dictionary values.
    
    Parameters:
        list_of_string (list): List of all words from the file (with duplicates)
        word_counter (dict): Dictionary with words as keys and 0 as initial values
    
    Returns:
        None (the dictionary is modified in place)
    
    Note: We iterate through the original list (with duplicates) and 
          increment the counter for each occurrence. Since setup_word_dictionary
          initialized every possible word, we'll never encounter a KeyError.
    """
    # Loop through each word in the original list
    for word in list_of_string:
        # Increment the count for this word
        # This is safe because setup_word_dictionary added all unique words as keys
        word_counter[word] += 1


def display_results(word_counter):
    """
    Displays each unique word with its occurrence count in a formatted table.
    
    Parameters:
        word_counter (dict): Dictionary with words and their counts
    
    Returns:
        None (prints results to the console)
    
    Note: We sort the words alphabetically for easier reading, and use
          dynamic spacing to handle words of any length.
    """
    print("\nWords and Occurrences")
    print("-" * 50)
    
    # Find the longest word to determine column width dynamically
    # This prevents any word from being cut off, even long ones like "mail-carrying"
    max_word_length = max((len(word) for word in word_counter.keys()), default=0)
    # Add some padding for readability (2 extra spaces)
    column_width = max_word_length + 4
    
    # Sort the dictionary items by word for alphabetical display
    sorted_words = sorted(word_counter.items())
    
    # Display each word and its count with proper alignment
    for word, count in sorted_words:
        # Left-align the word and right-align the count for clean formatting
        print(f"{word:<{column_width}} {count:>5}")


def main():
    """
    Main function that orchestrates the program flow.
    
    This function ties all the other functions together in the correct sequence
    and handles any exceptions that might occur during execution.
    """
    try:
        # Step 1: Get the file name from the user
        file_name = get_file_name()
        print(f"Attempting to read file: {file_name}")  # Helpful feedback
        
        # Step 2: Read the file and clean the words
        words_list = read_file(file_name)
        print(f"Successfully read {len(words_list)} words from the file")
        
        # Step 3: Setup the dictionary with unique words (all initialized to 0)
        word_dictionary = setup_word_dictionary(words_list)
        print(f"Found {len(word_dictionary)} unique words in the file")
        
        # Step 4: Count the occurrences of each word
        count_words(words_list, word_dictionary)
        
        # Step 5: Display the results
        display_results(word_dictionary)
        
    except FileNotFoundError:
        print("Error: The specified file could not be found.")
        print("Please check that:")
        print("  - The file name is spelled correctly")
        print("  - The file exists in the current directory")
        print("  - You have permission to read the file")
        
    except KeyError as e:
        # While our implementation shouldn't trigger this (since setup_word_dictionary
        # initializes all keys), we catch it to fulfill the assignment requirement
        # and handle cases where someone passes an uninitialized dictionary
        print(f"Error: A key error occurred while accessing the dictionary.")
        print(f"The problematic key was: {e}")
        print("This might happen if the dictionary wasn't properly initialized with all word keys.")
        
    except Exception as e:
        # Catch any other unexpected errors
        print(f"An unexpected error occurred: {e}")
        print("Please check your input file and try again.")


# Program entry point - this ensures the program runs only when executed directly
# (not when imported as a module)
if __name__ == "__main__":
    main()
