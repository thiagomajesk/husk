# System information

## date

Print the current time in seconds since the Unix epoch. Use `--utc` for an RFC 3339 timestamp.

~~~text
husk date [--utc]
~~~

**Options**

- `--utc` — Format the timestamp as RFC 3339 in UTC.

**Example**

~~~sh
husk --allow-sys=date date --utc
~~~

## df

Print the number of bytes available to the current user on the volume containing the workspace. Use `--root` to select a different volume.

~~~text
husk df
~~~

**Example**

~~~sh
husk --allow-sys=df df
~~~

## env

Print the value of one environment variable. An unset variable produces an error.

~~~text
husk env <name>
~~~

**Example**

~~~sh
husk --allow-env=PATH env PATH
~~~

## sleep

Wait for a whole number of milliseconds or seconds, up to one day. Use a duration such as `250ms` or `2s`. The command prints `done` after waiting or `skipped` during a dry run.

~~~text
husk sleep <duration>
~~~

**Example**

~~~sh
husk sleep 10ms
~~~

## uname

Print the operating system and CPU architecture separated by a space.

~~~text
husk uname
~~~

**Example**

~~~sh
husk --allow-sys=uname uname
~~~

## which

Look up a native executable by name on `PATH` and print its resolved path. The lookup fails if the executable is missing.

~~~text
husk which <program>
~~~

**Example**

~~~sh
husk --allow-sys=which which git
~~~
