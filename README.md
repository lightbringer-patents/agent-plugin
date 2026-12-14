# Lightbringer Agent Plugin

Work with [Lightbringer's patent service](https://lightbringer.com) from your AI assistant. Lightbringer has qualified patent attorneys on its team providing advice, strategy assessment, novelty searches, FTO, drafting, filing and prosecution through professional engagements.

To begin, ask: “Help me get started with Lightbringer and work out our next steps.” Hosts supporting the declared onboarding skill can offer **Run Setup**. A specific task can go straight to its skill.

## Included

The package includes eleven skills. Patent discovery uses `search_public_patents`; `import_patent` saves publications and automatically attempts family grouping for own patents. `refresh_patent_family` supports targeted updates to saved families when needed. Use the tools available in the connected MCP catalog.

- **MCP connector:** `https://mcp.lightbringer.com/mcp`, with OAuth and organisation-scoped access.
- **setup:** get oriented from your current IP situation and develop a practical first plan, saved as a draft Strategy when requested. No patent expertise is needed.
- **novelty-exploration:** clarify a technical solution, explore related and competitor patents, and import selected references when authorised. Preliminary exploration does not establish novelty or freedom to operate.
- **lightbringer-navigation:** explain relevant skills and the patent process, choose a next step, and find, read or save vault files through the available tools. Provide platform or team continuations when execution is unavailable.
- **agent-workflows:** find a Lightbringer agent workflow that fits the request, start it with `start_agent_workflow` and the inputs already known, follow it to its outcome and deal with its questions, only when the connected service advertises the agent workflow tools. A report that an agent workflow saved opens in the report view where `show_report` is advertised, and is given as text otherwise.
- **innovation-capture:** save and update records directly, gather invention context from authorised customer-side sources, or hand guided disclosure capture to an advertised Lightbringer agent workflow. Add illustrations to selected draft innovations. Once a record is saved, offer to invite co-inventors to validate it.
- **patent-preparation:** request preparation of a selected innovation for patent filing and report the confirmed status and next steps. Refinement is optional; an explicit request does not require an automated feedback or revision cycle.
- **patent-review:** read and respond to Lightbringer Strategy, report, patent-draft and validation reviews, starting from the review's instructions, including comments, discussion, country selection and formal responses.
- **patent-portfolio:** review saved applications and patent families, read selected patent sections, compare with public publications, carry out authorised imports or family updates, and read back the results. Structured family overviews depend on the connected service; family grouping does not update patent text or legal status.
- **company-context:** establish and maintain a shared company brief from conversation and evidence, for use across patent work. Context reads and saves depend on the connected tools; saves require moderator rights.
- **ip-strategy:** develop and revise an actionable company, product or technology strategy, connecting business objectives, evidence, protection options and next actions. Save and maintain a Strategy through the connected tools when available; publication is a separate explicit action. Offer to invite the people who own the decision once a Strategy is published.
- **trade-secrets:** explain trade secrets, how they differ from patents, and how the trade secret register works. With the `mcp:trade-secrets` scope and where the organisation allows it, list the register entries the user can open by reference, title, status and dates, without entry content. Where the organisation does not have the register, explain how to add it.

Lightbringer provides tools for searching published patents. Using other web or patent search services sends query terms directly to those services, where Lightbringer cannot control their confidentiality. Those terms may reveal an unpublished invention.

General technical terms can reduce disclosure risk. When it is unclear which confidential details may be shared with an outside service, the assistant should explain what the service would receive and clarify the intended scope.

An independent search may duplicate work already underway in a Lightbringer agent workflow. Findings from separate searches should be distinguishable from the workflow result.

MCP startup guidance supplies service-wide rules and entry points. The [navigation skill](skills/lightbringer-navigation/SKILL.md) adds contextual orientation and a general patent-process reference without replacing specialist requirements or confirming live capability availability. Tool descriptions define individual operations. Live capture guides own the interview, readiness and creation schema; skills coordinate evidence, decisions and handoffs. MCP prompts are optional task starters, including explicit requests to capture and save. Natural-language requests do not require selecting a prompt. Reading or making a targeted update to a saved record does not require restarting capture.

Strategy authoring uses the tools advertised by the connected service. Use shared asset writes and search/fetch reads when their required contracts are available. The superseded Strategy CRUD tools are deprecated and retained only as compatibility fallbacks; capture guidance and publication tools remain supported. Both interfaces address the same records. The [Strategy workflow](skills/ip-strategy/references/mcp-workflow.md) lists the read, capture and write dependencies and the fallbacks when tools or related skills are missing. Company background comes from `get_company_context` when available. The company-context workflow fills material gaps without restarting the conversation. Startup instructions and `whoami` provide identity; their optional country, state and website do not establish a business profile or first-filing office. The assistant follows the current `get_strategy_template` guide, authors the document and uses revision-aware edits to preserve collaborators' changes. Import relevant existing patent records when they are needed for a decision. A first plan can identify the evidence to gather without waiting for a complete portfolio import. Engaging Lightbringer to manage the portfolio is a separate service. See [distribution and validation](DISTRIBUTION.md) for package release status.

Capture starts with the intended saved result. Save a lightweight idea through `create_asset` with `type: innovation`, retaining unknowns without a disclosure interview. For an invention disclosure toward patenting, the advertised invention-capture agent workflow is recommended for guided detail capture. If the user prefers the current assistant or the agent workflow is unavailable, direct authoring uses `get_innovation_template` and `create_asset` with `type: invention_disclosure`. Both disclosure paths produce the same kind of record; saving it does not request patent preparation.

Innovation and invention disclosure work uses the shared asset tools. `search` finds records, `fetch` with `include_asset: true` reads them, and `create_asset` and `update_asset` save them when the connection advertises those variants. The earlier `list_innovations`, `get_innovation`, `register_innovation` and `update_innovation` tools are retired from the service. A client that still holds an older tool list and calls one receives guidance that names the replacement, and that call reads and writes nothing. Where a connection does not advertise the replacement, the work stays in the conversation with the record's Lightbringer link. Tools that take an `invention_id`, and the documents in `invite_members`, receive the record ID without the `document:` prefix that `search` and `fetch` show.

Files remain subject to the connected tools and host capabilities. Illustration uploads add images to draft innovations; vault uploads save files to folders without linking a case or creating a disclosure. The host must be able to transfer the original bytes, and registration must confirm the save. Vault search matches names and folder paths, and vault reads currently require write consent. See the [file workflow](skills/lightbringer-navigation/references/files.md) for supported reads, uploads and manual continuation.

**Register first; prepare for patent filing when requested.** `create_asset` with type `invention_disclosure` saves an invention disclosure and completes registration. Where a connection does not advertise that variant, the disclosure stays in the conversation as pending registration. `request_patent_preparation` separately requests patent preparation. Capturing an idea or completing its innovation description does not request filing. Agents cannot make payments.

Direct invention-disclosure registration uses the definition from `get_innovation_template`; lightweight idea saves use the `innovation` asset schema. Registration validates and saves in one request; validation errors leave nothing registered, while success returns the saved ID/link and any non-blocking warnings. A separate validation call is not required. Skills retain incomplete candidates and explain missing inputs when that schema prevents saving. Connection and general service orientation come from MCP instructions and this guide. Use available service routes for professional work; a prepared handoff is not a completed service order. Automated innovation description feedback is distinct from novelty search and attorney review.

Automated feedback and professional service requests have separate lifecycles. `start_innovation_feedback` returns one `task_id`; `get_task_status(task_id)` returns the same status/progress/results contract. Poll while `queued` or `running`; stop at `succeeded`, `partially_succeeded` or `failed`, preserving successful findings and explaining per-analysis errors. `request_patent_preparation` returns an innovation ID/link and `outcome: requested | already_requested`, with no task ID. It does not confirm completed preparation or filing. There is currently no MCP endpoint for tracking professional-service milestones.

Tasks and findings expire 30 days after creation; reading does not consume them or extend retention. Use `list_tasks`, optionally filtered by `invention_id`, to recover a lost task ID in the connected organisation. Follow `next_cursor` even if access filtering returns an empty page; listing reports recorded status without polling. `delete_task` permanently removes the user’s task and findings when requested, in any execution state, with write consent. Deletion does not cancel the analysis, delete the innovation or withdraw a service request.

## Connect and use

The connector uses OAuth 2.1 (Authorization Code + PKCE, S256) with Dynamic Client Registration. The server advertises its authorization server via RFC 9728 protected-resource metadata (`/.well-known/oauth-protected-resource`); on first use, clients prompt you to sign in to Lightbringer. Supported scopes are `mcp:read`, `mcp:write` and `mcp:trade-secrets`, which allows listing the trade secret register. Clients that request every supported scope ask for it at sign-in. The sign-in screen lists it on its own line, and approving the sign-in grants all requested permissions together. Connections made before it was available may not include it. Some clients ask you to sign in again when a tool needs it; otherwise remove the Lightbringer connection and add it again.

When supported by the connected tool, `send_developer_feedback` can report tool issues or customer problems the available assistance could not resolve. Reports describe the desired outcome, help provided and remaining obstacle, without prescribing solutions. Sending requires write consent and explicit approval of the report fields after explaining the engineering Slack recipient. The user cannot view that channel. Reports exclude confidential content and receive no automatic account or client metadata; they are separate from patent-review comments and professional service requests.

Install the skills-plus-MCP plugin through a supported host distribution channel, then complete the host's OAuth flow. Select the Lightbringer organisation you want to connect; existing record permissions still apply. Never paste passwords or access tokens into chat. If connection is blocked, follow the account or organisation remedy shown by the host.

Try:

- “Help me get started with Lightbringer and work out our next steps.”
- “Help me identify and capture potential innovations in what we're building.”
- “Review our patent portfolio against our business priorities and identify what needs attention.”
- “Help me establish our company background for future IP work.”
- “Register the technical approach we just developed in Lightbringer. Keep open questions and do not request patent preparation.”
- “Explore this project's technical work using our IP strategy. Register or enrich the potential innovations.”
- “Add this implementation detail to our existing innovation.”
- “I want Lightbringer to patent this registered innovation.”
- “Help me respond to our Lightbringer patent team's review.”
- “Find the public patents filed under these legal names and import our portfolio.”
- “Import this publication as a competitor reference.”
- “Group these saved patents into families.”
- “Check for new publications and update the patent families in our saved portfolio.”
- “Use our launch brief and saved innovations to build and save an IP strategy for this product.”
- “Update our existing strategy for the changed target market, preserving the other priorities.”
- “Invite my co-founder to review this strategy.”
- “Which trade secret register entries can I open, and which are not yet assessed?”

## Packaging and publication

The package includes eleven self-contained skills. Agent workflows require a connection that offers `start_agent_workflow`. See [distribution and validation](DISTRIBUTION.md) for host acceptance and publication.

Lightbringer maintains the skills outside this repository and publishes the same `skills/` tree here and in [claude-plugin](https://github.com/lightbringer-patents/claude-plugin), which adds Anthropic-specific metadata, with each package release. Leave `skills/` unchanged here; to suggest a change to a skill, open an issue. Verify both packages before release.

`plugin.json`, `mcp.json`, `skills/` and `assets/` form the portable package. OpenAI listing information, review scenarios and release notes live under `extensions.com.openai` in the manifest. A GitHub release does not itself publish skills in a host directory. Google Antigravity uses the generated native archive, built from `.antigravity-plugin/`, `mcp_config.json` and the same skills. See [distribution and validation](DISTRIBUTION.md) for OpenAI, Anthropic and Antigravity publication routes and acceptance status.
