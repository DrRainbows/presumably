# The pattern language

First pass, 2026-11-23, with fourteen added on 2026-11-25. 89 patterns, ordered from the largest scale to the smallest. Read [README.md](README.md) first for how to work on this, and [theory.md](theory.md) for the claims the patterns hang from.

## How to read an entry

- **Forces:** what pulls against what. Each force is tagged with where it comes from: *us* (people and organizations), *tooling* (records and what holds them), or *work* (the product, its use, the world). Something unknown sits in all three.
- **Therefore:** the arrangement that settles the forces.
- **Hollow:** what it looks like when the arrangement is present in the record and is not doing its job.
- **Seen in:** practices and tools that carry it.
- **From:** who said it. "The owner" is the owner of this project. "Arranged here" means the assistant put it together.

Stars are the assistant's judgment, made from memory:

- `**` long established in published work or in standard practice across several industries
- `*` seen in several settings, or established in one field
- no star: a hunch from one case or from reasoning

Counts: 39 with two stars, 46 with one, 4 with none.

Ids (A1, B2 and so on) are used by [tools.md](tools.md). Do not renumber. Add new patterns at the end of a section.

---

## A. The setting: what an organization answers to

### A1 Someone wants something `**`
- **Forces:** Nothing in the work says what is worth doing (work). People can picture what does not exist yet and choose it (us).
- **Therefore:** At the top of every chain of asks, name the person or group whose want it is, and keep the chain from each ask up to that want readable.
- **Hollow:** Requirements copied from the last program. An ask nobody will claim.
- **Seen in:** mission statements, concepts of operations, stakeholder needs, product vision, a founder's stated goal.
- **From:** the owner ("humans are making something or set out for some goal"); standard systems engineering.

### A2 Who pays decides what binds `**`
- **Forces:** An organization lasts only while money and people keep arriving (work). Whoever supplies them is not always whoever uses the product (us). A mission statement costs nothing to write (tooling).
- **Therefore:** Find the condition that keeps the resources arriving. Asks that descend from it are in force. The others are optional, whatever the documents say. Five common cases: buyers who can leave, a sponsor who appropriates, a patron spending their own money, volunteers, yourself.
- **Hollow:** Taking the stated mission for the binding one, and being surprised.
- **From:** the owner ("if something is subsidized, that typically means the thing is not about the thing"); Pfeffer and Salancik 1978; Kornai 1986.

### A3 A price is a report nobody had to file `*`
- **Forces:** Nobody can see every buyer's wants and every maker's costs (us). Where buyers can leave, price and profit report both anyway (work).
- **Therefore:** Where a real price exists, use it as the outermost check. Where it does not (a sponsor pays, a patron pays, the product is free), someone has to write that report by hand, and it can be shaded (E11).
- **From:** the owner ("if there's a market signal for something ... effort and work can make a profit"); Hayek 1945.

### A4 Stated goal, operative goal `**`
- **Forces:** Stating a goal is cheap. Enforcing one takes attention and authority (us). People learn what matters from what leaders react to (us).
- **Therefore:** Read the operative goals from what happens after a miss: which misses get an exit, how fast, and who shows up. Treat a gap between stated and operative as a mismatch to raise, not a secret to guess at.
- **Hollow:** A priority list where everything is first.
- **From:** the owner; Argyris and Schön 1974; Beer ("the purpose of a system is what it does").

### A5 Rivals set the pace `*`
- **Forces:** Buyers compare (work). A met target stays put unless something moves it (us).
- **Therefore:** Where a rival can take the buyer, set asks against the rival's "is" and expect them to keep tightening. Where there is no rival, pace comes from a sponsor's patience or a founder's will, so find out which.
- **From:** the owner's contrast of two companies in one industry; Van Valen 1973 (the Red Queen).

### A6 Paid to be able
- **Forces:** Some payers buy readiness, a second source or independence, not the lowest price per unit (us). Ability cannot be seen until it is used (work).
- **Therefore:** When the payer is buying ability, say so, write the ask as readiness, and test it with drills and demonstrations.
- **Hollow:** Readiness never exercised. A price-per-unit ask laid over a readiness contract, so that neither is steered.
- **From:** arranged here, from the owner's question about what a company is for when it does not have to make a profit. A public case: the United States policy of assured access to space.

### A7 A rule from outside `**`
- **Forces:** A failure can harm people who are neither maker nor buyer (work). They cannot inspect the work themselves (us).
- **Therefore:** Outside rules enter as asks with an outside owner, and the evidence is shown to that owner: audit, certification, license.
- **Hollow:** Passing the audit becomes the goal. The paperwork conforms and the product does not.
- **Seen in:** law and regulation, standards, certification, quality-system registration, security frameworks.

### A8 A wall around what may be known `**`
- **Forces:** Adversaries and competitors gain from what you know (work). Work needs sharing because nobody holds all of it (us).
- **Therefore:** Every statement carries who may read it. The same loops run inside each wall. Moving a statement across a wall is a decided act with a named decider.
- **Hollow:** Everything marked restricted, so the marking is ignored. A mismatch that spans a wall and is seen from neither side.
- **Seen in:** classification, export control, trade secrets, need-to-know, privacy law, non-disclosure agreements.

