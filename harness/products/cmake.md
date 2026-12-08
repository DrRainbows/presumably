# CMake

Open source, from Kitware.

## Status

Checked in part on 2026-11-26 against CMake 3.30.1 installed here: the commands marked (seen here) exist. No project was configured. The rest was recalled the same day and is known well.

## At a glance

- **Family:** 8, making (the software factory).
- **Memory for:** how a C or C++ project is built: its targets, their sources, what each links to, and the choices made for one build folder.
- **Engine:** it reads `CMakeLists.txt` and writes build files for another tool, then drives that tool. Its companion CTest runs the tests.
- **Speak to it:** its command line, and a file interface made for other programs.
- **Unlike its family:** it does not build. It generates the input for whatever does, on each platform, which is why most C and C++ projects that must build everywhere use it.

## What it holds

- **`CMakeLists.txt`,** in the repository: the targets and their relations.
- **`CMakeCache.txt`,** in the build folder: what was chosen and found for this build (the compiler, the options, the paths).
- **`CMakePresets.json`:** named sets of choices.
- **`compile_commands.json`,** on request: the exact compiler command for each file.

**Ask the tool what it holds:** place a query file under `<build>/.cmake/api/v1/query` and read the reply. `cmake -E capabilities` lists what can be asked: the code model, the cache, the files read, the toolchains (seen here).

## Speak to it

- `cmake -S . -B build` configures; `cmake --build build` builds (seen here in the help); `ctest --test-dir build` tests; `cmake --install build` installs.
- `cmake --help-command-list` lists every command of its language (seen here).

Things an agent gets wrong:

- **The stale cache.** A default changed in `CMakeLists.txt` does not replace a value already in `CMakeCache.txt`. When a build behaves as if an edit was ignored, this is the usual reason.
- **Building inside the source folder.**
- **Treating the build folder as source.** Everything in it is derived.

## Same thing elsewhere

The list of outside libraries is here and again in a package manager's file.

## Probes

```probes
cmake --version => cmake version
ctest --version => ctest version
cmake --help => --build
cmake -E capabilities => fileApi
cmake --help-command-list => target_link_libraries
```
