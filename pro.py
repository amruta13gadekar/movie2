import sys

# If user provides a string
if len(sys.argv) == 2:
    word = sys.argv[1]
    print("User provided string:")
else:
    # Default value
    word = "madam"
    print("No input given - using default string:")

# Palindrome check
if word == word[::-1]:
    print("The string is a Palindrome")
else:
    print("The string is NOT a Palindrome")
    
print("String entered:",word)