### A9 A standard cut makes a market `*`
- **Forces:** An interface agreed once can be built to by strangers (work). A private interface ties each side to the other (us).
- **Therefore:** Where many makers should compete on each side of a cut, publish the cut and keep it stable.
- **Seen in:** shipping containers, screw threads, payload adapters, internet protocols, package and file formats.
- **From:** Baldwin and Clark 2000.

### A10 Bring the fast loops inside `*`
- **Forces:** A loop inside one authority closes with a conversation. A loop across companies needs a contract change (us, tooling).
- **Therefore:** Keep inside the organization the loops that must turn fastest or change most. Buy what is stable and standard.
- **Hollow:** Buying the thing you most need to improve. Making in-house what a market already makes well.
- **From:** Coase 1937; Williamson 1975; the owner's contrast between a company that makes most of its own parts and one assembled from suppliers.

### A11 Tell the others what broke `*`
- **Forces:** The same failure recurs in organizations that never talk (work). Each has reasons to hide its own (us).
- **Therefore:** A shared, protected place where failures and fixes are reported across organizations.
- **Hollow:** A database nobody searches before designing.
- **Seen in:** aviation safety reporting, vulnerability databases, parts-failure exchanges, public lessons-learned systems, open-source issue trackers.

### A12 The internal tool becomes the product `*`
- **Forces:** A team closes a loop that no bought tool remembers, so it builds the memory itself (work). The people who built it leave, or the firm sees that others lack it (us). Once written, a copy costs almost nothing (tooling).
- **Therefore:** Read a product's origin to find the loop it was first memory for. Expect it to fit that loop best and to carry that team's habits as its defaults.
- **Hollow:** The buyer gets the memory without the loop that shaped it (G12).
- **Seen in:** a design system from an aircraft maker, a structures solver from a space agency, cloud computing from a retailer, a chat tool from a game studio; factory and operations tools started by engineers who had built in-house versions at a launch company (all recalled).
- **From:** arranged here, after the owner's "the very fact it exists is signal" (2026-11-25); von Hippel (1988) on users as the source of new tools.

### A13 Build it to find out what it is for `*`
- **Forces:** What a new ability is good for is unknown until it exists (work). Someone with means will pay before any buyer asks, and those doing the work may never be told the want (us). Records ask for the source of a requirement and there is none to give (tooling).
- **Therefore:** Treat the thing as an option. Write the want as "find out" or "be able", say what would count as having found out, and look again on a clock.
- **Hollow:** Nobody can say what would count as finding out, and the work goes on because it exists. From inside, this looks the same as an ask whose reason was lost (F8). The record can tell them apart only if the want was written down as an option.
- **Seen in:** research laboratories, the laser in its first years, abilities paid for ahead of demand (recalled).
- **From:** the owner (2026-11-25: one "could not even have a need for the thing right now but be building it without understanding why it's even useful"); Myers (1977) on options, March (1991) on exploring and exploiting. Near A6, which is about keeping an ability alive. This one is about not yet knowing the use.

---

## B. The organization: who holds which loops

### B1 Split it until one head can hold each piece `**`
- **Forces:** The whole is too big for one mind (work, us). Every split adds a boundary to manage (work).
- **Therefore:** Break the thing and the work into pieces that one person or team can hold fully, cutting where the connections are fewest, and no finer.
- **Hollow:** A breakdown copied from the organization chart or the last program.
- **From:** Simon 1962.

### B2 Agree at the cut `**`
- **Forces:** Parts affect each other across every split (work). Each side assumes the other has the boundary (us).
- **Therefore:** Write down what crosses each boundary, give the boundary one owner, and have both sides sign.
- **Hollow:** An interface document nobody updates. A boundary owned by neither side.
- **Seen in:** interface control documents, programming interfaces, contracts, service levels, handover checklists.

### B3 Four breakdowns of one job `*`
- **Forces:** The same job has to be seen as a thing, as tasks, as people and as money (work). Each view is kept by a different office (us).
- **Therefore:** Keep the product, work, organization and account breakdowns as four trees, and record how the leaves of each map to the others.
- **Hollow:** Trees that cannot be reconciled, so cost cannot be tied to progress.
- **From:** the third pass (tree-shaped record types in the ERP); work breakdown practice.

### B4 The organization and the thing have the same shape `*`
- **Forces:** People build interfaces where they talk and gaps where they do not (us).
- **Therefore:** Design the team structure and the product structure together. To change one, change the other.
- **From:** Conway 1968.

### B5 One who answers `**`
- **Forces:** A job owned by several is watched by none (us). On paper, the duty to answer can be split from the authority to act (tooling).
- **Therefore:** Every open ask and promise has exactly one named person who answers for it and has authority over the means.
- **Hollow:** Owned by a committee, by a role nobody fills, or by someone with no authority.
- **Seen in:** responsible engineer, product owner, chief engineer, control account manager, directly responsible individual.

