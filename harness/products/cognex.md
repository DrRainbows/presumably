# Cognex

Maker of machine vision systems: In-Sight cameras, the VisionPro software library, DataMan code readers.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (inspection of parts).
- **Memory for:** the inspection program on each camera, and for each part that passes it, a verdict and some measurements. Images are usually kept only for failures, if at all.
- **Engine:** finding a known shape in an image whatever its position and lighting, measuring, reading codes, and, with trained models, spotting defects nobody wrote a rule for.
- **Speak to it:** each camera sends its result to the line's controller over factory network protocols and can save images to a file server. Set-up is done in the vendor's program.
- **Unlike its family:** the checker is bolted to the production line and judges every part in a fraction of a second. Its smart cameras are programmed in a spreadsheet, each cell a vision tool.

## Made because

Founded in Massachusetts in 1981 by a university researcher in machine vision. Human inspectors tire and differ; a camera does neither and can check every part where a person samples. Electronics and vehicle factories, and later parcel sorting, were its markets.

## The six things

Per part: a verdict and a time. Which part it was is known only if a code was read. The basis of a pass, the image, is normally thrown away, so a later question about a shipped part cannot be answered from the inspection.

## Same thing elsewhere

The verdict goes to the line controller and from there, perhaps, to the factory's execution system. Counts stay on the camera. The inspection program is a file on the camera that often has no copy under version control.

## Hollow use

- A tool's threshold relaxed on the night shift to stop the line rejecting parts.
- An inspection left in "always pass" after maintenance.

## Without it

A verdict is a row. Looking at the part is a report from the world and needs a camera.

## Probes

None. Not installed here.
