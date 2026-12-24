# Flags

~~~text
husk [global-options] <command> [command-options] [<operand>...]
~~~

Brackets mark optional arguments. Replace placeholders such as `<file>` with your own values, omitting the angle brackets.

## Pipelines

Use `-` in the input position to read standard input. Each invocation has its own workspace. The shell passes stdout to the next command. Use [batch](commands/agent-workflows.md#batch) to share files across steps.

~~~sh
printf 'pear\napple\npear\n' | husk sort - | husk uniq -
husk --allow-read=src glob 'src/**/*.blood' | husk json - get 0
~~~

For `diff` and `join`, either input can be `-`. For `edit`, `changes`, and `patch`, use it for the edits, snapshot, or diff. Omit the text argument to pipe bytes into `write`. Use `./-` for a literal file named `-`. The `stdin` field in [capabilities](commands/agent-workflows.md#capabilities) identifies pipeable commands.

## Global options

Place global options before the command. Choose at most one of `--check`, `--explain`,
or `--dry-run`. Explicit file grants are repeatable. A permission set
replaces explicit grants and transfer options.

~~~sh
husk --json --max-bytes 1024 --allow-read=README.md head README.md -n 3
husk --allow-read=src grep namespace src --line-numbers --limit 5
~~~

| Option | Behavior |
| --- | --- |
| `--json` | Encode plain text as a JSON string. Structured results and receipts retain their existing shape. |
| `--max-bytes <n>` | Fail if stdout would exceed `<n>` bytes, including the final newline. The check runs before host writes. |
| `--check` | Validate arguments and grants, reading a policy file when selected. |
| `--explain` | Show logical file, environment and system effects before authorization. |
| `--dry-run` | Simulate writes in memory, preview exports and skip waits. |
| `--root <dir>` | Set the workspace base directory (default: current directory). |
| `--allow-read=<path>` | Grant reads and directory listings. |
| `--allow-write=<path>` | Grant file writes and directory creation. |
| `--allow-delete=<path>` | Grant removal of files and empty directories. |
| `--allow-env=<name>` | Grant access to one environment variable. |
| `--allow-sys=<command>` | Authorize a system query by name. |
| `-P` | Use the default permission set in husk.json. |
| `-P=<name>` | Select one named set. Long form `--permission-set=<name>`. |
| `--in <name> <file>` | Import a copy of `<file>` as `<name>` in memory. Repeatable. |
| `--out <name> <file>` | Export `<name>` to a new host file after success. |
| `--help` | List commands and global options. Short form `-h`. |

## Command flags

Place these after the command. Values can follow a space or an equals
sign. Use nonnegative integers for counts. Pagination selects results
after filtering. Use a standalone `--` to end flag parsing.

| Flag | Commands |
| --- | --- |
| `--all` | [`replace`](commands/editing.md#replace) |
| `--context <n>` | [`diff`](commands/reading-and-searching.md#diff), [`grep`](commands/reading-and-searching.md#grep) |
| `--decode` | [`base64`](commands/encoding-and-archives.md#base64), [`gzip`](commands/encoding-and-archives.md#gzip), [`hex`](commands/encoding-and-archives.md#hex) |
| `--depth <n>` | [`changes`](commands/agent-workflows.md#changes), [`du`](commands/filesystem.md#du), [`find`](commands/filesystem.md#find), [`glob`](commands/filesystem.md#glob), [`grep`](commands/reading-and-searching.md#grep), [`manifest`](commands/filesystem.md#manifest), [`snapshot`](commands/agent-workflows.md#snapshot), [`tree`](commands/filesystem.md#tree) |
| `--exclude <glob>` | [`changes`](commands/agent-workflows.md#changes), [`du`](commands/filesystem.md#du), [`find`](commands/filesystem.md#find), [`glob`](commands/filesystem.md#glob), [`grep`](commands/reading-and-searching.md#grep), [`manifest`](commands/filesystem.md#manifest), [`snapshot`](commands/agent-workflows.md#snapshot), [`tree`](commands/filesystem.md#tree) |
| `--from <format>` | [`convert`](commands/structured-data.md#convert) |
| `--hidden` | [`changes`](commands/agent-workflows.md#changes), [`du`](commands/filesystem.md#du), [`find`](commands/filesystem.md#find), [`glob`](commands/filesystem.md#glob), [`grep`](commands/reading-and-searching.md#grep), [`manifest`](commands/filesystem.md#manifest), [`snapshot`](commands/agent-workflows.md#snapshot), [`tree`](commands/filesystem.md#tree) |
| `--ignore-case` | [`find`](commands/filesystem.md#find), [`grep`](commands/reading-and-searching.md#grep), [`sort`](commands/text-processing.md#sort), [`uniq`](commands/text-processing.md#uniq) |
| `--limit <n>` | [`csv`](commands/structured-data.md#csv), [`cut`](commands/text-processing.md#cut), [`find`](commands/filesystem.md#find), [`glob`](commands/filesystem.md#glob), [`grep`](commands/reading-and-searching.md#grep), [`head`](commands/reading-and-searching.md#head), [`join`](commands/text-processing.md#join), [`jsonl`](commands/structured-data.md#jsonl), [`nl`](commands/text-processing.md#nl), [`read`](commands/reading-and-searching.md#read), [`sort`](commands/text-processing.md#sort), [`strings`](commands/reading-and-searching.md#strings), [`tail`](commands/reading-and-searching.md#tail), [`tree`](commands/filesystem.md#tree), [`uniq`](commands/text-processing.md#uniq), [`xml`](commands/structured-data.md#xml) |
| `--line-numbers` | [`grep`](commands/reading-and-searching.md#grep), [`head`](commands/reading-and-searching.md#head), [`read`](commands/reading-and-searching.md#read), [`tail`](commands/reading-and-searching.md#tail) |
| `--name <glob>` | [`find`](commands/filesystem.md#find) |
| `--offset <n>` | [`csv`](commands/structured-data.md#csv), [`cut`](commands/text-processing.md#cut), [`find`](commands/filesystem.md#find), [`glob`](commands/filesystem.md#glob), [`grep`](commands/reading-and-searching.md#grep), [`head`](commands/reading-and-searching.md#head), [`join`](commands/text-processing.md#join), [`jsonl`](commands/structured-data.md#jsonl), [`nl`](commands/text-processing.md#nl), [`read`](commands/reading-and-searching.md#read), [`sort`](commands/text-processing.md#sort), [`strings`](commands/reading-and-searching.md#strings), [`tail`](commands/reading-and-searching.md#tail), [`tree`](commands/filesystem.md#tree), [`uniq`](commands/text-processing.md#uniq), [`xml`](commands/structured-data.md#xml) |
| `--output <file>` | [`base64`](commands/encoding-and-archives.md#base64), [`gzip`](commands/encoding-and-archives.md#gzip), [`hex`](commands/encoding-and-archives.md#hex) |
| `--reverse` | [`sort`](commands/text-processing.md#sort) |
| `--to <format>` | [`convert`](commands/structured-data.md#convert) |
| `--type <kind>` | [`find`](commands/filesystem.md#find) |
| `--utc` | [`date`](commands/system-information.md#date) |
| `-d <sep>` | [`cut`](commands/text-processing.md#cut) |
| `-f <n>` | [`cut`](commands/text-processing.md#cut) |
| `-l <n>` | [`split`](commands/text-processing.md#split) |
| `-n <n>` | [`head`](commands/reading-and-searching.md#head), [`strings`](commands/reading-and-searching.md#strings), [`tail`](commands/reading-and-searching.md#tail) |
