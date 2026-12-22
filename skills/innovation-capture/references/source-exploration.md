# Source exploration

An innovation can range from a vague idea to a detailed technical description. Explore problems in customer and operational sources and approaches in engineering sources; link them where evidence permits and retain open questions.

Autonomy: establish which sources to explore and whether the user wants findings registered. An analysis-only request does not authorise saving. Carry out requested registration and updates without asking for the same approval again. Ask when missing information prevents faithful capture or changes the scope. Patent preparation, paid engagements and formal review decisions are separate actions. Search for existing records before registering each concept; do not wait for the entire exploration to finish to save supported findings.

### Phase 0 — scope and sources

- Sort available connectors: problem-side (support, CRM, product analytics, feedback, incidents, bug reports) and solution-side (code hosts, project trackers, doc stores, engineering chat); some serve both.
- Broad request → propose a concrete scope (projects, repos, folders, time window) in the brief.
- One side missing → plan one-sided mining; note it in the brief and the summary.
- Read [source-specific guidance](source-mining.md) before harvesting.

### Phase 1 — strategy, brief, harvest

Locate the strategy context in this order:

1. Prefer `search` with `category: "strategy"` and `fetch` when the connection advertises these contracts. Use returned canonical references and request `include_asset: true` only when advertised for structured Strategy state. Use available `list_strategies` and `get_strategy` only as compatibility fallbacks when the replacement operation or required read contract is unavailable; do not choose them when the preferred path is usable. Favour `PUBLISHED` strategies whose scope applies to the exploration and read multiple applicable strategies rather than assume only one exists. Keep `DRAFT` records and records with unknown publication status separate as proposals. Publication makes a strategy shared context; assess its content without treating every recommendation as an adopted decision.
2. Use reports as supporting evidence when Strategy reads are unavailable, no applicable published Strategy is accessible, or the selected strategies leave relevant decision context uncovered. Search `category: "report"` for the relevant subject; titles such as "Intellectual Property Strategy Report" and "Patent Drafting & Prosecution Strategy Report" can help locate reports but are not required. Read promising results with `fetch` and assess their scope, dates and evidence of adopted decisions. The category also contains Strategy records, including drafts visible to managers; a search hit or familiar title is not evidence of adoption. Resolve Strategy hits through the available read path above, and otherwise keep uncertain publication or adoption explicit.
3. Read supplied strategies and relevant meeting notes as additional evidence. Distinguish proposals and recorded decisions, and surface conflicts with the published strategies or report decisions rather than silently replace the direction. If no adopted direction can be established, state the working assumptions.

Extract focus areas, priorities and jurisdictions supported by the selected context; use them to annotate fit, not to exclude potential innovations. Identify which strategy or report supports the lens and retain unresolved conflicts in the brief.

When no applicable strategy is found, include a brief recommendation to create one in Lightbringer so future exploration can follow agreed business objectives and protection priorities. State lookup limits, offer to develop a relevant existing draft where available, and use `ip-strategy` or the connected capture guidance if the user wants to proceed. Continue authorised exploration with explicit working assumptions while strategy creation remains a recommendation.

Present a short brief: scope; sources (with any one-sided note); strategy lens or defaults; what follows (analysis, or requested registration/enrichment, with open questions and a closing summary). If source scope or permission to save is unclear, ask for clarification before that work. Otherwise continue using the authorisation already given.