### B6 Authority runs down, work runs across `*`
- **Forces:** Decisions belong to positions (us). Work passes through many positions (work).
- **Therefore:** Give each crossing flow a team or a named integrator with standing to decide, and say which decisions stay with the line.
- **Hollow:** An integration team that can only ask.
- **Seen in:** matrix organizations, integrated product teams, program offices, release managers.

### B7 A contract is a loop between strangers `**`
- **Forces:** Across organizations nobody can order anybody (us). Each side knows things the other cannot see (us).
- **Therefore:** Write the ask, the promise, the evidence and the acceptance down and price them. Choose on purpose who bears a miss: the maker (fixed price), the buyer (cost plus), or both (incentives, payment by milestone). That choice decides what the maker's own loops close on.
- **Hollow:** Flowed-down clauses nobody reads. Fee criteria that reward the paperwork.
- **Seen in:** contracts, statements of work, purchase orders, deliverable lists, service levels, licenses, bug-bounty terms.

### B8 See past your supplier `*`
- **Forces:** Each tier sees only its neighbor (us). Lead times stack (work). One sole source can stop everything (work).
- **Therefore:** Flow the few asks that matter down to the tier where they are met, and get reports from that tier.
- **Hollow:** A certificate of conformance with no data behind it.

### B9 A small circle sets direction `*`
- **Forces:** What to make, and for whom, turns on signals from markets, rivals and allies that have to be weighed together (work). Only a few people in close contact can weigh them, and most of the organization neither sees those signals nor needs to (us). Direction travels down as short directives that lose their reasons on the way (tooling).
- **Therefore:** A small group in close contact holds the outermost loop and issues direction. Everyone else's work is arranged so that it does not need that view. What must travel with a directive is its intent, so that the people below choose well where the directive does not fit the case (C1, F8).
- **Hollow:** Directives arrive with no intent, and the circle hears only reports shaped for it (E10, E11).
- **Seen in:** founders and their first hires, a general staff, a board and its executives.
- **From:** the owner (2026-11-25: the people who made the company "come out with the directives in a tight knit coordinated circle that is well versed with the larger market signals", and the job itself is not where direction is worked out); Chandler (1962), Cyert and March (1963), Mintzberg (1979); mission command in armies.

---

## C. The program: one thing from want to retirement

### C1 Say what it is for before what it is `*`
- **Forces:** A solution is concrete and attractive (us). The need outlasts every solution (work).
- **Therefore:** State the need and how the thing will be used apart from any design, and keep the two apart in the record.
- **Hollow:** A requirement that is a design in disguise. A concept of operations written after the design.

### C2 A promise makes asks one level down `**`
- **Forces:** A promise about the whole can be kept only through its parts (work).
- **Therefore:** Each design choice at one level is written as asks on the level below, and each of those points back at the choice it comes from.
- **Hollow:** Lower-level asks with no parent. Parents with no children.
- **From:** the third pass (sales order, material request, purchase order, receipt); requirement flow-down.

### C3 Every ask says how it will be answered `**`
- **Forces:** An ask that cannot be checked is cheap to write and impossible to close (tooling, us).
- **Therefore:** When an ask is written, write the check with it: test, analysis, inspection or demonstration, and what result counts.
- **Hollow:** "Shall be easy to use." "Verified by analysis" with no analysis named.

### C4 The plan to check is not the check `**`
- **Forces:** A test that is defined and a test that was run look alike in a status table (tooling).
- **Therefore:** Keep the definition of a check and each run of it as separate records. Only a run closes an ask.
- **Hollow:** Counted as verified because a procedure exists.
- **From:** the second pass (definition and occurrence); the lab report in this project.

### C5 Freeze it, then change it on purpose `**`
- **Forces:** Everything keeps changing (work). People build to what they last saw (us). Copies drift (tooling).
- **Therefore:** At chosen moments declare one version in force. After that every change is proposed, assessed for what it touches, decided by a named authority and announced.
- **Hollow:** A board that approves everything, or one so slow that people work around it. Markups that live on one desk.
- **From:** configuration management, which came out of the missile programs around 1960.

### C6 Which definition, which unit, as of when `**`
- **Forces:** Definitions change while units already built persist (work).
- **Therefore:** Record for each unit the definition it was built to, what was actually done to it, and what has changed since.
- **Hollow:** An as-built record put together from memory at delivery.
- **Seen in:** effectivity, serial and lot traceability, release tags, software bills of materials.

### C7 A gate before each step you cannot undo `**`
- **Forces:** Some steps are costly to reverse (work). Teams are optimistic about readiness (us).
- **Therefore:** Before each such step a person with authority looks at the evidence and decides. Open items are closed, or carried on purpose with an owner and a date.
- **Hollow:** A slide show. A gate passed with open items that never close.
- **Seen in:** design reviews, test readiness, flight readiness, release approval, go or no-go polls.

