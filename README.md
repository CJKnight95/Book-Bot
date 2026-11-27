# BookBot

BookBot is my first [Boot.dev](https://www.boot.dev) project.

BookBot is a tool that counts the total words in a text file. It also counts
every character in the file and lists them from most used to least used.

## Usage

Open a terminal, move to the folder where the program is located, and run:

```
python3 main.py <path_to_book>
```

For example:

```
python3 main.py books/frankenstein.txt
```

## Sample Output

```
============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt...
----------- Word Count ----------
Found 75767 total words
--------- Character Count -------
e: 44538
t: 29493
a: 25894
...
============= END ===============
```
