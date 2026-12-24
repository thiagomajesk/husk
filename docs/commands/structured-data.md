# Structured data

## convert

Convert JSON, JSON Lines, YAML, TOML, CSV, or XML to JSON or JSON Lines. Husk infers the input format from the extension and uses the same representation as the corresponding reader. CSV becomes rows of fields and XML becomes tag names. JSON Lines output emits one record per top-level array element, or one record for a single value.

~~~text
husk convert [--from <format>] <file> --to <format>
~~~

**Options**

- `--from <format>` — Choose the input format explicitly. Required for standard input.
- `--to <format>` — Choose `json` or `jsonl` for the output. Required.

**Example**

~~~sh
husk --allow-read=data convert data/config.yaml --to json
~~~

## csv

Read a UTF-8 CSV file as a JSON array of rows, respecting quoted fields. Use `headers` to return just the first row. Pagination applies when reading all rows.

~~~text
husk csv [--limit <n>] [--offset <n>] <file> [headers]
~~~

**Options**

- `--limit <n>` — Return up to `<n>` results after the offset.
- `--offset <n>` — Skip `<n>` results before applying the limit.

**Example**

~~~sh
husk --allow-read=data csv data/users.csv headers
~~~

## json

Print a JSON document or use `get` to select a value by path. For example, `items.0.name` selects the first item’s name. Use `validate` to return `true` for a valid document.

~~~text
husk json <file>
husk json <file> get <key>
husk json <file> validate
~~~

**Example**

~~~sh
husk --allow-read=data json data/config.json get server.port
~~~

## jsonl

Read one JSON value per nonblank line and return a JSON array. Husk validates every record, including those outside the requested page, and reports the line number of a malformed record.

~~~text
husk jsonl [--limit <n>] [--offset <n>] <file>
~~~

**Options**

- `--limit <n>` — Return at most this many results.
- `--offset <n>` — Skip this many results first.

**Example**

~~~sh
printf '%s\n' '{"id":1}' '{"id":2}' | husk jsonl - --limit 1
~~~

## toml

Read a TOML document as JSON. Use `get` with a dotted path such as `servers.0.host` to select a value. Array indexes start at zero. Use `validate` to return `true` for a valid document.

~~~text
husk toml <file>
husk toml <file> get <key>
husk toml <file> validate
~~~

**Example**

~~~sh
husk --allow-read=data toml data/config.toml get server.port
~~~

## xml

Return opening and self-closing tag names as a JSON array in document order. Husk preserves namespace prefixes and repeated names.

~~~text
husk xml [--limit <n>] [--offset <n>] <file>
~~~

**Options**

- `--limit <n>` — Return up to `<n>` results after the offset.
- `--offset <n>` — Skip `<n>` results before applying the limit.

**Example**

~~~sh
husk --allow-read=data xml data/feed.xml --limit 10
~~~

## yaml

Read one YAML document as JSON. Use `get` with dotted keys and zero-based indexes or `validate` to check the document. Husk supports scalar keys, sequences, and mappings up to 64 levels deep and returns scalars as strings.

~~~text
husk yaml <file>
husk yaml <file> get <key>
husk yaml <file> validate
~~~

**Example**

~~~sh
husk --allow-read=data yaml data/config.yaml get server.port
~~~
