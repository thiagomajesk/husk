# Text processing

## cut

Print one field from each line, leaving a blank line when the field is missing. Delimiters are literal. Use `csv` for quoted fields.

~~~text
husk cut [--limit <n>] [--offset <n>] [-d <sep>]
         [-f <n>] <file>
~~~

**Options**

- `--limit <n>` — Return up to `<n>` results after the offset.
- `--offset <n>` — Skip `<n>` results before applying the limit.
- `-d <sep>` — Split on `<sep>`, default tab.
- `-f <n>` — Select field `<n>` starting at 1. Default 1.

**Example**

~~~sh
husk --allow-read=data cut data/users.csv -d , -f 2
~~~

## echo

Print the arguments separated by spaces, followed by a newline.

~~~text
husk echo [<text>...]
~~~

**Example**

~~~sh
husk echo 'Hello, Husk!'
~~~

## join

Match rows from two CSV files by their first field. Each key in the right file must be unique. The JSON result follows the left file’s order and appends matching right-hand fields without repeating the key. Headers participate like any other row.

~~~text
husk join [--limit <n>] [--offset <n>] <left> <right>
~~~

**Options**

- `--limit <n>` — Return up to `<n>` results after the offset.
- `--offset <n>` — Skip `<n>` results before applying the limit.

**Example**

~~~sh
husk --allow-read=data join data/users.csv data/roles.csv
~~~

## nl

Prefix each line of a UTF-8 file with its original line number and a tab. Numbering starts at one before pagination.

~~~text
husk nl [--limit <n>] [--offset <n>] <file>
~~~

**Options**

- `--limit <n>` — Return up to `<n>` results after the offset.
- `--offset <n>` — Skip `<n>` results before applying the limit.

**Example**

~~~sh
husk --allow-read=README.md nl README.md --limit 5
~~~

## sort

Sort the lines of a UTF-8 file in ascending text order.

~~~text
husk sort [--limit <n>] [--offset <n>] [--ignore-case]
          [--reverse] <file>
~~~

**Options**

- `--limit <n>` — Return up to `<n>` results after the offset.
- `--offset <n>` — Skip `<n>` results before applying the limit.
- `--ignore-case` — Ignore case for ASCII letters.
- `--reverse` — Sort in descending order.

**Example**

~~~sh
husk --allow-read=data sort data/names.txt --ignore-case
~~~

## split

Divide a UTF-8 file into numbered parts, starting with `part-1`. Husk preserves line endings and writes the parts to a new directory. The default directory is the filename followed by `.out`.

~~~text
husk split [-l <n>] <file> [<dir>]
~~~

**Options**

- `-l <n>` — Write `<n>` lines per part, default 1000.

**Example**

~~~sh
husk --allow-read=data --allow-write=parts split data/names.txt parts -l 2
~~~

## tr

Translate ASCII characters from one set to the corresponding characters in another. Both sets must have the same length and can include ranges such as `a-z`. Read UTF-8 text from a file or standard input and preserve line endings.

~~~text
husk tr <from> <to> [<file>]
~~~

**Example**

~~~sh
husk --allow-read=data tr a-z A-Z data/names.txt
~~~

## uniq

Keep the first line in each run of adjacent duplicates. Sort the input first to group equal lines that appear in different places.

~~~text
husk uniq [--limit <n>] [--offset <n>] [--ignore-case] <file>
~~~

**Options**

- `--limit <n>` — Return up to `<n>` results after the offset.
- `--offset <n>` — Skip `<n>` results before applying the limit.
- `--ignore-case` — Ignore case for ASCII letters.

**Example**

~~~sh
husk --allow-read=data uniq data/names.txt --ignore-case
~~~
