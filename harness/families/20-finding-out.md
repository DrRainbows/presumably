# 20. Finding out: research, experiments, learning

## Status

Recalled on 2026-11-26 from the assistant's memory of the family. Checked the same day: Jupyter, Python, Optuna and a client for one model hub are installed on this machine, and nine public registers of science answered requests without an account. The product files say what was seen. Members written earlier under other families (among them JMP, Minitab, Quarto, Colab, Inspect, LaunchDarkly and Zotero) also sit here.

## At a glance

- **Memory for:** what was tried and what was found. The laboratory notebook. Samples and the results of tests on them. Notebooks of computation, which hold code, results and prose together. Runs of experiments in machine learning, with the code, data and settings of each. Evaluations of models. Labelled data, and who labelled it. Designs of experiments and their analysis. Experiments on live products. What is already known: the literature and the patents. And the records of science itself: plans registered before a study, deposits of data, and names that do not change for papers and for people.
- **Its part of the loop:** the report, and its basis. Finding out is making reports that others can trust.
- **Engine:** running of code; statistics; the planning of which runs will tell the most; search for good settings; comparison of runs; scoring of a model's answers; workflows for labelling, with measures of agreement; search over the literature and its graph of citations; and random assignment of users to variants, with tests of the difference.
- **Who uses them:** scientists, test engineers, analysts, people who build and judge models, those who run experiments on products, librarians, and students.
- **Read this file when:** a laboratory entry, a sample result, a notebook, a training run, an evaluation, a labelled dataset, a designed experiment, an A/B test, a paper, a patent or a registered study plan is in play.

## Made because

A claim to know something needs a record. The bound notebook, signed and witnessed, came first. In the 2010s whole fields found that many published results could not be repeated, which brought registration of a study's plan before its data, and rules to share data. Registration of clinical trials before the first patient became a condition of publication in 2005 and law soon after. Notebooks of computation date from 1988 and became general in the 2010s. Tracking of machine learning runs came when teams could no longer say which run had produced which model.

## What these tools hold

- **Laboratory notebooks:** entries with a date and a signature, and often a witness; the protocol followed, in its version; departures from it; observations; raw data; and the samples, reagents and instruments used.
- **Sample tracking:** each sample with its chain of custody, the tests assigned, each result with its units and limits, pass or fail against a specification, the analyst, the reviewer, and a trail of every change.
- **Notebooks of computation:** cells of code and of text, with the output each cell gave when it last ran.
- **Machine learning runs:** settings, measures over time, the version of the code and of the data, the environment, and the files produced; and a registry of models with who promoted each.
- **Evaluations:** a set of inputs with the answer expected, the rule for scoring, and for each run every output and its score.
- **Labelling:** items, each annotator's labels, the written guide in its version, agreement between annotators, and review.
- **Live experiments:** the hypothesis, the variants, the share of users on each, the measure aimed at and the measures that must not get worse, the result with its uncertainty, and the decision.
- **The literature:** papers with their authors, abstracts and citations, their versions, and notices of correction or retraction.
- **Records of science:** a study plan frozen with a date; a trial's registration with the history of its changes; data with an identifier; a researcher's identifier with their works.

## The six things

| Thing | In this family |
|---|---|
| Kind (ask, promise, report) | Mostly reports. The best practice of science puts a promise in front of the report: a protocol, or a registered plan that says before the data what will be done and how it will be judged. The report can then be checked against it. In an evaluation of a model, the test set is the ask, the output is the answer and the score is the report. |
| Who | Authors, analysts, annotators, witnesses. Reviewers of papers are often kept anonymous so that they will speak freely. |
| When | Dates carry priority: who found it first. A witness's signature, a preprint's posting date and a registration made before the data are all ways of proving when. |
| Basis | The centre of the family. From a claim back to the figure, the analysis code, the raw data and the instrument. For a model: the data, the code, the random seed and the environment. |
| What it answers | A result answers a hypothesis or a registered plan. A paper cites what it rests on. A replication answers an original. A retraction answers a paper. |
| Who may read | Open science at one end, trade secrets at the other. Patients' data is protected. |

## Exits

- **The result holds:** accepted, and better, repeated by someone else.
- **The report was wrong:** corrected, or retracted. A retracted paper stays, marked.
- **The hypothesis fails:** a null result. Most are never published, so the report is never filed and nobody else learns of it.
- **The question is changed after the answer is seen.** This is the fault that registered plans exist to prevent: presenting what was found as what was looked for.
- **A laboratory result out of specification:** investigated. A retest is allowed only for a documented cause, never until the answer comes out right.
- **An experiment on a product:** shipped, not shipped, or inconclusive and extended.

## Test sites as tools

Wind tunnels, vacuum chambers, vibration tables, engine test stands and flight test ranges are tools of this family and are kept by nobody's software. Each is scarce and booked far ahead, so time on it is a budget. A test there starts from a plan agreed with the site, passes a readiness review, runs under a named conductor who may stop it, and ends in a data package with stated uncertainties. The site differs from the real conditions (walls, gravity, scale), and an honest report says how.

## Forecasting

