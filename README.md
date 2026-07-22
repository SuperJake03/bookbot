# BookBot

A simple command-line tool written in Python that analyzes a text file (like a book) and reports word count and letter frequency. This was my first [Boot.dev](https://www.boot.dev) project!

## Features

- **Word count** — counts the total number of words in a text file
- **Character frequency** — counts occurrences of every character (case-insensitive), then reports the count for each letter, sorted from most to least frequent

## Requirements

- Python 3

## Usage

Run the script, passing the path to a text file as an argument:

```bash
python3 main.py <path_to_book>
```

### Example

```bash
python3 main.py books/frankenstein.txt
```

```
============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt...
----------- Word Count ----------
Found 78535 total words
--------- Character Count -------
e: 43371
t: 30322
a: 28309
...
============= END ===============
```

If no file path is provided, BookBot prints usage instructions and exits.

## Project structure

```
.
├── main.py     # Entry point: reads the file, runs the analysis, prints the report
└── stats.py    # Word counting, character counting, and sorting logic
```

## How it works

- `get_book_text` reads the entire contents of the given file into a string.
- `get_num_words` splits the text on whitespace and counts the resulting words.
- `get_num_chars` walks every character in the text, lowercases it, and tallies occurrences in a dictionary.
- `sort_dict` converts that dictionary into a list of `{"char": ..., "num": ...}` entries and sorts it in descending order by count.
- `main.py` prints only alphabetic characters from the sorted results, skipping punctuation, whitespace, and digits.
