#!/bin/sh
set -eu
mkdir -p dist
blood build --release --opt z --lto full -o dist/husk
if [ "${1:-}" = --cross ]; then
    export BLOOD_CC="$PWD/cross-cc.sh"
    ZIG_TARGET=aarch64-linux-gnu blood build --release --opt z --target aarch64-unknown-linux-gnu -o dist/husk-aarch64-linux-gnu
    ZIG_TARGET=aarch64-macos blood build --release --opt z --target aarch64-apple-darwin -o dist/husk-aarch64-macos
    ZIG_TARGET=x86_64-windows-gnu blood build --release --opt z --target x86_64-pc-windows-msvc -o dist/husk-windows-x64.exe
fi
