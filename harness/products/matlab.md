# MATLAB

From MathWorks.

## Status

Checked in part on 2026-11-26 against MATLAB R2021b (version 9.11), which is installed on this machine with some eighty toolboxes. The lines marked (seen here) come from running it without its window that day. The rest is recalled, and newer releases have added to it.

## At a glance

- **Family:** 5, detailed design and analysis (dynamics, control and simulation), and 10, as the workhorse for test data.
- **Memory for:** scripts, functions and data files, and whatever an engineer's analysis consists of: a trade study, a control design, the reduction of a test.
- **Engine:** numerical computing on matrices, with toolboxes for control, signals, optimization, statistics, aerospace and many other fields.
- **Speak to it:** its own language, run inside the program or from the command line with no window.
- **Unlike its family:** the common language of engineering calculation. A great deal of analysis that is not in a specialized tool is a MATLAB script on someone's computer.

## Made because

Written in the late 1970s by a professor of numerical analysis so that students could use matrix software without learning Fortran, and sold from 1984. Engineers adopted it because a calculation could be written nearly as it would be on paper and plotted at once.

## What it holds

- **Scripts and functions** (`.m`), **live scripts** (`.mlx`, text with results embedded), **data files** (`.mat`), and **figures** (`.fig`).
- **The workspace:** variables in memory, which vanish at exit unless saved.
- **The path:** the list of folders searched for functions. Which function a name refers to depends on it.
- **Toolboxes,** each licensed separately. `ver` lists what is installed (seen here).

## The six things

None. A script under version control has an author and a history. A number in a `.mat` file has nothing: not its unit, not its source.

## Speak to it

- `matlab -batch "<commands>"` runs commands with no window and returns (seen here). Each start took about twenty seconds, and on this machine printed a harmless error on exit.
- `which('<name>')` says which file a function name resolves to, and returns nothing if no such function is installed (seen here). Use it before assuming a toolbox function exists.

Things an agent gets wrong (seen here unless marked):

- Indices start at 1, not 0.
- A bare number is a double-precision value. `0.1 + 0.2 == 0.3` is false, unlike in a spreadsheet.
- A script behaves differently on another computer because of a different path or a missing toolbox (recalled).
- Code written for a newer release fails on an older one. This copy is from 2021.

## Same thing elsewhere

The numbers a script produces are pasted into a report or a slide, and from then on the two are unconnected.

## Hollow use

- A folder of scripts named with dates and initials.
- A result nobody can reproduce because the data file it was computed from was overwritten.
- Figures with no axis units.

## Used for what it was not made for

A database, a scheduler, an instrument controller, a user interface builder.

## Without it

Numerical computing is available in free languages. What stays is the checked toolbox for a specialized field, and the engineer who knows which calculation answers the question.

## Probes

```probes
matlab -batch "disp(version)" => R20
```