### C8 Budgets for what is conserved `**`
- **Forces:** Mass, power, money, time and memory cannot be copied (work). Every part wants more (us).
- **Therefore:** Split each conserved quantity down the breakdown, hold some back, and track what is used against what was given.
- **Hollow:** Reserve spent quietly to cover known defects (D7).
- **Seen in:** mass and power budgets, cost and schedule reserve, error budgets, inventory.

### C9 Try it early where it is cheap `*`
- **Forces:** Analysis sees only what was modeled (unknown). A late surprise costs the most (work).
- **Therefore:** Buy information early with cheap trials. Lean on prediction where a lost unit is dear, and on building and breaking where it is cheap.
- **Hollow:** A test designed to pass. A prototype nobody measures.
- **Seen in:** prototypes, simulation, hardware-rich test programs, continuous integration, pilot runs.

### C10 Rigor in proportion to consequence `**`
- **Forces:** Checking costs attention (us). Some misses are cheap and some kill (work).
- **Therefore:** Set how tightly each loop is closed by what is unknown times what a miss costs, and write the level down so nobody has to guess.
- **Hollow:** Full paperwork on everything, so nothing gets real attention. None on the thing that kills.
- **Seen in:** mission risk classes, software assurance levels, safety integrity levels, tailoring of standards.

### C11 Shorten the slowest loop `*`
- **Forces:** Learning comes per loop closed (work). A long loop hides which change caused what (unknown).
- **Therefore:** Find the slowest loop you depend on and shorten it. Measure the time from ask to accepted report.
- **Hollow:** Fast motion with no report, so nothing is learned. The rituals of iteration around a yearly release.
- **From:** the owner ("launch from the same pad in 32 hours, how many should-be's to get there"); Boyd; Wright 1936; Forsgren, Humble and Kim 2018.

### C12 Risk is a report about the future `*`
- **Forces:** The future is unknown (work). A bare worry cannot be acted on (us).
- **Therefore:** Write a risk as what may happen, how likely, and what it would cost, with a promise that lowers the chance or takes effect if it happens, an owner and money.
- **Hollow:** A register read aloud each month. A risk that has already happened and is still called a risk.

### C13 Decide once, write why `*`
- **Forces:** People forget and leave (us). A decision without its reasons is either reopened forever or never questioned (us).
- **Therefore:** At each decision record the options, the criteria, the choice, who chose and why.
- **Hollow:** A trade study written after the choice, to justify it.

### C14 The product keeps reporting `*`
- **Forces:** Real use goes beyond what was tested (unknown).
- **Therefore:** Units in use send reports back to whoever holds the definition, and those reports can reopen asks.
- **Hollow:** Field data that never reaches design.
- **Seen in:** telemetry, failure reporting, incident reviews, support tickets, returns.

### C15 Everything is a version of something older `*`
- **Forces:** Parts go out of production (work). The people who knew why have gone (us).
- **Therefore:** Keep the reasons with the definitions (C13), so an old design can be changed safely.
- **Hollow:** "We have always done it this way." Heritage claimed for a part now used in a new environment.

### C16 The ask is settled between the want and the means `**`
- **Forces:** What is wanted and what can be had are both uncertain, and each limits the other (work). The people who know the want and the people who know the means are different people (us). Requirements flow down in one tool and availability sits in another, so the news that an ask cannot be met arrives late (tooling).
- **Therefore:** Let reports of what can be had (stock, lead time, what a supplier already makes, what the factory can hold) reach the ask while it is still cheap to change. Then change the ask on purpose. This is the third exit of E2, used early.
- **Hollow:** Requirements written as if anything could be bought. The first report of the means is a missed delivery.
- **Seen in:** trade studies, design to cost, design around parts already on the shelf, set-based design.
- **From:** the owner (2026-11-25: "availability in supply chain shows what's possible, and requirements shift based on either end"); Nuseibeh (2001), Ward and others (1995), Simon on satisficing.

### C17 Template and choices `*`
- **Forces:** Most of a new product is the same as the last one, and each customer wants a few things different (work). Each customer believes their case is special, and sellers promise variants the design cannot hold (us). A copy made for each customer drifts from its source (tooling).
- **Therefore:** Keep one template that holds the asks every unit inherits, and offer a bounded set of choices. A choice outside the set is a new design and is priced as one.
- **Hollow:** Every order is a special. Or the template exists and each program copies it and edits the copy.
- **Seen in:** product lines, configurators that price a choice as it is made, a standard spacecraft carrying a customer's payload, a building code with local amendments.
- **From:** the owner (2026-11-25: "a customization from template scenario"); Clements and Northrop (2001), Pine (1993). Completes C15.

---

## D. Making and doing

### D1 Write down how, and record each time `**`
- **Forces:** People vary and forget (us). The same activity is done many times (work).
- **Therefore:** One definition of the activity, and one record for each time it is done, saying what was actually done and found.
- **Hollow:** A procedure nobody follows. Signatures on steps that were not done.
- **Seen in:** work instructions, travelers, checklists, operating procedures, build pipelines and their run logs.

### D2 Limit what is in work `*`
- **Forces:** Capacity and attention are conserved (work, us). Queues hide problems and delay their discovery (work).
- **Therefore:** Cap the work started and not finished. Start something new only when something finishes.
- **Hollow:** A board with forty items "in progress".
- **From:** Ohno; kanban.

