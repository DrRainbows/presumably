# Yocto

The Yocto Project. Open source.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 8, making (the software factory).
- **Memory for:** how the whole operating system of a device is built from source: every component, where its source comes from, how it is built, and its license.
- **Engine:** a build tool that fetches, patches, compiles and assembles thousands of components into one image.
- **Speak to it:** its command line.
- **Unlike its family:** the output is a complete Linux for one device, with a matching kit for developers and a list of every component with its version and license. Most products that run Linux inside are built this way. A build takes hours.

## What it holds

- **Recipes,** one per component, naming the source by exact revision or checksum.
- **Layers:** folders of recipes and changes from the chip maker, the board maker and the product team, stacked in an order.
- **Configuration** for the machine and the distribution.
- **Outputs:** the image, the developers' kit, the manifest of licenses, and a bill of materials for the software.

## Speak to it

- `bitbake -e <recipe>` prints every variable and where each value was set. Many layers can change one variable, and this is the only sure way to see the result.
- `bitbake-layers show-layers` lists the layers.
- `bitbake -g <image>` writes the dependency graph.

Things an agent gets wrong: mixing layers made for different releases.

## Patterns frozen in

G4 (who said it, when, on what basis), for a whole operating system. C17 (template and choices), in the layers.

## Probes

None. Not installed here.
