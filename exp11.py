import os
import string
from collections import Counter

# --- (Optional) Setup: Creating a sample input.txt file for testing ---
sample_text = """Python is easy.
Python is powerful.
Python is useful."""

if not os.path.exists('input.txt'):
    with open('input.txt', 'w') as f:
        f.write(sample_text)
# ---------------------------------------------------------------------

# Main Script for Question 3
input_filename = 'input.txt'
output_filename = 'word_frequency.txt'

# Read the file and process the text
with open(input_filename, 'r') as file:
    text = file.read()

# Convert to lowercase and split into words
words = text.lower().split()

# Remove punctuation from each word (e.g., "easy." becomes "easy")
clean_words = [word.strip(string.punctuation) for word in words]

# Count the frequencies using Python's built-in Counter
word_counts = Counter(clean_words)

# Save the frequencies to the output file
with open(output_filename, 'w') as file:
    for word, count in word_counts.items():
        file.write(f"{word}: {count}\n")

print(f"Word frequencies successfully written to {output_filename}")