### D3 The slowest step sets the rate `**`
- **Forces:** Output is limited by one step at a time (work). Effort added anywhere else changes nothing (work).
- **Therefore:** Find the limiting step, give it what it needs, pace the rest to it, then find the next one.
- **Hollow:** Asking everyone to work faster.
- **From:** Goldratt 1984; the owner (a rate target answered with "work faster").

### D4 Stop the line `**`
- **Forces:** A defect passed on costs more at each step (work). Reporting a problem is risky for the reporter (us).
- **Therefore:** Anyone may halt the work on seeing a defect, at no cost to themselves, and it stays halted until someone takes an exit (E2).
- **Hollow:** A cord nobody dares pull.
- **From:** Ohno; high-reliability organizing.

### D5 Watch the process, not only the part `*`
- **Forces:** No two units are alike (work). Inspection finds a bad part only after it is made (work).
- **Therefore:** Measure the process over time and act on a drift before it reaches the limit.
- **Hollow:** Charts kept for the auditor.
- **From:** Shewhart 1931.

### D6 Ask why until the process changes `**`
- **Forces:** Fixing the unit is cheaper today than fixing what made it (us, work).
- **Therefore:** Every repeated mismatch opens an ask on the process that made it, with an owner and a date. It closes only when the process has changed and the mismatch has stopped.
- **Hollow:** "Cause: operator error. Action: retrain."
- **From:** the owner (a likely cause that nobody would chase); corrective-action practice.

### D7 Accepting a difference spends margin `*`
- **Forces:** Using a part as it is saves the part (work). The cost lands on whoever owns the margin downstream (us).
- **Therefore:** Each accepted difference is recorded against the margin it uses, and the owner of that margin agrees to it.
- **Hollow:** Acceptance by people who do not carry the cost. Analysis adjusted until the answer is yes.
- **From:** the owner.

### D8 The first one is special `*`
- **Forces:** A new design and a new process hold the most unknowns (unknown). Checking every unit that deeply cannot be afforded (work).
- **Therefore:** Prove the design and the process thoroughly once. After that, check each unit lightly against the proven one.
- **Seen in:** qualification and acceptance, first-article inspection, type certification, canary releases.

### D9 Let a machine make the check that recurs `*`
- **Forces:** People tire of repeated checks (us). A rule can be run without a person (tooling).
- **Therefore:** A person sets the rule and answers for it. A machine runs it every time and reports.
- **Hollow:** Tests that assert nothing. Failures everyone has learned to ignore.
- **Seen in:** automated tests and builds, linters, measuring machines, alerts.

---

## E. The mismatch: when "should be" and "is" disagree

### E1 The loop `**`
- **Forces:** An ask with no answer is forgotten (us). An answer nobody accepted settles nothing (us).
- **Therefore:** Every piece of work runs ask, promise, do, report, accept, and stays open until accepted.
- **Hollow:** "Done" declared by the doer.
- **From:** Winograd and Flores 1986; feedback in control theory.

### E2 Four exits `*`
- **Forces:** Leaving a mismatch open costs nobody today (us). Each exit costs somebody (us).
- **Therefore:** Take one of four exits and record which: the report was wrong (correct it), the thing is wrong (rework or scrap), the ask was wrong (change it, tighter or looser), or someone with authority accepts the difference. If it must stay open, say how: handed to someone, merged with another, or put off to a date.
- **Hollow:** A fifth box called "monitor".
- **From:** arranged here. Checked once, from memory, against the standard codes of six kinds of system (table in [theory.md](theory.md)).

### E3 The standing mismatch `*`
- **Forces:** Any exit costs someone (us). Waiting costs nobody today (us).
- **Therefore:** Every mismatch carries its age and who has seen it. Old, widely seen and undecided is the most important item in any record.
- **Hollow:** Being told "you are right", and nothing changes.
- **From:** the owner.

### E4 The fix moves downstream `**`
- **Forces:** Absorbing a defect where it shows is quicker than removing it where it starts (work). Each time that works, the pressure to fix the source falls (us).
- **Therefore:** When a mismatch is absorbed downstream, open the ask on the source at the same moment, with a date.
- **Hollow:** A permanent "temporary" workaround with its own tooling.
- **From:** the owner; Senge 1990 ("shifting the burden").

### E5 The goal slides `**`
- **Forces:** Lowering the ask closes the gap at once (us). Each step down looks reasonable by itself (us).
- **Therefore:** Tie the standard to something other than last period's result: a rival, a physical limit, the original need.
- **Hollow:** A "realistic" replan every quarter.
- **From:** the owner ("the should be then shifts back"); Meadows 2008 ("drift to low performance").

### E6 The goal chases `*`
- **Forces:** A met target stops effort (us). Cost falls with units made and with attention paid (work).
- **Therefore:** When a loop closes, open a tighter one on the same variable, with the means to reach it. Tie the target to a floor that does not move, such as the cost of the raw material.
- **Hollow:** A tighter number with no means behind it (E7).
- **From:** the owner ("should be can chase"); Rother 2009 on Toyota; Wright 1936.

