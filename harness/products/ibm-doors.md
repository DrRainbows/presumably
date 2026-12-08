# IBM DOORS

Also called DOORS classic, or IBM Engineering Requirements Management DOORS. DOORS Next is a different product with [its own file](ibm-doors-next.md).

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every command below is a lead: try it read-only first.

## At a glance

- **Family:** 3, needs and requirements.
- **Memory for:** requirements as numbered objects in ordered modules, with attributes, links, baselines and history.
- **Engine:** none on the content. Baselines, history and link checking.
- **Speak to it:** a scripting language called DXL, run inside the Windows client or in batch. No general web interface in the classic product.
- **Unlike its family:** a thick Windows client on its own database format; everything is reached through DXL; data in it is often twenty or thirty years old.

## Made because

Written in the early 1990s by QSS in Oxford for defense and aerospace programs whose specifications had outgrown documents. It kept the look of a document (headings, paragraphs, a table of columns beside the text) and gave every paragraph an identity. Telelogic bought QSS in 2000 and IBM bought Telelogic in 2008. For a generation it was the tool a prime contractor named in its contracts, so suppliers bought it to be able to exchange modules. Its long life is the customer's choice passed down the supply chain, not the client's ease of use.

## What it holds

- **Database > projects and folders > modules.** A formal module is one document. A link module holds links. A descriptive module (old) holds source text.
- **Object:** one row in a formal module, in a tree. Standard attributes: `Object Heading`, `Object Text`, `Object Short Text`, `Absolute Number`, `Created By`, `Created On`, `Last Modified By`, `Last Modified On`. Installations add their own, with types and enumerations.
- **Two numbers.** `Absolute Number` is permanent within the module and never reused. With the module's prefix it makes the identifier people quote (`SYS-123`). `Object Number` (such as 3.1.0-2) is the position in the tree and changes when things move.
- **Links** run from a source object to a target object and are stored in a link module. From the target they are seen as in-links.
- **Baseline:** a frozen copy of a module, numbered major.minor with an optional suffix. Baseline sets freeze several modules together.
- **History:** kept per object since the last baseline. Older history sits in the baselines.
- **Views:** saved columns, filters and sorts. A view is how a team "sees" a module, and columns can be computed by DXL.
- **Deleted objects** stay, flagged, until purged.
- **Access rights** (read, modify, create, delete, admin) can be set down to a single object or attribute.

**Ask the tool what it holds:** in DXL, loop over the attribute definitions of a module (`for ad in m do`) and over its views. There is no schema outside the module itself.

## The six things

| Thing | In DOORS |
|---|---|
| Kind | Not held. Headings, requirements and plain information are all objects; installations add an attribute (often "Object Type") to tell them apart. |
| Who, and with what authority | `Created By`, `Last Modified By`, and who made each baseline. Authority is an access right. Signatures can be put on baselines. |
| When | `Created On`, `Last Modified On` (dates), history entries, baseline dates. |
| Basis | Whatever attribute the installation added. The out-links. |
| What it answers | Out-links to the parent module. |
| Who may read | Access rights at every level. |

## Exits

None built in. Status is an attribute each installation defines. The add-on for change proposals gives proposals a review state; many sites never turned it on and change the text directly, with the history as the only trace.

## Speak to it

- **DXL in batch:** `doors.exe -d <port>@<server> -u <user> -P <password> -b <script.dxl>`. Batch mode has no windows, so a script that opens a dialog hangs.
- **Read a module:**

      Module m = read("/Project/Folder/Module name", false)
      Object o
      for o in m do { print identifier(o) "\t" o."Object Text" "\n" }

- **Links:** `for l in o -> "*" do { ... target(l) ... }` walks out-links. In-links are found only while the source module is open, so open the sources first (`for lr in o <- "*"` gives references that can be loaded).
- **Out of the tool:** export to ReqIF, CSV, Word, Excel and HTML. DOORS Web Access adds a browser view and an OSLC interface where installed.

Things an agent gets wrong:

- Quoting the `Object Number`. Use the identifier.
- Reading a module and missing rows, because a filter or a view was applied, or reading rows that are deleted.
- Looking for full history in the current version. It restarts at each baseline.
- Treating `Object Text` as plain. It can hold rich text, tables are objects of their own, and embedded pictures are OLE objects.

## Same thing elsewhere

As the family. Typical neighbours: Word and PDF copies of each baseline sent to the customer; a system model in Cameo or Rhapsody, linked through an add-on that copies requirements in; test tools linked the same way; DOORS Next after a migration by ReqIF, during which both hold the requirements.

## Hollow use

As the family, and:

- A requirement written in a heading, or several in one object.
- An attribute that nobody has filled since the module was made.
- Views named after people, each showing a different truth about the same module.
- One administrator who alone can add an attribute or fix a link, so questions wait on that person.
- Link modules with thousands of links created by one script run.

## Skip

The change proposal system unless it is in use, the layout of printed documents, and the many built-in menus. An agent needs modules, objects, attributes, links, baselines and history.

## Without it

As the family. What keeps it in place is not what it does. It is the decades of baselined modules a program still has to answer to, and contracts that name its format.

## Probes

None. Not installed here. First things to try on a real one, all reading: a DXL script that prints the names of the modules in one folder, then the attribute definitions of one module, then ten objects with their identifiers.
