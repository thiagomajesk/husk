// Keep platform-specific volume APIs and struct layouts behind one narrow ABI.
#include <stdint.h>
#ifdef _WIN32
#include <windows.h>
int husk_space(const char *path, uint64_t *out) {
    WCHAR wide[32768];
    ULARGE_INTEGER available;
    if (!MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, path, -1, wide, 32768) ||
        !GetDiskFreeSpaceExW(wide, &available, NULL, NULL)) return 0;
    *out = available.QuadPart;
    return 1;
}
#else
#include <sys/statvfs.h>
int husk_space(const char *path, uint64_t *out) {
    struct statvfs volume;
    if (statvfs(path, &volume) != 0) return 0;
    *out = (uint64_t)volume.f_bavail * volume.f_frsize;
    return 1;
}
#endif
