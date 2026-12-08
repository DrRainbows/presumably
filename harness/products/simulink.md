# Simulink

From MathWorks. It runs inside [MATLAB](matlab.md).

## Status

Checked in part on 2026-11-26 against Simulink 10.4 in MATLAB R2021b, installed on this machine. The lines marked (seen here) come from opening and running the example model `vdp`, which ships with the product, without the window. The rest is recalled.

## At a glance

- **Family:** 5, detailed design and analysis (dynamics, control and simulation).
- **Memory for:** a dynamic system as a diagram of blocks joined by signals, in a hierarchy of subsystems.
- **Engine:** numerical integration of the diagram over time, and generation of code for a controller from the same diagram.
- **Speak to it:** MATLAB commands. The model file can also be unzipped and read.
- **Unlike its family:** the standard tool for designing control systems and embedded algorithms in vehicles and aircraft. For many of them the diagram is the design, and the software on the controller is generated from it.

## Made because

Released in 1990 so that control engineers could draw the block diagrams they already sketched on paper and run them. Car and aircraft makers then built their development process around testing the model before the hardware existed, and generating the code.

## What it holds

- **Model file** (`.slx`): a zip archive. The copy examined here contained `simulink/systems/system_root.xml` and related files for the diagram, and `metadata/coreProperties.xml` for its properties (seen here).
- **Blocks,** each with a path such as `vdp/Constant`, a type, and parameters. The example had 14 (seen here).
- **Model settings:** the solver, the stop time, and many more. The example's solver was `VariableStepAuto` and its stop time 20 (seen here).
- **Signals** between blocks; **subsystems;** references to other model files and to libraries.
- **Data dictionaries** and workspace variables that block parameters refer to by name.
- With further toolboxes: requirements linked to blocks, tests, coverage of the model, and state machines.

**Ask the tool what it holds:** `load_system('<model>')`, then `find_system('<model>', 'Type', 'Block')` lists every block, and `get_param(<block>, 'BlockType')` and `get_param('<model>', 'Solver')` read their settings (seen here).

## The six things

None in the diagram. Where the requirements toolbox is used, a block can carry a link to the requirement it implements and a test a link to what it verifies, which is the chain of family 3 brought into the design tool.

## Speak to it

`out = sim('<model>', 'StopTime', '1')` runs a model and returns an object of class `Simulink.SimulationOutput` (seen here). `close_system('<model>', 0)` closes without saving.

Things an agent gets wrong:

- Reading a block's parameter as a number when it is the name of a variable defined somewhere else (recalled).
- Opening a model in an older release than the one that saved it (recalled).
- Editing the XML inside the file. Read it; change the model through commands.

## Same thing elsewhere

The same controller exists as this model, as generated code, as a description in a design document, and often as a block in the architecture tool above it.

## Hollow use

- A model nobody but its author can follow: hundreds of blocks on one level, signals unnamed.
- Generated code patched by hand, so the model no longer describes what runs.
- Requirements links added in bulk before an audit.

## Without it

The diagram is a record. Simulation is computation. What stays: evidence, acceptable to a certifier, that the generated code does what the model does.

## Probes

None of its own. A probe that starts MATLAB is in the MATLAB file; the commands above were run by hand on the date given.