### E7 The goal nobody believes `*`
- **Forces:** Admitting a miss costs the one who admits it (us). The payer needs the number (A2).
- **Therefore:** Keep an honest forecast next to the official promise, by named people, with a confidence. Treat the gap between the two as a mismatch on the table.
- **Hollow:** A schedule that slips a week every week. A target answered with exhortation.
- **From:** the owner (a yearly rate that the people doing the work said could not be met); Flyvbjerg on forecasts that are wrong on purpose.

### E8 The measure becomes the goal `**`
- **Forces:** The want is hard to measure (work). People are judged on what is measured (us).
- **Therefore:** Keep the chain from each measure back to the want it stands for, check the want directly now and then, and replace measures that have been gamed.
- **Hollow:** Green status on a failing product.
- **From:** the owner ("failing while looking like you were succeeding"); Goodhart 1975; Campbell 1976.

### E9 Deviance becomes normal `**`
- **Forces:** An accepted difference that did no harm looks like proof that it is safe (us).
- **Therefore:** Count accepted differences against the original margin, not against last time, and make each acceptance expire.
- **From:** Vaughan 1996.

### E10 Bad news travels slowly upward `**`
- **Forces:** The reader has power over the writer (us). Each layer softens the report (us).
- **Therefore:** Give a mismatch report a path to the decider that does not pass through the people it embarrasses.
- **Hollow:** An open door nobody walks through.
- **Seen in:** independent technical authority, recorded dissent, anonymous reporting, blameless reviews.

### E11 The record serves the reader with power `*`
- **Forces:** A record can be kept to steer, to prove, to bill, to protect oneself, to impress or to remember (us). One record rarely serves two of these well (tooling).
- **Therefore:** Know which use a record was written for before steering by it. Keep at least one record whose only reader is the person steering.
- **Hollow:** A timesheet that is also the invoice, read as a measure of effort.
- **From:** arranged here, from the owner's point that not every reason a tool is used is worthwhile.

### E12 A second pair of eyes `**`
- **Forces:** Makers have blind spots and something to gain from "pass" (us).
- **Therefore:** The report that closes an ask comes from someone who gains nothing from the answer.
- **Hollow:** Quality reporting to the production manager. Review by a friend.
- **Seen in:** independent verification, peer review, audits, red teams, bug bounties.

### E13 Meet the mismatch before it is written `*`
- **Forces:** A mismatch found after a statement is recorded costs a loop to clear, and many could have been seen beforehand by someone who knew what the statement would touch (work). The author does not know what else is on record (us). What it would touch is spread over many tools (tooling).
- **Therefore:** At the moment of writing, bring the author what the statement will meet: the ask it answers, the promises it contradicts, what is reported about the means, how statements like it fared. Keep the loop anyway, because the model is sometimes wrong (claim 13).
- **Hollow:** A warning on everything, so that none is read.
- **Seen in:** design rules checked while drawing, a compiler's errors, the analysis of failure modes before a design is frozen, a premortem.
- **From:** the owner (2026-11-25: with the harness the AI "can properly feedforward a little", and "unexpected events will probably go way down"); feedforward in control engineering; Conant and Ashby (1970).

---

## F. The person and the team

### F1 One thing in focus `*`
- **Forces:** Attention is the scarcest thing a person has, and switching costs more than it seems (us).
- **Therefore:** Say what you are on, stay on it, and say when you leave it.

### F2 Write it where you will find it `**`
- **Forces:** Memory fails (us). A note in the wrong place is lost (tooling).
- **Therefore:** Capture at the moment, in one place, tied to the thing it is about.

### F3 A promise has a name and a date `**`
- **Forces:** "We should" binds nobody (us).
- **Therefore:** Who will do what by when, said to the person waiting for it.
- **From:** Flores.

### F4 Say it back `*`
- **Forces:** The same words mean different things to different people (us).
- **Therefore:** The receiver repeats the ask in their own words before acting.
- **Seen in:** readback in flying and surgery, acceptance criteria, restating a requirement.

### F5 One picture everyone can see `*`
- **Forces:** Each person's model differs, and private models cannot be compared (us, tooling).
- **Therefore:** A common view of the open loops, refreshed on a known rhythm.
- **Hollow:** A dashboard nobody trusts.

### F6 Nested clocks `*`
- **Forces:** Loops differ in length (work). Nobody can watch all of them all the time (us).
- **Therefore:** Check each size of loop at its own period: the shift, the day, the week, the quarter, the year, the phase.
- **From:** the owner ("pin your horizon to work days, weeks, months, and years").

### F7 Know who knows `*`
- **Forces:** Knowledge sits in particular heads, and rank is not knowledge (us).
- **Therefore:** Record who holds what knowledge, and send the decision to the knowledge.
- **From:** Weick and Sutcliffe 2001 ("deference to expertise").

