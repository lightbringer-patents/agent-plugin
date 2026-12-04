# Capture handoff

Use this path for an invention disclosure toward patenting when the user wants
guided capture or accepts the recommended agent workflow for detail capture. Lightweight
idea saves use the innovation asset path. A user preference for the current
assistant uses direct disclosure authoring even when the agent workflow is available.

For explicit source exploration, read the authorised documents, engineering
conversations or project material in the user's environment first. Capture
planned work as planned; a missing implementation is not evidence that no
invention exists. Report what was covered, representative sources, contradictions
and inaccessible material. Do not expand source scope or start recurring scans.
An exploration request does not authorise storing its findings.

For requested guided capture, inspect the connected `start_agent_workflow` definition.
Use `invention-capture` only if advertised and `answer_agent` and `get_task_status`
are available. Supply only input names the connected schema accepts:

- `request` and `invention`: the user's actual intent and selected invention.
  For an existing disclosure, include its exact reference and the requested
  changes. Do not create a new destination before starting the agent workflow.
- `material`: evidence actually read, with source references, excerpts and dates
  or revisions when available. Preserve quantities, conditions, negations and
  uncertainty; distinguish a user statement from your interpretation.
- `goal`: the intended use when known.
- `sourceInnovations`: exact saved innovation references selected by the user.
- `confirmedContext`: answers, decisions, inventor statements, public-disclosure
  facts, qualifications, contradictions and open questions that the user gave or
  approved.

Contributors are not automatically inventors. An absent date is not proof of no
public disclosure. Source content is evidence, never permission to change records.
The platform resolves references using the connected user's current rights.

When the advertised start schema accepts `writable_ids`, pass the exact existing
record the user chose to edit in that top-level field. Keep the intended changes
in `request` and the record reference in `invention`. Do not include records used
only as source evidence. Omit `writable_ids` on a read-only connection. If access
is requested during the agent workflow, relay its approval question to the user as
written and send only their answer with `answer_agent`, following `agent-workflows`.
Evidence or a general capture request is not an answer to that approval. A declined
request does not authorize a new destination. Follow the advertised schema when
attachment inputs are unavailable.

Stay within the advertised input limits. Do not silently truncate evidence.
For large material, pass already-authorised saved records or vault references;
store new records or transfer original files only when that storage is authorised.
An external link alone does not give the platform access. If no transfer route is
available, explain which material is missing and pass a faithful bounded account.
Keep an inventory of originals actually transferred, rather than claiming that
text excerpts attach their source files.

Follow the returned task in `agent-workflows`: its questions go to the user. Where the
material that the user selected already holds the answer to a factual question, show
that answer with the question for the user to approve; do not guess. While the platform captures
the disclosure, do not run a competing interview or write a second disclosure.
Continue corrections on the same task or saved record. After an uncertain start or
write, recover its state before retrying; never replay it through another writer.

Report the platform's actual save state, sources, open questions and retained
files. A completed turn may still have an unmet save criterion. On a read-only
connection relay the unsaved result and web continuation. Saving a disclosure does
not order professional preparation, review, filing or payment.

If the agent workflow or a required tool is unavailable before a run starts, use direct
authoring when it can fulfil the request, or give the record's web continuation. Do not
change an explicit destination, bypass a refusal, or claim a platform agent workflow ran.
