# Sandbox

Each Husk command runs in a fresh workspace in memory. By default, files you
create disappear when the command exits. You can let a command read a file
from disk while keeping its output temporary, or grant write access to the
destination to save the result.

## Components

- **Host permissions.** Husk checks the command’s requested operations
  against the caller’s grants. Read, write, and delete access are separate.
- **In-memory workspace.** Husk loads the file contents and directory entries
  the command needs from permitted paths. The command works on that snapshot.
- **Staged changes.** Husk records changes in memory. Once the command
  succeeds, Husk applies authorized changes to disk. With `--dry-run`,
  Husk previews the changes and discards them.

For example, both commands below read the same host file. The destination
grant determines where the copy goes.

~~~sh
husk --allow-read=README.md cp README.md copy.md
# {"command":"cp","target":"copy.md","storage":"memory","dry_run":false}

husk --allow-read=README.md --allow-write=copy.md cp README.md copy.md
# {"command":"cp","target":"copy.md","storage":"host","dry_run":false}
~~~

The first copy disappears at exit. The second creates or replaces `copy.md`
on disk. Add `--dry-run` before `cp` to preview the same operation.

## Permissions

Set permissions in the calling application using [global options](flags.md#global-options). When an agent supplies command
arguments, keep the host paths and permission flags under caller control.

**`--root` selects a directory. Permissions come from grants.** For example,
`husk --root project --allow-read=src ls src` lists `project/src`.
With `--root project` alone, the workspace stays in memory. Repeat a grant
to cover several paths. Each grant applies to the named path and its
descendants. Use `.` for the whole workspace. Permissions add together.

Once a grant covers a path, Husk enforces the granted permissions. For
example, `--allow-read=husk-demo` lets you run `ls husk-demo`, while `rm husk-demo/note`
fails with `delete denied`. Add `--allow-delete=husk-demo/note` to allow removal
of that file.

Moving a host file requires read and delete access on the source and write
access on the destination. Use `cp` to bring a host file into temporary
memory while preserving the original.

## Reusable permission sets

Save related grants in `husk.json` in the caller's current directory.
Husk reads this file only when you select a set. Review it before opting in.

```json
{
  "permissions": {
    "default": { "read": ["."] },
    "agent": {
      "read": ["src", "husk-demo"],
      "write": ["husk-demo"],
      "delete": ["husk-demo/tmp"],
      "env": ["HOME"],
      "sys": ["uname"]
    }
  }
}
```

Use `-P` for `default`, or select a named set with `-P=NAME` or
`--permission-set=NAME`. Each set stands alone.

~~~sh
husk -P ls
husk -P=agent ls src
husk --permission-set=agent --dry-run mkdir husk-demo
~~~

For repeated calls, set `HUSK_PERMISSION_SET` in the agent's environment.
This example scopes the selection to a subshell.

~~~sh
(
  export HUSK_PERMISSION_SET=agent
  husk ls src
  husk mkdir husk-demo
  husk write husk-demo/note "Hello"
)
~~~

A selected set supplies the entire policy. Husk rejects additional grants,
imports, exports and other set selections. With a CLI selection, `--root`
changes the base for granted paths while `husk.json` stays in the caller's
current directory. An environment selection fixes both to that directory.

Keep the working directory, environment and policy file under the caller's
control. Husk reads the policy on each invocation and protects the active
file from modification through its commands. For an untrusted agent, have
the orchestrator launch Husk with a fixed environment and working directory.
A process that controls its own environment can unset the variable.

## Workspace paths

Use forward slashes for workspace paths. A leading `./` is allowed. Absolute
paths, parent steps, empty components, backslashes and colons are rejected.
Host access uses directory handles and refuses symlinks, special files and
multiply linked files as direct targets. Use a trusted base without nested
mounts or concurrent untrusted writers.

## Transfer individual files

`--in NAME HOST_FILE` imports a copy under a virtual name. Repeat it for
multiple files. `--out NAME HOST_FILE` exports one file after the command
succeeds and refuses an existing destination. These host paths are explicit
caller permissions independent of `--root`. The receipt describes the primitive
itself, so a memory operation can still produce a separate export.

~~~sh
husk --in input README.md --out copy example.md cp input copy
~~~

File content reads and stdin are limited to 8 MiB each. For untrusted workloads,
use the host runtime to isolate the process and limit total memory and CPU.

## Inspecting a command

~~~sh
husk --explain cp src/data.txt dist/result.txt
# {"effects":{"read":["src/data.txt"],"write":["dist/result.txt"],"delete":[],"env":[],"sys":[]},"network":false,"process":false}

husk --check --allow-read=src cat src/data.txt
husk --dry-run --allow-write=preview.txt write preview.txt "Hello"
~~~

Choose one mode. `--explain` reports the command's logical paths before
authorization, excluding caller imports and exports. `--check` validates
arguments and grants. Both modes require access to the plan for [batch](commands/agent-workflows.md#batch). `--dry-run` reads inputs and
simulates the command in memory, skipping host changes and exports. Host
permissions and destination conflicts can still prevent a real write.
Host changes take effect before export and persist if the export fails.


## Resource limits

File content imports, generated file writes and stdin are bounded to 8 MiB
per input or output. A batch allows up to 32 MiB each for staged file writes and combined output. Recursive commands walk at most 64 levels and accept
up to 20,000 entries and 32 MiB of loaded host data. ZIP and TAR creation
accept up to 4,096 entries. Extraction and splitting require a new output
directory and allow up to 4,096 generated entries and 32 MiB of output.
Husk validates member paths in memory before creating the destination on disk.
An OS failure during a multi-file write can leave partial output.

Search skips dot-prefixed entries by default. Archive creation includes
hidden files. Scope read grants to the data you intend to archive.