### F8 Line of sight to the want `*`
- **Forces:** People close the loops they care about (us). A task cut off from its purpose is only a task (us).
- **Therefore:** Each person can trace their open loops up to the want at the top (A1).
- **Hollow:** A mission poster.
- **From:** the owner ("the work that they will be proud of hiring me for").

### F9 Different heads for different work `*`
- **Forces:** People differ in how they think (us). Each position in a loop needs a kind of mind (work).
- **Therefore:** Match the person to the position.
- **From:** the owner (thinking talents crossed with high-reliability principles).

### F10 The newcomer sees it
- **Forces:** People inside have stopped seeing what is wrong (E9). A newcomer sees it and lacks the history (us).
- **Therefore:** Ask the newcomer what looks odd in the first weeks, and write it down before it fades.
- **From:** arranged here.

### F11 A person carries it between the tools `**`
- **Forces:** Each tool holds one part of a loop in its own words (tooling). One loop runs through many tools (work). Until now only a person could tell that a message, a ticket, a drawing note and a test result were about the same thing (us).
- **Therefore:** Name the work of carrying a loop across tools and count its cost. Give the carrying to whatever can read what is meant, and keep the deciding with a person.
- **Hollow:** Status meetings whose only work is reconciling tools. Retyping. A loop that stops where its carrier went on leave.
- **Seen in:** fixed message formats between companies, middleware that maps fields, software robots that click through screens, and now language models that read both sides.
- **From:** arranged here, from the owner's picture of a glove (2026-11-25); Star and Griesemer (1989), Carlile (2002).

### F12 A person is the author `*`
- **Forces:** An assistant can read every record and write any of them faster than a person (tooling). A statement binds only when someone who can act stands behind it, and a person asked to approve what an assistant wrote must hold everything it read or approve blind (us). The whole context of a large organization is far more than a head holds (work).
- **Therefore:** The assistant reads widely and recommends. A person authors every statement that enters a shared record, even when the assistant types it. Bring the author only what bears on the statement in hand.
- **Hollow:** A person's name on text they did not read. An assistant's opinion entered as a record.
- **Seen in:** a letter typed by someone else and signed by its author, an engineer's stamp on a drawing, a release signed by the person who answers for it.
- **From:** the owner (2026-11-25: even when people "use the ai to put it in headless/api, we're still classing that as human authored"). The owner states it for the present stage, while people still use the tools.

### F13 The garden `*`
- **Forces:** Each person has kinds of work that give them energy even when they are tired, and kinds that drain them (us). Before anyone can contribute, the context of a large organization has to be carried by someone (work). The tools put the carrying first: finding, reconciling, reformatting (tooling).
- **Therefore:** Let whatever can read carry the context, and arrange each person's work so that their attention goes where they are talented.
- **Hollow:** Talent spent collecting status. A workshop on strengths, and the same job afterwards.
- **From:** the owner (2026-11-25: "its all about getting people to where they are absolutely talented, such that they can be burnt out and tired, but if they get into their proverbial garden, theyre lit up and can go the rest of the night full energy and collaborative potential"); Csikszentmihalyi (1990); Markova and McArthur (2015). The owner calls this what the whole work is for.

### F14 One person at a time `*`
- **Forces:** An organization changes its tools slowly and only by agreement, while one person can change how they work today (us). The records are already there and readable with that person's access (tooling). The gain comes from reading more of what one is already allowed to read (work).
- **Therefore:** Build it so that one person gains alone, with no change to any tool and no agreement among the tool's other users. Let it spread by the quality of what its users write.
- **Hollow:** A pilot that needs a steering committee before anyone may try it.
- **Seen in:** the spreadsheet, brought into companies by individuals on their own machines.
- **From:** the owner (2026-11-25: "say its just one person at a time in a large org utilizing this method, they effectively have a leg up").

---

## G. The statement

### G1 Shall, will, is `**`
- **Forces:** Asks, promises and reports mixed in one sentence cannot be compared (tooling).
- **Therefore:** Every statement is an ask of someone else, a promise by the speaker, or a report.
- **From:** Anscombe 1957; Searle 1969; the third pass.

### G2 One fact, one sentence `*`
- **Forces:** A compound statement can be half met (tooling).
- **Therefore:** One statement holds one checkable thing.
- **Hollow:** A paragraph with five "ands".

### G3 A name that does not change `**`
- **Forces:** People refer to the same thing in different words, and things get renamed (us).
- **Therefore:** Each thing, unit and statement gets an identifier that is never changed or reused.

### G4 Who said it, when, on what basis `**`
- **Forces:** A claim with no source cannot be weighed (us).
- **Therefore:** Every statement carries its author, its time and what it rests on.

### G5 Nothing erased `**`
- **Forces:** An edited record hides what was believed when a decision was made (tooling).
- **Therefore:** A correction is a new statement that replaces the old one, and the old one stays readable.
- **Seen in:** ledgers, version control, audit trails.

### G6 Assumed until a person says so `*`
- **Forces:** A guess and a decision look the same on the page (tooling).
- **Therefore:** Mark each statement assumed, stated or official. Only a person with the authority makes one official.

