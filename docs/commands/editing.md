# Editing

## append

Add the supplied text to the end of a file without adding a newline. If the file is missing, Husk creates it.

~~~text
husk append <file> <text>
~~~

**Example**

~~~sh
husk --allow-read=notes --allow-write=notes append notes/draft ' more'
~~~

## edit

Apply several line replacements in one write. Supply a JSON array of objects with `start`, `end`, and `text`. Each range follows the rules for [splice](#splice) and refers to the original file. Put ranges in ascending order. An overlap or out-of-bounds range rejects the entire edit.

~~~text
husk edit <file> <edits>
~~~

**Example**

~~~sh
printf '%s\n' '[{"start":1,"end":1,"text":"Revised title"}]' | husk --allow-read=notes --allow-write=notes/draft edit notes/draft -
~~~

## format

Reformat a file in place and end it with a newline. Husk parses files ending in `.toml` as TOML and all other files as JSON.

~~~text
husk format <file>
~~~

**Example**

~~~sh
husk --allow-read=data --allow-write=data --dry-run format data/config.json
~~~

## insert

Insert text before a line in a UTF-8 file and add a trailing newline. Line numbers start at one. To append, choose the line immediately after the last one.

~~~text
husk insert <file> <line> <text>
~~~

**Example**

~~~sh
husk --allow-read=notes --allow-write=notes insert notes/draft 1 Title
~~~

## patch

Apply a unified diff to the UTF-8 file you specify. Husk checks each hunk’s position and surrounding text before writing. Filenames in the diff headers never select the target.

~~~text
husk patch <diff> <target>
~~~

**Example**

~~~sh
husk --allow-read=notes --allow-write=notes/draft patch notes/change.diff notes/draft
~~~

## replace

Replace a literal string in a UTF-8 file. By default, the search text must be nonempty and occur exactly once. An empty replacement deletes the match.

~~~text
husk replace [--all] <file> <old> <new>
~~~

**Options**

- `--all` — Replace every non-overlapping occurrence.

**Example**

~~~sh
husk --allow-read=notes --allow-write=notes replace notes/draft Hello Welcome
~~~

## splice

Replace an inclusive range of lines in a UTF-8 file. Line numbers start at one. Pass an empty string to delete the range. A nonempty replacement inherits the last replaced line’s terminator unless you supply a final newline.

~~~text
husk splice <file> <start>:<end> <text>
~~~

**Example**

~~~sh
husk --allow-read=notes --allow-write=notes/draft splice notes/draft 1:1 'Revised title'
~~~

## truncate

Set a file’s length in bytes. Shortening discards the trailing bytes. Extending fills the new space with zero bytes.

~~~text
husk truncate <file> <bytes>
~~~

**Example**

~~~sh
husk --allow-read=notes --allow-write=notes --dry-run truncate notes/draft 0
~~~

## write

Create or overwrite a file with literal text, without adding a newline. Omit the text to copy raw bytes from standard input.

~~~text
husk write <file> [<text>]
~~~

**Example**

~~~sh
husk --allow-write=notes write notes/draft 'Hello, Husk'
~~~
