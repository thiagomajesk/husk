#!/bin/sh
# Exercise the shipped CLI against disposable host files.
set -eu
unset HUSK_PERMISSION_SET
bin="$(pwd)/dist/husk"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/work" "$tmp/work/src" "$tmp/work/out"
cd "$tmp/work"
printf hello > src/input
printf secret > ../private

reject() {
    if "$bin" "$@" > "$tmp/stdout" 2> "$tmp/stderr"; then
        echo "unexpected success: $*" >&2
        exit 1
    fi
    test -s "$tmp/stderr"
}

"$bin" mkdir docs | grep -F '"storage":"memory"'
test ! -e docs
reject -c 'mkdir docs'
reject cat src/input
test "$("$bin" --allow-read=src/input cat src/input)" = hello
reject --allow-read=src write src/input overwrite
reject --allow-write=src cat src/input
reject --allow-write=src rm src/input
reject --allow-delete=src cat src/input
reject --root . --allow-read=src rm src/input
reject --root . --allow-write=. mkdir docs '|' echo
test ! -e docs
"$bin" --allow-read=./src --allow-write=./out cp src/input out/copy
cmp src/input out/copy
"$bin" --allow-read=src cp src/input memory
test ! -e memory
"$bin" --allow-write=out write out/copy updated
"$bin" --allow-write=out write outside local
test ! -e outside
test "$(cat out/copy)" = updated
"$bin" --root . --allow-write=docs --dry-run mkdir docs | grep -F '"dry_run":true'
test ! -e docs
"$bin" --allow-write=docs mkdir docs
"$bin" --root . --allow-read=out --allow-delete=out --allow-write=docs --dry-run mv out/copy docs/file
test ! -e docs/file
test -f out/copy
reject --allow-read=out --allow-delete=out mv out/copy memory
"$bin" --root . --allow-read=out --allow-delete=out --allow-write=docs mv out/copy docs/file
test ! -e out/copy
test "$(cat docs/file)" = updated
"$bin" --allow-read=docs ls docs | grep -F '"name":"file","kind":"file","size":7'
"$bin" --allow-delete=docs rm docs/file
"$bin" --allow-delete=docs rm docs
test ! -e docs
printf 'a\000b' > binary
"$bin" --allow-write=out write out/binary < binary
cmp binary out/binary
"$bin" --allow-write=out write 'out/a; mkdir injected' literal
test -f 'out/a; mkdir injected'
test ! -e injected

ln -s ../private link
ln -s .. escape
ln ../private hard
reject --root . --allow-read=. cat link
reject --root . --allow-write=. write link changed
reject --root . --allow-write=. write hard changed
reject --root . --allow-read=. cat escape/private
reject --root . --allow-write=. mkdir escape/unwanted
reject --root . --allow-delete=. rm escape/private
reject --allow-read=../private ls
test ! -e ../unwanted
test "$(cat ../private)" = secret
test "$(cat src/input)" = hello
reject -P ls
cat > husk.json <<'JSON'
{
  "permissions": {
    "default": {"read":["src"]},
    "agent": {"read":["src","out"], "write":["out"], "delete":["out"]},
    "all": {"read":["."], "write":["."], "delete":["."]}
  }
}
JSON
cp husk.json "$tmp/policy"
test "$("$bin" --root . ls)" = '[]'
"$bin" --root . write sandbox-only hello | grep -F '"storage":"memory"'
test ! -e sandbox-only
reject cat src/input
test "$("$bin" -P cat src/input)" = hello
reject -P write src/input changed
reject -P=missing cat src/input
reject -P= ls
reject -P --allow-write=. write src/input changed
reject -P --permission-set=agent ls
"$bin" --permission-set=agent cp src/input out/profile
test "$("$bin" -P=agent cat out/profile)" = hello
"$bin" -P=agent --dry-run rm out/profile
test -f out/profile
mkdir other other/src
printf other > other/src/input
printf broken > other/husk.json
test "$("$bin" --root other -P cat src/input)" = other
(
    export HUSK_PERMISSION_SET=agent
    test "$("$bin" cat src/input)" = hello
    "$bin" write out/profile updated
    test "$("$bin" cat out/profile)" = updated
    "$bin" rm out/profile
    test ! -e out/profile
    reject -P=all ls
    reject --allow-write=. write src/input changed
    reject --root other cat src/input
    reject --in data ../private cat data
    reject --out data ../other write data changed
)
reject --check -P=all write husk.json broken
reject --root .. -P=all write work/husk.json broken
reject -P=all write husk.json broken
reject -P=all mv husk.json old.json
reject -P=all cp src/input husk.json
reject -P=all rm husk.json
cmp husk.json "$tmp/policy"
printf broken > husk.json
reject -P ls
test "$("$bin" ls)" = '[]'
echo 'Host checks passed'
