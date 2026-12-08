# sharu

Keep your own model of a project in one ledger, in three kinds of statement, so that you or an agent can see what is still unanswered.

- `shall`: something is required
- `will`: someone promises something
- `is`: something is so

A person can make any statement official. A `shall` or a `will` stays open until it is answered. That is the whole model: requirements, tasks, test results, time entries, risks and nonconformances are all one of the three.

## Try it

Needs Python 3.8 or newer and nothing else. Tested on 3.11.

```
python sharu.py init --me sam
python sharu.py shall thing:rig/spine "The spine shall bend 90 degrees without self-intersection."
python sharu.py will activity:spine-weights "Finish spine weight painting." --due +2d
python sharu.py did activity:spine-weights#1 "Painted the lower spine." --mins 45 --answers me-0002:fulfils:0.5
python sharu.py status
python sharu.py horizon week
```

Through a working day, say what you are on and note what you find. The time charts itself:

```
python sharu.py focus source:doc/spec-rev-c "reviewing section 3" --title "System spec, rev C"
python sharu.py note "Leak rate has no check defined."
python sharu.py focus source:email/thermal-question "answering"
python sharu.py focus --stop
python sharu.py day
python sharu.py about source:doc/spec-rev-c
```

## With an agent

Point a coding agent at this folder and tell it to follow [AGENTS.md](AGENTS.md). Then talk to it: what you did, what you promised, what someone needs, what you found. It writes the statements, labels its own guesses as assumptions, and tells you what is open, overdue or contradicted. It never makes anything official; only you do.

Pointed at a project it has not seen, the agent first writes the model it assumes (the breakdown, the requirements, how each is checked, what has been promised) and asks you to confirm the assumptions that matter.

## What is here

| File | What it is |
|---|---|
| [sharu.py](sharu.py) | The tool: one file, standard library only |
| [AGENTS.md](AGENTS.md) | How an agent operates it: the language, the rules, the commands |
| [tests/](tests/) | `python -m unittest discover -s tests` |
| [examples/self/](examples/self/) | The tool's own requirements, kept in its own ledger: `python sharu.py --dir examples/self status` |

## State of it

This is a first version.

- **Checked:** the tests pass, and importing a seven-requirement SysML v1 model gives the same open requirements as an independent traceability script.
- **Not yet:** a trial of a real agent session, translators beyond the two that exist (a CSV table, and SysML v1 saved as UML XMI), several people sharing a ledger, and any protection beyond labels.

## Where a ledger may live

This repository holds the tool. It never holds a ledger of real work, and `init` makes git ignore the ledger folder. A ledger about an employer's work belongs only on machines, and only in front of models, that the employer has approved for that information.

## License

Not chosen yet.
