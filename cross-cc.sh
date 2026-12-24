#!/usr/bin/env bash
# Blood 0.0.21 sends compiled objects to the linker in a response file.
# Keep Clang for IR compilation, and let Zig supply the target linker and libc.
set -eu
# Use Zig target headers when compiling the disk-space adapter.
if [[ " $* " == *space.c* ]]; then
    opts=()
    for arg in "$@"; do
        case "$arg" in --|--target=*|-fms-runtime-lib=*|-march=*|-mcpu=*) ;; *) opts+=("$arg");; esac
    done
    exec zig cc -target "$ZIG_TARGET" "${opts[@]}"
fi
[[ $1 == @* ]] || exec clang "$@"
args=()
for arg in "$@"; do
    case "$arg" in
        --target=*) ;;
        -Wl,/*|-fms-runtime=*|-llegacy_stdio_definitions|-lmsvcrt|-lucrt|-lvcruntime|-lsynchronization) ;;
        -Wl,-z,nopack-relative-relocs|-Wl,--push-state|-Wl,--pop-state|-Wl,--as-needed) ;;
        *) args+=("$arg") ;;
    esac
done
if [[ $ZIG_TARGET == x86_64-windows-gnu ]]; then
    # Supply the MSVC floating-point marker and Win8 synchronization imports
    # missing from the MinGW default libraries.
    tmp=$(mktemp -d)
    trap 'rm -rf "$tmp"' EXIT
    printf "LIBRARY api-ms-win-core-synch-l1-2-0.dll\nEXPORTS\nWaitOnAddress\nWakeByAddressSingle\nWakeByAddressAll\n" > "$tmp/sync.def"
    zig dlltool -m i386:x86-64 -d "$tmp/sync.def" -l "$tmp/sync.lib"
    echo "int _fltused = 0x9875;" | clang --target=x86_64-pc-windows-msvc -x c -c - -o "$tmp/marker.obj"
    args+=("$tmp/sync.lib" "$tmp/marker.obj" -Wl,--stack,8388608 -s)
fi
zig cc -target "$ZIG_TARGET" "${args[@]}"
