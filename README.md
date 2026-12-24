# Husk

Husk gives agents portable filesystem, text, and data commands in a single
executable. Each command runs in a fresh [in-memory sandbox](docs/sandbox.md).
You choose which files, environment variables, and system information it can access.

## Commands

See [flags and syntax](docs/flags.md) for invocation details.

| Theme | Commands |
| --- | --- |
| **Filesystem** | [`basename`](docs/commands/filesystem.md#basename), [`cp`](docs/commands/filesystem.md#cp), [`dirname`](docs/commands/filesystem.md#dirname), [`du`](docs/commands/filesystem.md#du), [`exists`](docs/commands/filesystem.md#exists), [`find`](docs/commands/filesystem.md#find), [`glob`](docs/commands/filesystem.md#glob), [`ls`](docs/commands/filesystem.md#ls), [`manifest`](docs/commands/filesystem.md#manifest), [`mkdir`](docs/commands/filesystem.md#mkdir), [`mv`](docs/commands/filesystem.md#mv), [`pwd`](docs/commands/filesystem.md#pwd), [`realpath`](docs/commands/filesystem.md#realpath), [`rm`](docs/commands/filesystem.md#rm), [`stat`](docs/commands/filesystem.md#stat), [`touch`](docs/commands/filesystem.md#touch), [`tree`](docs/commands/filesystem.md#tree) |
| **Reading and searching** | [`cat`](docs/commands/reading-and-searching.md#cat), [`diff`](docs/commands/reading-and-searching.md#diff), [`file`](docs/commands/reading-and-searching.md#file), [`grep`](docs/commands/reading-and-searching.md#grep), [`head`](docs/commands/reading-and-searching.md#head), [`read`](docs/commands/reading-and-searching.md#read), [`strings`](docs/commands/reading-and-searching.md#strings), [`tail`](docs/commands/reading-and-searching.md#tail), [`wc`](docs/commands/reading-and-searching.md#wc) |
| **Editing** | [`append`](docs/commands/editing.md#append), [`edit`](docs/commands/editing.md#edit), [`format`](docs/commands/editing.md#format), [`insert`](docs/commands/editing.md#insert), [`patch`](docs/commands/editing.md#patch), [`replace`](docs/commands/editing.md#replace), [`splice`](docs/commands/editing.md#splice), [`truncate`](docs/commands/editing.md#truncate), [`write`](docs/commands/editing.md#write) |
| **Text processing** | [`cut`](docs/commands/text-processing.md#cut), [`echo`](docs/commands/text-processing.md#echo), [`join`](docs/commands/text-processing.md#join), [`nl`](docs/commands/text-processing.md#nl), [`sort`](docs/commands/text-processing.md#sort), [`split`](docs/commands/text-processing.md#split), [`tr`](docs/commands/text-processing.md#tr), [`uniq`](docs/commands/text-processing.md#uniq) |
| **Structured data** | [`convert`](docs/commands/structured-data.md#convert), [`csv`](docs/commands/structured-data.md#csv), [`json`](docs/commands/structured-data.md#json), [`jsonl`](docs/commands/structured-data.md#jsonl), [`toml`](docs/commands/structured-data.md#toml), [`xml`](docs/commands/structured-data.md#xml), [`yaml`](docs/commands/structured-data.md#yaml) |
| **Encoding and archives** | [`base64`](docs/commands/encoding-and-archives.md#base64), [`gzip`](docs/commands/encoding-and-archives.md#gzip), [`hash`](docs/commands/encoding-and-archives.md#hash), [`hex`](docs/commands/encoding-and-archives.md#hex), [`tar`](docs/commands/encoding-and-archives.md#tar), [`unzip`](docs/commands/encoding-and-archives.md#unzip), [`zip`](docs/commands/encoding-and-archives.md#zip) |
| **System information** | [`date`](docs/commands/system-information.md#date), [`df`](docs/commands/system-information.md#df), [`env`](docs/commands/system-information.md#env), [`sleep`](docs/commands/system-information.md#sleep), [`uname`](docs/commands/system-information.md#uname), [`which`](docs/commands/system-information.md#which) |
| **Agent workflows** | [`batch`](docs/commands/agent-workflows.md#batch), [`capabilities`](docs/commands/agent-workflows.md#capabilities), [`changes`](docs/commands/agent-workflows.md#changes), [`snapshot`](docs/commands/agent-workflows.md#snapshot) |
