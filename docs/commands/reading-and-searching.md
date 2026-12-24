# Reading and searching

## cat

Print a UTF-8 file exactly as stored, preserving its line endings.

~~~text
husk cat <file>
~~~

**Example**

~~~sh
husk --allow-read=README.md cat README.md
~~~

## diff

Compare two UTF-8 files and print a unified diff that `patch` can apply. Husk groups changes into a single hunk. Identical files produce no output.

~~~text
husk diff [--context <n>] <old> <new>
~~~

**Options**

- `--context <n>` — Include `<n>` surrounding lines. Default 3.

**Example**

~~~sh
husk --allow-read=notes diff notes/draft notes/final --context 2
~~~

## file

Identify a file by its contents and return `kind` and `encoding` as JSON. Husk checks PNG, JPEG, PDF, ZIP, gzip, and ELF signatures, then tests for UTF-8 text. Other data is classified as binary.

~~~text
husk file <file>
~~~

**Example**

~~~sh
husk --allow-read=README.md file README.md
~~~

## grep

Search a file or directory for a literal substring. The search starts at the workspace root by default and skips files containing null bytes or invalid UTF-8. Each JSON match includes the path, matching text, and surrounding lines in `before` and `after`. The `line` field is null unless you use `--line-numbers`.

~~~text
husk grep [--depth <n>] [--hidden] [--exclude <glob>]
          [--limit <n>] [--offset <n>] [--ignore-case]
          [--line-numbers] [--context <n>] <text> [<path>]
~~~

**Options**

- `--depth <n>` — Descend up to `<n>` levels. Immediate children are level 1. Default 64.
- `--hidden` — Include entries whose names begin with a dot.
- `--exclude <glob>` — Skip matching basenames and their subtrees. Use `*` for any sequence and `?` for one character.
- `--limit <n>` — Return up to `<n>` results after the offset.
- `--offset <n>` — Skip `<n>` results before applying the limit.
- `--ignore-case` — Ignore case for ASCII letters.
- `--line-numbers` — Include original one-based line numbers.
- `--context <n>` — Include `<n>` surrounding lines. Default 0, maximum 100.

**Example**

~~~sh
husk --allow-read=src grep namespace src --line-numbers --context 1 --limit 3
~~~

## head

Print the first ten lines of a UTF-8 file. Use `-n` to change the count. The offset and limit apply to the selected lines.

~~~text
husk head [-n <n>] [--line-numbers] [--limit <n>]
          [--offset <n>] <file>
~~~

**Options**

- `-n <n>` — Number of lines, default 10.
- `--line-numbers` — Include original one-based line numbers.
- `--limit <n>` — Return up to `<n>` results after the offset.
- `--offset <n>` — Skip `<n>` results before applying the limit.

**Example**

~~~sh
husk --allow-read=README.md head README.md -n 5
~~~

## read

Print an inclusive range of lines from a UTF-8 file. Line numbers start at one, so `3:5` selects lines three through five. Reading stops at the end of the file.

~~~text
husk read [--line-numbers] [--limit <n>] [--offset <n>] <file> <start>:<end>
~~~

**Options**

- `--line-numbers` — Include original one-based line numbers.
- `--limit <n>` — Return up to `<n>` results after the offset.
- `--offset <n>` — Skip `<n>` results before applying the limit.

**Example**

~~~sh
husk --allow-read=src read src/main.blood 1:12 --line-numbers
~~~

## strings

Extract runs of printable ASCII characters (codes 32 through 126) from any file. Print each run on its own line.

~~~text
husk strings [--limit <n>] [--offset <n>] [-n <n>] <file>
~~~

**Options**

- `--limit <n>` — Return up to `<n>` results after the offset.
- `--offset <n>` — Skip `<n>` results before applying the limit.
- `-n <n>` — Minimum length, default 4.

**Example**

~~~sh
husk --allow-read=README.md strings README.md -n 8 --limit 4
~~~

## tail

Print the last ten lines of a UTF-8 file in their original order. Use `-n` to change the count. The offset and limit apply to the selected lines.

~~~text
husk tail [-n <n>] [--line-numbers] [--limit <n>]
          [--offset <n>] <file>
~~~

**Options**

- `-n <n>` — Number of lines, default 10.
- `--line-numbers` — Include original one-based line numbers.
- `--limit <n>` — Return up to `<n>` results after the offset.
- `--offset <n>` — Skip `<n>` results before applying the limit.

**Example**

~~~sh
husk --allow-read=README.md tail README.md -n 5
~~~

## wc

Count lines, words, and bytes in a UTF-8 file and return the counts as JSON. Whitespace separates words. The last line counts even without a final newline.

~~~text
husk wc <file>
~~~

**Example**

~~~sh
husk --allow-read=README.md wc README.md
~~~