Harvest:
- Problem sweep: recurring, evidenced pain; prefer converging themes over single anecdotes; capture what fails, for whom, conditions, frequency, apparent technical cause.
- Solution sweep: shipped projects, PRs, design docs, ADRs, remediations; capture mechanism, motivation, technical detail (parameters, embodiments, benchmarks).
- Pair via existing trace links (ticket → issue → PR, docs citing incidents); otherwise by theme and timeframe, marked inferred. Outcomes: **paired** (innovation description candidate); **unpaired problem** (summary's unresolved problems); **unpaired solution** (reconstruct the problem from the artifact, mark reconstructed for inventor confirmation).
- Coverage audit: every in-scope source ends with findings or an explicit "nothing found because X". A substantial project with zero yield gets a mandatory second look first.

### Phase 2 — context

- Complete these read-only checks before presenting findings, including for analysis-only requests and concepts discussed earlier in the conversation. Search current records for each newly identified concept; an earlier search for a different idea or a remembered save does not establish whether this concept already exists. If access prevents the check, report overlap as unverified rather than call the finding new.
- Per harvest theme, `search` categories `innovation`, `application`, `patent` (add `competitor_application`/`report` where relevant); track the theme×category matrix until every relevant cell is queried. `fetch` promising hits; assess overlap, continuations, conflicts.
- Check prior runs: `search` in the `innovation` category with relevant concept terms, and their review outcomes via `list_reviews` (open and closed) + `get_review`. Reuse identical concepts and add new supported context through authorised updates, including to a previously rejected innovation when the tool permits. Preserve its decision history; never duplicate it to bypass a prior decision. If updates are unavailable, explain the limitation.
- The search index updates asynchronously — vary query terms before concluding absence.
- Use patent research to fill specific framing gaps. Treat a requested novelty search as a separate task. For public searches, follow the [search privacy guidance](service-conduct.md).

### Phase 3 — distinct ideas

Read [idea identification](idea-identification.md). For each pair:
- Distinct = separate technical problem or materially different mechanism. Never create two innovation records in one run for the same inventive concept.
- Record: inventive concept, problem with evidence, differentiators vs Phase 2 findings, sources on both sides, strategy alignment, combine-vs-separate reasoning.
- Retain the role actually stated in each source, such as author, proposer or contributor. Confirmed inventorship and a complete or sole-inventor statement need support for that specific concept; do not transfer an inventor list confirmed for a different innovation. Preserve unconfirmed attribution as such in both findings and saved records.
- Record eligibility or patentability uncertainty as a question for the Lightbringer patent team. Such uncertainty does not prevent registration. Frame the observed technical contribution without inventing one.
- Portfolio overlap: register distinct improvements as related innovations naming the related record; enrich identical concepts instead of duplicating them (summary note).
- Thin documentation: retain the potential innovation and its open questions. Use the current template honestly; if the deployed schema prevents saving it, report it as pending registration, give the missing inputs, and ask for the minimum clarification or offer the platform/team route. Never silently drop it or claim it was saved.
- No potential innovations → say so. Never manufacture innovative significance from a source label or a problem alone; retain vague ideas when the available context supports their innovative significance.

### Phase 4 — author and register

First choose the intended result using the main capture skill. Saving mined ideas uses `create_asset` with `type: innovation`, preserving incomplete candidates without the disclosure template. Developing a selected idea into an invention disclosure toward patenting recommends the advertised capture agent workflow for detail capture; direct authoring remains available by user preference or when the agent workflow is unavailable. Read [direct workflow](direct-workflow.md) for record-type and shared-interface selection. The registration sequence below applies only to the direct disclosure path, not lightweight innovations or an active agent workflow. Only when saving is authorised, read [authoring guidance](lightbringer-authoring.md). For analysis-only requests, proceed to the completion summary without registering or updating records. Per idea: `get_innovation_template` (once per session; author against what it returns), draft the strongest supported definition with resolved detail in the main fields, then save it with a descriptive title through the `create_asset` `invention_disclosure` variant. If that variant is not advertised, retain the idea as pending registration with its drafted definition and offer the Lightbringer link. It validates before creating anything. Correct reported validation errors from supported context before retrying, or report missing inputs. Creation completes registration even when non-blocking warnings are returned; include those warnings in the summary without registering again. For an existing concept, read it with `fetch` and `include_asset: true` and use `update_asset` at its current revision instead, checking the write outcome. If that variant is not advertised, keep the proposed changes in the summary.

### Phase 5 — refine

When innovation description refinement is part of the mandate, use `start_innovation_feedback` (focus `all`, with the record ID without its `document:` prefix); it is automated innovation description analysis, not a novelty search. Otherwise stop after registration/enrichment. If analysis is `queued` or `running`, poll `get_task_status` with its single `task_id` and author other innovation records meanwhile. Stop polling at `succeeded`, `partially_succeeded` or `failed`; preserve findings and report per-analysis errors. Apply fixes supported by harvested context via `update_asset` (send complete replacement text for each rewritten section, or `changes.textEdits` for small corrections when the tool lists it). Information only the inventor has stays an honest gap. One pass; a second only after substantial rewrites.

### Completion — registration and enrichment

Return a chat summary with source coverage, strategy used, related records, and a compact list of identified innovations. For each, include evidence, registered/updated record link when saved, open questions, and actual outcome. Mark analysis-only findings as not registered. Clearly identify anything pending registration because of missing input or a tool limitation. Include genuine zero-yield sources and unresolved problems without inventing innovations.

A downloadable Markdown report is optional when the host supports files; a local filesystem is not required. Registration is complete without `request_patent_preparation`. A user's later request to have Lightbringer patent a selected innovation follows `patent-preparation`, with explicit patenting intent.
