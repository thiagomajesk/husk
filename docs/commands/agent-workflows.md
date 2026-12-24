# Agent workflows

## batch

Run a JSON array of argument lists in order inside one workspace. Each list starts with a command name followed by string arguments. Later steps can read files created by earlier steps. The result is a JSON array in execution order containing text, structured values, or write receipts.

Supply 1 to 128 steps. Pass grants to the outer invocation. Each step must supply its inputs explicitly. Use `capabilities` to check which commands support batching.

Husk reads the plan even in `--check` and `--explain` modes to validate each step. A failed step discards all staged changes. After all steps succeed, Husk applies host changes in order. An operating system failure during that final phase can leave partial changes. Use `--dry-run` to preview the entire plan in memory.

~~~text
husk batch <plan>
~~~

**Example**

~~~sh
printf '%s\n' '[["write","note","hello"],["cat","note"]]' | husk batch -
~~~

## capabilities

Return a JSON array describing each command’s name, operands, flags, permission categories, standard input support, and availability in a batch. Use `--explain` with concrete arguments to resolve the exact paths.

~~~text
husk capabilities
~~~

**Example**

~~~sh
husk capabilities
~~~

## changes

Compare a saved snapshot with the current workspace. Use the same root and filters as the original scan. The result groups paths under `added`, `modified`, and `removed`. Changes to content or entry kind count as modifications. Timestamps are ignored.

~~~text
husk changes [--depth <n>] [--hidden] [--exclude <glob>] <snapshot> [<path>]
~~~

**Options**

- `--depth <n>` — Descend up to this many levels, counting immediate children as level one. Defaults to 64.
- `--hidden` — Include dot-prefixed entries.
- `--exclude <glob>` — Skip matching names and their subtrees.

**Example**

~~~sh
husk --allow-read=src changes - src < before.json
~~~

## snapshot

Capture a [manifest](filesystem.md#manifest) together with its root and filters. Save the JSON outside the scanned directory so the snapshot itself stays out of future comparisons.

~~~text
husk snapshot [--depth <n>] [--hidden] [--exclude <glob>] [<path>]
~~~

**Options**

- `--depth <n>` — Descend up to this many levels, counting immediate children as level one. Defaults to 64.
- `--hidden` — Include dot-prefixed entries.
- `--exclude <glob>` — Skip matching names and their subtrees.

**Example**

~~~sh
husk --allow-read=src snapshot src > before.json
~~~
