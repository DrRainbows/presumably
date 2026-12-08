# OSATE

The Open Source AADL Tool Environment, from the Software Engineering Institute at Carnegie Mellon. AADL is the Architecture Analysis and Design Language, standard SAE AS5506.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 4, architecture and system models. Open source.
- **Memory for:** the architecture of an embedded computer system: threads and processes, the processors, memories and buses they run on, and which software is bound to which hardware.
- **Engine:** analysis of the instantiated system: end-to-end latency along a flow, processor and bus load, weight and power budgets, and fault propagation.
- **Speak to it:** text files in the AADL language, edited in an Eclipse-based tool.
- **Unlike its family:** the language has exact meanings for timing (period, deadline, execution time, how a thread is dispatched), so the model can be analysed and the answers are numbers.

## Made because

The language grew out of avionics research in the 1990s and became a standard in 2004. Integrating avionics software late, on the real hardware, kept producing timing and resource faults that cost the most to fix. The idea behind the language and this tool is to integrate virtually: describe the software and the hardware precisely enough to find those faults by analysis before anything is built. United States Army aviation programs have been its main sponsor.

## What it holds

- **Component types and implementations** in fixed categories: software (process, thread, subprogram, data), platform (processor, memory, bus, device), and composite (system).
- **Features:** ports for data and events, and access to buses and data.
- **Connections, flows** (a named path from an input to an output, across components), and **modes.**
- **Properties** with units, such as `Period`, `Deadline`, `Compute_Execution_Time`, and bindings of software to hardware.
- **Annexes:** an error model for how faults arise and spread, and a behaviour annex.
- **An instance model,** generated from the declarations for one chosen system. Analyses run on the instance.

## Speak to it

The `.aadl` files are plain text and an agent can read and write them. Analyses are started from the tool. Whether they can be run without the screen is not known to the assistant.

## Patterns frozen in

C9 (try it early where it is cheap) and C8 (budgets for what is conserved), with a language strict enough to compute both. C6 (which definition, which unit) is built in: properties carry units.

## Hollow use

- Timing properties filled with guesses and never updated from measurements, so the analysis is exact about numbers nobody believes.
- An instance analysed once for a review.

## Without it

The text is a plain record already. The analyses are computation that can be written again. What stays is measured execution times from the real hardware, which only the world can report.

## Probes

None. Not installed here.
