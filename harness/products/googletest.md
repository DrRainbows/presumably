# GoogleTest

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every option below is a lead.

## At a glance

- **Family:** 10, checking (software test frames). Open source.
- **Memory for:** tests of C++ code, compiled into a program that runs them and reports.
- **Speak to it:** the compiled test program's own options.
- **Unlike its family:** the usual choice for C++, including in embedded and safety-related code where it is paired with a coverage tool. It reminds the reader of disabled tests at the end of every run.

## Made because

Google released its internal C++ test library in 2008. C++ had no standard one, and a library that worked the same on every compiler and platform became the default.

## What it holds

- **Tests:** `TEST(Suite, Name) { EXPECT_EQ(a, b); }`. `EXPECT_` records a failure and goes on; `ASSERT_` stops the test.
- **Fixtures** (`TEST_F`), **parameterized tests** (`TEST_P`), and tests that expect the program to die.
- **A test whose name starts with `DISABLED_`** is compiled and not run, and the count of such tests is printed after every run.

## Speak to it

Run the test program with `--gtest_list_tests` to list without running; `--gtest_filter=<pattern>` to choose; `--gtest_output=xml:<file>` or `json:<file>` for a report; `--gtest_repeat=<n> --gtest_shuffle` to look for tests that pass only sometimes.

## Exits

`DISABLED_` is the accepted difference, and the tool keeps saying so.

## Without it

All of it.

## Probes

None. Not installed here.
