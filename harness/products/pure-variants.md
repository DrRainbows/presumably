# pure::variants

From pure-systems, Magdeburg. Part of PTC since about 2023.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 6, product data, configuration and change (product lines and variants).
- **Memory for:** the features a family of products can have, the rules about which features go together, the choice of features that defines each product, and how each choice maps onto requirements, models, code and tests.
- **Engine:** a solver that checks a set of choices against the rules and fills in what follows from them; and generation of one product's assets from the family's.
- **Speak to it:** an Eclipse-based client with connectors into the tools that hold the assets. A programming interface exists; details not known.
- **Unlike its family:** it holds no product data itself. It holds the choices, and reaches into other tools to switch parts of their content on and off.

## Made because

A university spin-off founded in 2001. Car and machine makers sell thousands of variants of one design. Managed as copies, each variant drifts and every fix must be made many times. Managed as one superset with marked options, a fix is made once, and the hard part becomes knowing which combinations of options are valid. That knowledge is what this tool keeps.

## What it holds

- **Feature model:** a tree of features, each mandatory, optional, one of a set of alternatives, or any of a group, with constraints across the tree ("requires", "conflicts with") and attributes.
- **Family model:** the assets (a requirement, a model element, a source file, a parameter value) and for each the condition on features under which it is included.
- **Variant description model:** one product, as a selection of features. The tool marks it valid or says which rule it breaks.
- **Transformation:** produces the product's own requirements document, model, code configuration and test set from the superset.
- **Connectors** to requirements tools, modelling tools, product data systems, spreadsheets and source code.

## The six things

It adds a seventh question the others never ask: for which products does this statement hold? A requirement in a product line is true only under a condition, and this tool is where the condition lives.

## Patterns frozen in

C17 (template and choices), as a product in its own right, with an engine that says whether a set of choices is allowed.

## Hollow use

- A feature model with a hundred features and no constraints, so every combination is "valid".
- Variants defined in the tool while the real products are still made by copying.
- Conditions on assets that nobody has reviewed since they were written.

## Without it

The records fit a plain record. Checking choices against rules is computation of a well-known kind. What stays is someone deciding which products exist.

## Probes

None. Not installed here.