- **Prediction markets:** people stake money or reputation on outcomes, and the price is read as a probability. Forecasters are scored when the future arrives, so a report about the future is finally checked, and a forecaster's record follows them.
- **The Delphi method:** experts answer alone and unnamed, see the spread of the group's answers, and answer again. Names are hidden so that rank does not decide.
- **War games:** two sides play a contest out to find what a plan missed.
- **Scenario planning:** several futures worked through, in place of one forecast.
- **The premortem:** before starting, assume the project has failed and have each person write down why. It makes bad news safe to say in advance.

## Speak to them

File formats that can be read as text or JSON. Small command lines. Libraries for Python and R. And open REST interfaces on most of the public registers.

Things an agent gets wrong:

- **Citing from memory.** An assistant's recollection of a paper's authors, year and findings is often wrong and sometimes invented. Look it up, give its identifier, and check whether it was retracted.
- **Reading a preprint as reviewed,** or one study as settled.
- **Trusting a notebook's saved output.** Cells may have been run out of order. The output on the page need not come from the code on the page.
- **Running someone's notebook.** It is their code, with the runner's access.
- **Judging a model on what it was trained on,** or reading a benchmark score as ability. A score given by another model is a report by a model.
- **Looking at an experiment early and stopping when it looks good.**
- **Altering raw data.** Never. A departure from the protocol is written down.
- **Hammering a public register,** or identifying the client with someone's personal details.

## Same thing elsewhere

A result is in the notebook, the analysis script, the figure, the slide, the paper and the press release, and each step drops caveats. A paper exists as a preprint and as a published article under two identifiers. A researcher's name is spelled several ways.

## Patterns frozen in

G4 (who said it, when, on what basis), the centre. G9 (unknown is a value), as the error bar, the null result and "inconclusive". C3 (every ask says how it will be answered) and C4 (the plan to check is not the check), as the registered plan and the data. E12 (a second pair of eyes), as the witness, the reviewer, the second annotator and the replication. G5 (nothing erased), for raw data and for retracted papers. G3 (a name that does not change), for papers, data and people. A11 (tell the others what broke). C9 (try it early where it is cheap). A13 (build it to find out what it is for). E5 (the goal slides), as the question changed afterwards. E8 (the measure becomes the goal), as tuning to a benchmark and counting citations. E13 (meet the mismatch before it is written), as the premortem. C13 (decide once, write why), as the trade study.

The practice the family was made to carry: say beforehand what you expect and how you will judge; keep the raw record untouched; write down what you did as you do it, including what went wrong; say how sure you are; let someone else check and try to repeat it; publish what failed; and correct in public.

## Hollow use

Signs visible in the record:

- A laboratory notebook written up weeks later. Witness signatures in a batch.
- A notebook file with a default name, cells out of order, and results nobody can run again.
- Runs logged without the version of the code. A "best" model that cannot be traced to its data.
- An evaluation run once. A test set that leaked into training.
- One annotator, and agreement never measured.
- Analyses tried until one passed.
- An experiment whose measure was chosen after the result, or that shipped whatever the result.
- Papers cited and not read.
- A registered plan so loose that anything fits it. Data "available on request".

## Used for what it was not made for

Counts of citations as a measure of people. A preprint server as the final place of publication. A notebook as a production system. A benchmark as advertising.

## Forms and frameworks

- **Technology readiness levels:** nine steps, from a principle observed to a system proven in service, each defined by what evidence exists and in what environment. A scale for how far a claim has been proven. Scored by the hopeful, it rises; an independent assessment is the remedy.
- **The trade study:** alternatives scored against weighted criteria, with the choice and its reasons written down. **The Pugh matrix** is its plain form: each alternative is marked only as better, the same or worse than a reference on each criterion.
- **Design of experiments:** choose the runs, randomize their order and repeat some, so that each effect can be told from the others and from chance.
- **Build-measure-learn:** make the smallest thing that tests a belief.
- **The after-action review:** four questions straight after an event. What was meant to happen? What did happen? Why the difference? What will we do next time? It is the loop, asked aloud with rank set aside.
- **The retrospective:** the same at the end of each cycle of work. Its usual failure is a list of actions nobody takes.
- **TRIZ:** a catalogue of ways problems have been solved, drawn from the study of many patents, on the view that most problems were solved before in another field.
- **Peer review:** a manuscript goes to an editor, who asks reviewers for reports. The author answers each point in writing, and the editor decides. That reply, point by point, is "what it answers" made explicit.

## Skip

League tables. An agent needs, for a result, the plan made before, the raw data, the version of the code, who checked, and the identifiers.

## Without it

A finding is a report with its basis. A plain record that kept, for each claim, the plan made beforehand, the raw data, the version of the code and who checked would be the laboratory notebook that science has always asked for. What stays: instruments and test sites, the engines of computation and statistics, the archives of the literature, and independent people willing to check.

## A member with no harness

Ask it, reading only:

1. Its kinds of record, and who may read them.
2. For one result: what was planned before; where the raw data is; the version of the code or protocol; who did it and who checked; how sure it is.
3. What was changed afterwards.
4. What was tried and not reported.
5. The identifiers of the work, the data and the people.
