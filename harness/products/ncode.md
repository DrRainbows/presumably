# nCode

From HBK (Hottinger Brüel & Kjær).

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (test data), and 5, analysis.
- **Memory for:** measured load histories, material fatigue data, and the predicted life computed from them.
- **Engine:** fatigue calculation: counting the load cycles in a measured signal, and from the stresses in a structural model predicting how many repetitions a part will survive.
- **Speak to it:** its programs, in which an analysis is drawn as a flow of connected blocks, with scripting in Python.
- **Unlike its family:** its output is a report about the future: this part will crack after so many cycles. The answer is only as good as the measured loads, the material data and the method chosen.

## Made because

It began in Sheffield, England, in 1982. Things break from repeated loading long before they break from a single overload, and predicting when takes measured service loads and material tests. Vehicle and machine makers needed that as routine software, tied to both their test data and their structural models.

## The six things

Basis is everything here: which load measurement, which material curve, which method, which safety factor. A life figure quoted without them cannot be judged.

## Probes

None. Not installed here. Read the family file.
