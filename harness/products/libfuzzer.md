# libFuzzer

Part of the LLVM compiler project.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every option below is a lead.

## At a glance

- **Family:** 10, checking (finding inputs that break it). Open source.
- **Memory for:** as [AFL++](afl.md): a folder of inputs worth keeping and a file for each crash.
- **Engine:** the same guided search, built into the program under test so it runs very fast.
- **Speak to it:** you write one small function, the fuzz target, and the compiler builds the fuzzer around it.
- **Unlike its family:** its fuzz target became the common form. Fuzzers for other languages copy it, and the large public fuzzing service is built on it.

## Made because

Google engineers added it to the compiler in 2015 so that fuzzing a library needed only a few lines of code and a compiler flag. The original is now maintained without new development, while its interface lives on in its successors.

## What it holds

- **A fuzz target:**

      int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size) {
        parse(data, size);
        return 0;
      }

- **A corpus folder** of inputs, and `crash-<hash>` files.

## The six things

A fuzz target is an ask stated as a property over all inputs: for any bytes at all, this function shall not crash or corrupt memory. That is a different kind of ask from a test with one expected answer.

## Speak to it

Build with the compiler's fuzzer and sanitizer options, then run the program with the corpus folder as its argument. Run with `-runs=0` to replay the corpus without searching, which makes every past finding a regression test.

## Without it

As AFL++.

## Probes

None. Not installed here.
