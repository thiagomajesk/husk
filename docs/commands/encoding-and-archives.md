# Encoding and archives

Use a separate output path when encoding, decoding, or creating an archive.

## base64

Encode a file as Base64 text or decode Base64 with `--decode`. Decoded text must be UTF-8 for display. Use `--output` to save binary data.

~~~text
husk base64 [--decode] [--output <file>] <file>
~~~

**Options**

- `--decode` — Decode the input instead of encoding it.
- `--output <file>` — Write the result to `<file>`. Grant write access to persist it.

**Example**

~~~sh
husk --allow-read=notes base64 notes/draft
~~~

## gzip

Compress a file to a sibling with the suffix `.gz`, or decompress it with `--decode` to a file with the suffix `.out`. Use `--output` to choose another destination. The original file stays intact.

~~~text
husk gzip [--decode] [--output <file>] <file>
~~~

**Options**

- `--decode` — Decode the input instead of encoding it.
- `--output <file>` — Write the result to `<file>`. Grant write access to persist it.

**Example**

~~~sh
husk --allow-read=README.md --allow-write=README.md.gz gzip README.md
~~~

## hash

Print the SHA-256 checksum of a file as hexadecimal text.

~~~text
husk hash <file>
~~~

**Example**

~~~sh
husk --allow-read=README.md hash README.md
~~~

## hex

Encode a file as hexadecimal text or decode hexadecimal with `--decode`. Use `--output` for decoded bytes that are not valid UTF-8.

~~~text
husk hex [--decode] [--output <file>] <file>
~~~

**Options**

- `--decode` — Decode the input instead of encoding it.
- `--output <file>` — Write the result to `<file>`. Grant write access to persist it.

**Example**

~~~sh
husk --allow-read=notes hex notes/draft
~~~

## tar

Create a TAR archive from a file or directory, or extract one into a new directory. Directory archives include hidden entries and store paths relative to the source. Extraction defaults to the archive name followed by `.out`.

~~~text
husk tar create <archive> <source>
husk tar extract <archive> [<dir>]
~~~

**Examples**

~~~sh
husk --allow-read=notes --allow-write=notes.tar tar create notes.tar notes
~~~

~~~sh
husk --allow-read=notes.tar --allow-write=restored tar extract notes.tar restored
~~~

## unzip

Extract a ZIP archive into a new directory. The default destination is the archive name followed by `.out`. Husk checks each entry’s path before writing.

~~~text
husk unzip <archive> [<dir>]
~~~

**Example**

~~~sh
husk --allow-read=notes.zip --allow-write=restored unzip notes.zip restored
~~~

## zip

Create a ZIP archive from a file or directory. For a directory, Husk includes hidden entries and stores paths relative to that directory.

~~~text
husk zip <archive> <source>
~~~

**Example**

~~~sh
husk --allow-read=notes --allow-write=notes.zip zip notes.zip notes
~~~
