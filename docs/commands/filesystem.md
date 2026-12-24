# Filesystem

## basename

Print the last component of a relative path. For example, `src/main.blood` becomes `main.blood`.

~~~text
husk basename <path>
~~~

**Example**

~~~sh
husk basename src/main.blood
~~~

## cp

Copy one file to a new location. Give the full destination filename, including any extension.

~~~text
husk cp <src> <dst>
~~~

**Example**

~~~sh
husk --allow-read=README.md --allow-write=copy.md cp README.md copy.md
~~~

## dirname

Print the parent directory of a relative path. A top-level name such as `README.md` returns `.`.

~~~text
husk dirname <path>
~~~

**Example**

~~~sh
husk dirname src/main.blood
~~~

## du

Add up the sizes of files under a path and return the total in bytes. Omit the path to measure the workspace.

~~~text
husk du [--depth <n>] [--hidden] [--exclude <glob>] [<path>]
~~~

**Options**

- `--depth <n>` — Descend up to `<n>` levels. Immediate children are level 1. Default 64.
- `--hidden` — Include entries whose names begin with a dot.
- `--exclude <glob>` — Skip matching basenames and their subtrees. Use `*` for any sequence and `?` for one character.

**Example**

~~~sh
husk --allow-read=src du src --depth 3
~~~

## exists

Return `true` if the path exists in the workspace or `false` if it is missing. Both results count as success.

~~~text
husk exists <path>
~~~

**Example**

~~~sh
husk --allow-read=README.md exists README.md
~~~

## find

Search a directory tree and return matching paths as a JSON array. The search starts at the workspace root by default. Name patterns match the last component of each path.

~~~text
husk find [--depth <n>] [--hidden] [--exclude <glob>]
          [--limit <n>] [--offset <n>] [--name <glob>]
          [--type <kind>] [--ignore-case] [<dir>]
~~~

**Options**

- `--depth <n>` — Descend up to `<n>` levels. Immediate children are level 1. Default 64.
- `--hidden` — Include entries whose names begin with a dot.
- `--exclude <glob>` — Skip matching basenames and their subtrees. Use `*` for any sequence and `?` for one character.
- `--limit <n>` — Return up to `<n>` results after the offset.
- `--offset <n>` — Skip `<n>` results before applying the limit.
- `--name <glob>` — Match a basename using `*` and `?` wildcards. Quote the pattern in your shell.
- `--type <kind>` — Select `file` or `dir`.
- `--ignore-case` — Ignore case for ASCII letters.

**Example**

~~~sh
husk --allow-read=src find src --name '*.blood' --limit 10
~~~

## glob

Match workspace paths against a quoted pattern. Within a name, `*` matches any sequence and `?` matches one character. A whole `**` component matches zero or more directories. The search starts at the directory before the first wildcard and returns a JSON array of paths.

~~~text
husk glob [--depth <n>] [--hidden] [--exclude <glob>] [--limit <n>] [--offset <n>] <pattern>
~~~

**Options**

- `--depth <n>` — Descend up to this many levels, counting immediate children as level one. Defaults to 64.
- `--hidden` — Include dot-prefixed entries.
- `--exclude <glob>` — Skip matching names and their subtrees.
- `--limit <n>` — Return at most this many results.
- `--offset <n>` — Skip this many results first.

**Example**

~~~sh
husk --allow-read=src glob 'src/**/*.blood'
~~~

## ls

List the immediate children of a directory, including hidden entries. The default is the workspace root. Each entry in the name-sorted JSON array includes its name, kind, and size in bytes.

~~~text
husk ls [<dir>]
~~~

**Example**

~~~sh
husk --allow-read=src ls src
~~~

## manifest

List files and directories as a JSON array in breadth-first order. Each entry includes its path, kind, size in bytes, and SHA-256 digest. Directories have an empty digest. Omit the path to start at the workspace root.

~~~text
husk manifest [--depth <n>] [--hidden] [--exclude <glob>] [<path>]
~~~

**Options**

- `--depth <n>` — Descend up to this many levels, counting immediate children as level one. Defaults to 64.
- `--hidden` — Include dot-prefixed entries.
- `--exclude <glob>` — Skip matching names and their subtrees.

**Example**

~~~sh
husk --allow-read=src manifest src
~~~

## mkdir

Create a directory inside an existing parent directory.

~~~text
husk mkdir <dir>
~~~

**Example**

~~~sh
husk --allow-write=notes mkdir notes
~~~

## mv

Move or rename a file. To move a file on disk, grant read and delete access to the source and write access to a different destination.

~~~text
husk mv <src> <dst>
~~~

**Example**

~~~sh
husk --allow-read=notes --allow-write=notes --allow-delete=notes mv notes/draft notes/final
~~~

## pwd

Print `/`, the working directory inside the workspace.

~~~text
husk pwd
~~~

**Example**

~~~sh
husk pwd
~~~

## realpath

Convert a relative path to an absolute workspace path beginning with `/`. The path can refer to a file that does not exist yet.

~~~text
husk realpath <path>
~~~

**Example**

~~~sh
husk realpath ./src/main.blood
~~~

## rm

Remove one file or empty directory.

~~~text
husk rm <path>
~~~

**Example**

~~~sh
husk --allow-delete=notes/draft --dry-run rm notes/draft
~~~

## stat

Return a JSON object with the entry’s workspace path in `name`, its `kind`, and its `size` in bytes.

~~~text
husk stat <path>
~~~

**Example**

~~~sh
husk --allow-read=README.md stat README.md
~~~

## touch

Create an empty file or update an existing file’s timestamp while preserving its contents. The parent directory must exist.

~~~text
husk touch <file>
~~~

**Example**

~~~sh
husk --allow-write=notes.txt touch notes.txt
~~~

## tree

List entries one directory level at a time, starting at the workspace root or a directory you choose. The JSON array contains full workspace paths and sorts entries within each directory.

~~~text
husk tree [--depth <n>] [--hidden] [--exclude <glob>]
          [--limit <n>] [--offset <n>] [<dir>]
~~~

**Options**

- `--depth <n>` — Descend up to `<n>` levels. Immediate children are level 1. Default 64.
- `--hidden` — Include entries whose names begin with a dot.
- `--exclude <glob>` — Skip matching basenames and their subtrees. Use `*` for any sequence and `?` for one character.
- `--limit <n>` — Return up to `<n>` results after the offset.
- `--offset <n>` — Skip `<n>` results before applying the limit.

**Example**

~~~sh
husk --allow-read=src tree src --depth 2
~~~
