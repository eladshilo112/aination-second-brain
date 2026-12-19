# AINATION Second Brain

Elad Shilo | AINATION · v1.0.0 · [עברית](README.he.md)

Find the original behind an answer and check which revision was accepted. Start with one question and one skill. All ten procedures work independently as text. No account, plugin, Python or internet connection is needed for the paper exercise.

## First run

1. Open the [catalog note](examples/Obsidian/Catalog.md) in a text reader. Ask “Which cover did the editor approve?” Follow C1 to [the original](examples/Dropbox/C1.md). Read Design and Review together.
2. Expect **amber, C1 revision 1, approved by the editor on 10 January 2026**. Ask “Did the editor approve teal?” Expect **no recorded approval**. A proposal appears in the same file.
3. Reverse the lookup. Start at the original and find C1 in the vault. Expect the Catalog note. In [the graph](examples/graph.json), find the object cover and read its incoming relationship as “catalog uses cover”.
4. In your own workspace, identify the authorized Dropbox root and the separate Obsidian vault. Keep originals in place. Put stable IDs and permitted pointers in the index. Cross-folder links in this example work in a filesystem Markdown reader. If an app cannot leave its vault, search the other root for C1 manually. Verify that local files are downloaded before going offline. Record the snapshot date. Local access cannot establish live sync.

## Choose a skill

* [second-brain-audit](skills/second-brain-audit/SKILL.md) · Audit why a lookup fails or two stores disagree before proposing changes.
* [second-brain-architect](skills/second-brain-architect/SKILL.md) · Design a two-store workspace for an existing collection or a new project.
* [context-router](skills/context-router/SKILL.md) · Select the minimum evidence for a specific question without loading a whole archive.
* [knowledge-graph](skills/knowledge-graph/SKILL.md) · Model evidence-backed relationships and test navigation in both directions.
* [conversation-to-skill](skills/conversation-to-skill/SKILL.md) · Extract a repeatable, testable skill from a dialogue and corrections.
* [decision-memory](skills/decision-memory/SKILL.md) · Recover a decision, its scope and supersession history while separating proposals.
* [meeting-to-knowledge](skills/meeting-to-knowledge/SKILL.md) · Distill a meeting into traceable decisions, commitments and unanswered questions.
* [knowledge-maintenance](skills/knowledge-maintenance/SKILL.md) · Plan reversible repairs for broken references, duplicate notes and stale ownership.
* [workflow-builder](skills/workflow-builder/SKILL.md) · Design a staged process with explicit handoffs and measurable human review.
* [memory-verifier](skills/memory-verifier/SKILL.md) · Test recall independently against originals, including stale and unsupported answers.

## Optional installation

Inspect the chosen SKILL.md. Copy its enclosing folder, with its exact name, into a personal skill directory supported by your client. For a Codex setup using `~/.agents/skills`, the result for context-router is `~/.agents/skills/context-router/SKILL.md`. Stop on an existing name. Keep the license with redistributed copies. Reload the client, request the skill by name and try the synthetic question in a fresh conversation. Verify discovery locally. If unavailable, read the steps manually or supply them to a trusted local assistant. A hosted assistant may transmit inputs. Keep confidential files out of unapproved services.

## Optional offline check

From this directory with Python 3.9+ and its standard library, run

```sh
python -B check_graph.py examples/graph.json
python -B -m unittest -v test_graph
```

Expect PASS with 2 nodes, 1 source and 1 edge, then 10 passing tests. Exit 1 indicates an invalid graph or read failure. Exit 2 indicates incorrect usage. Indexes in errors start at zero.

Use the example as the exact JSON schema. The three arrays must be nonempty. Every field is a nonblank string. Nodes and sources share unique IDs of up to 64 lowercase ASCII letters, digits or hyphens, starting with a letter. Edges connect node IDs and reference a source ID. Include only accepted evidence with status `approved`, a locator, revision and approval reference. Keep drafts separately.

The checker tests structure and internal references only. It never follows a locator. A fabricated approval string could pass. Reopen each original and compare its wording, version, authority and permitted use. Review any proposed change separately before acting.

## Credits and scope

Original procedures, bilingual exercise and checker by Elad Shilo | AINATION under the [MIT license](LICENSE). The following works supplied concepts. Their authors retain their rights.

* Jake Van Clief and David McDermott, [Interpretable Context Methodology](https://arxiv.org/abs/2603.16021), v2, March 2026. A reference for staged work and selective context.
* RinDig, [ICM Architect](https://github.com/RinDig/icm-architect/blob/main/SKILL.md) and [forms](https://github.com/RinDig/icm-architect/blob/main/references/forms.md). References for workspace organization and choosing a structure.
* Selected video moments are linked in each skill. Additional context on [inputs and outputs](https://www.youtube.com/watch?v=aCtEdO4BGlY&t=83s), [outcomes](https://www.youtube.com/watch?v=6AzLk2-kWyY&t=1677s), [routing](https://www.youtube.com/watch?v=6AzLk2-kWyY&t=1957s) and [code](https://www.youtube.com/watch?v=6AzLk2-kWyY&t=2722s). These pointers cover selected ideas only.

[Ten self-contained practice cases and answer key in Hebrew](WORKSHOP.he.md)