### G7 Computed, not stored `*`
- **Forces:** Stored status goes stale (tooling).
- **Therefore:** Status, roll-ups and trace tables are worked out from the statements when asked for.

### G8 Point, do not copy `*`
- **Forces:** Copies drift. Pointers break (tooling).
- **Therefore:** One home for each fact. When a copy must cross a wall or a tool, record what it was copied from and when.

### G9 Unknown is a value `**`
- **Forces:** A blank looks the same as "nothing to say" (tooling). Nobody likes writing down what they do not know (us).
- **Therefore:** Write what is not known as a statement, with an owner and a date to find out.
- **Seen in:** lists of items to be determined or resolved, assumption logs, open questions.
- **From:** the owner ("unknowns are part of all that").

### G10 A form is a theory `*`
- **Forces:** A form records only what it has fields for, and filling it in costs effort (tooling).
- **Therefore:** Let people say it in their own words and give it structure afterwards. Keep forms for what must be exact.
- **From:** arranged here. This is the pattern a language model changes most.

### G11 The loop lands in the nearest form `**`
- **Forces:** Loops arise faster than tools are bought for them (work). People use what is open in front of them and what they already know (us). Every tool has the same skeleton of items, owners, states and links, so almost any tool will hold almost any loop (tooling).
- **Therefore:** Expect each loop to be kept wherever it first landed: a spreadsheet, a mail thread, a ticket, a wiki page. Look for it there before judging the official tool's record. When a loop outgrows where it landed, move it on purpose.
- **Hollow:** The official tool is filled in for the audit while the spreadsheet runs the program.
- **Seen in:** spreadsheets used as every kind of tool; a tracker used for requirements, risks and purchasing; version control used for documents and laws; this project's own practice files, which store test cases as requirements (seen 2026-11-25).
- **From:** arranged here, answering the owner's question "how can any of these be used for something they didn't think about?" (2026-11-25); Nardi (1993), von Hippel (2005).

### G12 The tool arrives without the practice `**`
- **Forces:** Buying a tool is quicker than changing how people work, and it can be shown to an auditor (us). A tool carries a practice's forms and none of its habits (tooling). Underneath, the work goes on as before (work).
- **Therefore:** Name the practice a tool was made to carry, and check for the practice itself: is a mismatch found here, and does it reach an exit? Put the practice in place first, on paper if need be.
- **Hollow:** This is the general hollow form. A modelling tool used for drawing. A requirements tool used as a document with numbers. A tracker in which items close and nothing changes.
- **Seen in:** large failed installations of resource planning systems, "agile" done by ticket tool, quality systems kept for the certificate.
- **From:** the owner (2026-11-25: poor use shows as "suboptimal matching and execution", or the lack of "these frameworks the tools are supposed to help us embrace"); Orlikowski (2000), Brynjolfsson and Hitt (2000), Feynman (1974).

### G13 An engine does not care what it is pointed at
- **Forces:** Each family's engine was built for one kind of content and is locked to its own tool's records (tooling). Other loops have the same shape: dependent steps, a process that drifts, a tree of needs with lead times (work).
- **Therefore:** Once statements from different tools sit in one record, point each engine at content it was not built for: critical-path analysis at open promises, a control chart at the time mismatches take to reach an exit, a material-planning explosion at the evidence a review needs and its lead times.
- **Hollow:** A number computed because it can be, that nobody steers by.
- **Seen in:** a halving search through version history to find the change that caused a fault (D6); control charts applied to software delivery. Nothing systematic.
- **From:** arranged here (2026-11-25). A hunch. It is prediction 6 in theory.md.

### G14 Fix the envelope, leave the content
- **Forces:** Every attempt to give all tools one model of content has stalled, because content differs by field and keeps changing (tooling). What a loop needs from a statement is small and the same everywhere (work). People will not label their own sentences (us).
- **Therefore:** Agree only on what surrounds a statement: its kind, who made it and with what authority, when, on what basis, what it answers, who may read it. Leave what it says in its own tool's words. Let a reader that understands language fill in the envelope, and have a person confirm what matters (G6).
- **Hollow:** The envelope's fields exist and hold default values.
- **Seen in:** network protocols that carry any payload, the shipping container, the headers of a mail message. Tried for speech in a product of the 1980s that made people label each message, and resented. Tried for software agents in the 1990s.
- **From:** arranged here (2026-11-25), from the six things in theory.md. A hunch about what will work, built on Winograd and Flores (1986), Suchman's objection (1994), and Burgess on promises.

---

## Does not fit yet

- **Work with no ask:** research, tinkering, play. Is a question an ask, and knowledge the report?
- **Luck:** two organizations with the same patterns and different outcomes.
- **Taste:** what makes one design better than another that meets the same asks. Alexander called it the quality without a name.
- **Rightly lowered or slid:** a goal that was correctly lowered looks the same in the record as one that slid (E5). What tells them apart?
- **The rest of the economy:** the owner said everything in the economy is subject to patterns like these. Section A covers payers, rivals, rules, walls, standards and make-or-buy. Not looked at yet: credit, law, education, and the movement of skilled people.
