# Bonk.io Internals

## Product specification v2.0

13 December 2026 | Consolidated product discovery | Owner: Bonkverse maintainer

A comprehensive plan for the Bonk.io knowledge and developer platform inside Bonkverse Docs. This specification consolidates all seven discovery rounds (139 questions), retains the original 268-article research backlog and extends it with technical references, tools, governance and a staged delivery plan.

**Mission:** Make Bonk.io understandable and actionable to anyone, from a curious player to a developer or an AI agent, without sacrificing technical precision, source evidence or ease of use.

**Status:** Product direction confirmed by Jorge's discovery responses. Proposed implementation details and unresolved decisions are explicitly labeled. This is a planning document, not a claim that the proposed product or its research is complete.

## How to use this specification

Read sections 1–3 for the product and editorial contract; sections 4–9 for the six experiences and their common infrastructure; sections 10–13 for research, release and delivery; Appendix A for the retained article catalog; Appendix B for the technical reference catalog; Appendix C for decisions and traceability. Keep this editable document synchronized with a Markdown edition in GitHub. The GitHub edition is proposed as the maintained specification once approved, not yet committed.

| Part | Contents |
| --- | --- |
| 1–3 | Product vision, information architecture, editorial standard |
| 4–6 | UX/search, Source Explorer, Playground |
| 7–9 | Ask Bonk, external agents, knowledge model and deployment |
| 10–13 | Research, verification, governance, release and development roadmap |
| Appendix A | 268 article briefs, 16 chapters, original IDs and priorities |
| Appendix B | Technical reference inventory and templates |
| Appendix C | Decision register, pilot evidence and discovery traceability |

# 1. Product vision and outcomes

## 1.1 The purpose of the product

The product is the definitive technical reference, a place to learn, a centralized collection of knowledge, a developer platform, an AI-powered research resource and a record of Bonk.io's technical history. All these roles are intentional. It is a distinct Bonk.io documentation experience within the existing Bonkverse Docs website, not a new independent brand or a replacement for official Bonk.io resources. It should empower both the community and Bonkverse's own development work.

The game source is accessible to the community, but locating, understanding and validating the relevant implementation is difficult. The value of this product is making that knowledge usable, not simply exposing raw code. It must make clear what is observed in the client, what is derived, what has been tested, and what remains unknown. The historical source archive is not a guarantee about the current live service or its server-side implementation.

## 1.2 Audiences and jobs to be done

No audience is subordinate to another. Assume readers know the game, but do not assume programming knowledge in educational articles. Reference entries and implementation guides may use technical language appropriate to their task, provided users can reach explanations of prerequisites. The same visitor may switch roles during a session.

| Visitor and situation | Desired result | Best entry points |
| --- | --- | --- |
| Player wants maximum arrow speed, disc size or timing | Exact answer with unit, scope and source; no forced reading | Search, quick answers, Reference |
| Player wonders why rollback or heavy behaves as it does | Understand the cause and recognize it in gameplay | Learn, Playground, Ask Bonk |
| Map or skin creator has a geometry or encoding problem | Identify the relevant constraint, then apply it | Reference, Build, Playground |
| Developer implements a renderer, decoder or authorized mod | Obtain native types, algorithm, tested example and version constraints | Build, Reference, Source Explorer |
| Enthusiast investigates a niche behavior or old release | Trace a source path, compare versions and distinguish unknowns | Learn, Source Explorer, historical editions |
| Research contributor investigates an abbreviated field | Find existing evidence, test the interpretation and submit a correction | Reference, research backlog, contribution workflow |
| AI coding agent needs a particular function or fact | Retrieve version-pinned structured evidence and usable context | MCP, JSON API, packages, static datasets |
| Bonkverse developer adds a feature | Reuse validated knowledge instead of manually rediscovering client logic | Build case studies, SDKs, MCP, source references |

## 1.3 Experience and non-goals

A successful visit may take ten seconds or an hour. Never force a reader to learn more than they came to learn, but never prevent them from understanding more. Quick lookup, teaching, building, experimentation, investigation and asking questions are all first-class experiences. The website must be satisfying to browse: cohesive typography, comfortable spacing, fast search, predictable navigation, and meaningful game-native media. Everything is free and accessible without an account, subject to rights and resource limits. User-supplied files remain local by default.

Do not become a shallow AI-generated wiki, an unannotated source dump, a cluttered collection of unrelated tools or a platform that obstructs simple answers. Avoid duplicated knowledge, unnecessary tracking and unsupported claims. Hosted AI is not a general coding agent at launch. Do not provide tools that manipulate live games without authorization, expose credentials or private player data, or assert undocumented server authorization. Source access in a community is not equivalent to permission to redistribute.

# 2. Information architecture

## 2.1 Six product experiences, one knowledge system

The six sections are organized by user intention, rather than by the subsystem alone. Subsystems remain the common taxonomy linking them. A topic such as arrow launch speed can have an explanation, fact record, implementation task, sandbox, source location and AI answer, all sharing the same verified fact and version.

| Section | User intent | Primary content and output |
| --- | --- | --- |
| Learn | I want to understand | Natural, focused articles, prerequisites in context, derivations, related concepts and recommended paths |
| Reference | I need specific information | Searchable facts, formulas, types, fields, signatures, constants, binary formats and symbol relationships |
| Build | I want to create something | Task-oriented tutorials, executable examples, SDK/API integration and separate Bonkverse case studies |
| Playground | I want to experiment | Authentic, isolated Bonk.io demonstrations, guided scenarios and adjustable parameters |
| Source Explorer | I want to investigate | Annotated research environment, mapped source variants, symbol navigation and local archives |
| Ask Bonk | I have a question | Verified evidence retrieval, natural explanations, version-aware citations and links |

Reference is inspired by granular community documentation such as GMMaker, but covers native Bonk.io behavior, not its modified API. Learn is deliberately authored for understanding. Build is where transformed interfaces and implementation decisions belong, clearly labeled. No requirement to duplicate all 268 briefs in every section; a vertical slice delivers the appropriate experiences for its scope, not six independent copies of the same article.

## 2.2 Navigation contract

Within Bonkverse Docs, a compact section switcher changes the contextual sidebar and main content. Include Bonk.io Internals home and a clear route back to the parent documentation home. Global search and global client-version selector remain available throughout. Use stable URLs for articles, heading anchors, symbols, evidence, playground presets and version-specific pages; preserve existing links with redirects. For the URL model, propose `/internals/{version}/{section}/...` with a stable latest-verified alias. Exact route naming is an ADR, not approved yet.

The homepage introduces the purpose in a short paragraph, features universal search, the six experiences, common questions, developer quick starts, sandboxes and recently released research. Avoid a giant promotional homepage or requiring people to choose an audience profile. Learn is topic-based; recommended fundamentals-to-advanced paths are optional and explicitly marked. Reference offers subsystem browsing, alphabetical symbol index, searchable filtered tables and related-symbol links. Build groups by task and Bonkverse case studies. Playground has a catalog, in-article embeds and full-screen launches. Explorer and Ask Bonk have dedicated pages, with a collapsible assistant accessible throughout.

## 2.3 Chapter taxonomy and rationale

Retain the original 16 chapter IDs and 268 briefs (Appendix A). The taxonomy is an editorial and research map, not six copies of the same content. Split shared physics from ability-specific mechanics and scoring because those have different responsibilities. Separate geometric models from binary serialization and editor workflows; separate recording lifecycle from replay playback, and visual rendering from state reconstruction. Keep orientation and fundamentals accessible from all chapters. Guides and tooling cross-cut the systems. Chapters 15–16 include Build and platform-specific guides rather than exclusively Learn material.

## 2.4 Editions and compatibility

Maintain separate documentation editions for major client versions. A global selector controls articles, facts, examples, source mappings, search and AI retrieval. Show the exact selected version and distinguish client version from map, replay or skin format versions. A missing article in a historical edition must say it is unavailable for that version, with an explicit link to a different edition; never silently substitute newer facts. Define major-version boundaries and the latest-verified edition via an ADR. Preserve immutable past releases and document behavior changes, deprecations, migration guidance and version-specific examples.

# 3. Editorial handbook

## 3.1 Voice: layered, natural, patient and precise

Confirmed choice D. Write as though someone who understands Bonk.io is teaching the reader firsthand, with a neutral, professional voice that does not sound like a textbook or generated boilerplate. Establish a meaningful understanding gap. Introduce relevant context in the order needed to understand the next concept. Anticipate natural questions; explain why a mechanism is useful before diving into its implementation, without claiming to know the author's private motivations. Do not rush or abruptly change context. Give an idea the paragraphs, bullets, examples or visuals it needs. Split long explanations into coherent smaller articles rather than arbitrarily truncating them.

Factual questions begin with direct answers; conceptual topics may begin with a familiar situation and lead naturally into the mechanism. Explain necessary prerequisites inside the article sufficiently for it to stand alone; link to deeper articles without requiring a detour. Do not reproduce an entire fundamentals chapter each time. Technical articles include relevant source excerpts in most cases, with approved variants, annotations, hover definitions and Explorer links where correspondence is available. Include full relevant mathematical derivations for technical topics, beginning with intuition, defining quantities and units, then deriving and working through examples. State assumptions and distinguish observed equations from explanatory derivations.

## 3.2 Content contracts by intent

| Type | Required reader outcome | Suggested structure (not a mandatory rigid template) |
| --- | --- | --- |
| Quick answer | Find the fact immediately | Value, unit, conditions, version, linked evidence |
| Learn | Understand the mechanism | Factual answer or natural introduction, prerequisites, mechanism, example/derivation, relevant implementation, source references |
| Reference | Retrieve exact technical information | Purpose, signature/type, property table, units/ranges/defaults, conditions, examples, edge cases, version, related symbols, sources |
| Build | Complete a specific task | Goal, prerequisites, version, step-by-step implementation, expected output, validation and troubleshooting |
| Case study | Learn how research informed an actual implementation | Problem, native evidence, design choices, differences, tests, limitations and project links |
| Playground | Observe or manipulate the relevant behavior | Goal, controls, native-style scenario, guided steps, reset, expected behavior, version and validation |
| Source annotation | Understand a particular identifier or expression | Concise purpose, type/parameters/return, conditions, evidence, related reference; annotation not part of raw source |
| AI answer | Resolve the user's question at their preferred depth | Direct or contextual answer as appropriate, supported claims, references, uncertainty, optional next steps |

Use short source references at the end of ordinary articles; avoid intrusive confidence labels in every paragraph. Source code blocks still link to exact ranges, and technical references expose precise evidence. Essential definitions must not depend on hover alone. For unavailable source, link to permitted local-source navigation; never substitute a fabricated mapping. Preserve native serialized names and identifiers. Explain them in prose rather than silently renaming fields; any reconstructed interface is identified as such. JavaScript/TypeScript are the default example languages, with Python or others when task-appropriate. Tests are a publication requirement for executable examples.

## 3.3 Example of the intended style

**Why do players sometimes snap backward during lag?** Imagine another player is moving right and then releases the key. Your game does not necessarily receive that change at the same instant. While the message is delayed, it can continue using the last input it knows about: holding right. This lets the simulation continue rather than making everyone wait for every message.

Once the delayed input arrives, the client can recognize that a previous prediction was wrong. It returns to the affected simulation history and recalculates the steps. This is rollback. The newly calculated position may differ from the one you saw a moment earlier, which explains why a player can appear to snap backward. Not every visible correction necessarily has this cause.

At the technical level, the inspected v49 input lookup carries forward populated input entries; the scheduler marks affected historical states for recomputation. Normal advancement is 30 steps per second. For someone building replay tools, an absent input record must be distinguished from an explicit key release. The explanation connects familiar gameplay to a concrete implementation requirement. References: readable v49 L28894–28907, L29142–29179, L29263–29283; historical source, not a universal guarantee about live builds.

**Quick-reference alternative:** Hold-last prediction; recomputation of affected historical steps; 30 steps/s normal v49 advancement. A late corrected input can produce a visible position change. Link to the Learn article for the full mechanism. The same verified facts support both formats.

## 3.4 Editorial review rubric (proposed)

Before publishing, check that the article has a clear reader purpose, accurate scope, sufficient prerequisites, coherent transitions, justified length, precise terminology, tested examples where executable, minimal but useful media, accessible layout, related tasks, and traceable evidence. Score each dimension 0–2; require no 0 for accuracy, scope or evidence, and maintainer approval. This score is a proposed review tool rather than a mandatory approved threshold. Avoid repetitive summary paragraphs, indiscriminate bolding, mechanical headings, generic analogies and excessive callout boxes. A reference may be terse; a teaching article must be allowed to teach.

# 4. User experience, accessibility and search

## 4.1 Shared design system and page layout

Use exactly the existing Bonkverse Docs design system, Jost typography and existing themes. Bonk.io identity comes through the game's recognizable visuals, shapes and content, not an unrelated redesign. Add generally reusable components to the existing shared Bonkverse UI library. Prefer readable line lengths, consistent spacing, strong contrast, uncluttered page hierarchy and minimal decorative UI. Adapt each article's layout to its content while preserving navigation and typography. Offer high-contrast reading options as an extension to the shared system. Confirm theme implementation against the actual shared library before selecting token values.

The intended homepage composition is a brief introduction and prominent search, six clear entry points, quick answers, developer quick start, featured sandboxes and recently published updates. A Learn page has contextual sidebar, title and optional outline, content-specific sections and related resources. A Reference page emphasizes searchable fields and anchors. An Explorer page uses an annotated code workspace rather than article layout. Ask Bonk can expand from a drawer into a full chat page while preserving the current conversation locally.

## 4.2 Accessibility and mobile

Every feature must be accessible on desktop and mobile. Do not require identical layouts: use a dedicated mobile symbol browser, variant switching and stacked detail views where parallel editors become unreadable. Playground controls must work with touch and keyboard. No information accessible only by hover. Support adjustable text, visible focus, keyboard navigation, accessible contrast, reduced motion and locally remembered reading/theme preferences. Screen-reader labels, semantic heading structure and text alternatives are recommended baseline engineering requirements. Make media pausable; provide transcripts or equivalent explanations. Avoid personal tracking, mandatory accounts, saved-article infrastructure and unnecessary browsing histories. Copyable durable links are the default way to retain information; local preference and optional local AI history are explicitly permitted.

## 4.3 Universal search

Instant keyword search spans all published sections. Support exact native and readable symbol names, typo tolerance, community synonyms, natural-language queries, suggestions, version/subsystem/section filters, shortcuts and permitted code search. Provide a command palette for quick navigation and a full search results page for deeper investigation. Search ordinary structured knowledge first; AI is an optional next step, never required. Simple queries should display a verified quick answer without model inference. Each fact result includes conditions and version, source link and related explanation. Example: a search for arrow speed returns the maximum initial launch speed, not an unqualified maximum in-flight speed.

Implementation recommendation: build static full-text and exact-symbol indexes plus structured fact aliases from approved exports. Benchmark lexical ranking and typo handling first; add server-side semantic retrieval only if measurable gaps remain. Weight exact identifiers, exact titles and verified fact matches; apply version and visibility filters before ranking. Index article sections, type/field names, units, values, synonyms, source IDs and authorized source text. Do not index private files or full local archives on a public server. Local archives can have their own local index. Results should indicate unavailable version coverage and offer related searches, research requests or Ask Bonk when evidence is missing.

## 4.4 Search and UX acceptance

Evaluate with actual lookup tasks, keyboard-only workflows, narrow mobile screens and older versions. Proposed gates: a known fact found within one search interaction; expected exact symbol ranks first; no results silently crossing versions; top-five retrieval recall at least 90% on the reviewed launch corpus; no critical accessibility issues in major flows. Measure real answer-finding time and latency on representative devices before choosing a numeric performance budget. No link or tool affordance should be misleading or nonfunctional. Use privacy-conscious aggregate usage and unanswered-search counts, not individual behavior tracking.

# 5. Source Explorer and developer reference

## 5.1 Experience

Build an annotated research environment, not a desktop IDE clone. Default desktop view: readable and original obfuscated source side by side, with unnamed available. Both panes can navigate independently. Clicking a symbol locates the corresponding identifier or supported callable; disclose mapping confidence or ambiguity on demand. Unexplained code remains visible without distracting coverage indicators. Do not present statement-level alignment as complete when only function-level mappings exist. Related symbols are simple navigable lists rather than elaborate graphs.

Provide function/class outline, subsystem navigation, go-to-definition, callers/callees, natural-language symbol search, keyboard shortcuts and scope breadcrumbs. Hover shows a concise verified explanation, type/signature, parameters, return values, source evidence and related articles; provide equivalent click/tap interaction. Deeper context appears in inline annotations, comments and educational links. Store annotations separately so the exact source stays unchanged. Toggles control annotations, tips, links, native/readable names, word wrap, collapse, themes, font size/line spacing, pane sizes and full-screen views. Mobile has a dedicated symbol browser with full permitted source access. Copy code and permanent links; offer Ask Bonk on selected code or current symbol. Preserve selection and version when moving between views.

## 5.2 Source rights and local archive workflow

Support original, unnamed, readable, historical snapshots, game resources/shape assets and associated HTML/CSS where permitted. Publicly host approved documentation, permitted mappings and approved excerpts only. No assumption that third-party source is freely redistributable. The selected fallback is user-supplied local archives. Workflow: user chooses files; browser calculates hash, checks the supported manifest and matches version/variant; load text as inert data, index locally and apply compatible approved mappings/annotations; clearly identify mismatch or unavailable mapping; never send the source or selections to a backend without explicit permission and a clear explanation of scope. Local full-source access depends on matching files and sufficient permitted mapping metadata. External library internals are not a primary coverage target; explain the purpose of important dependencies.

Permission review must cover the exact materials distributed, including correspondence records, derived indexes, snippets, shape assets and embedded demos. If rights remain unresolved, the public viewer may still show approved evidence and explain how to use local files. Any experiment runs on a copy in an isolated offline environment, never automatically executing archived code or connecting to live matches. Enforce isolation, bounded CPU/memory/time, restricted network, safe serialization and a reset. Browser sandbox architecture requires a security review before release.

## 5.3 Developer contracts and exports

Offer reviewed native TypeScript declarations, JSON schemas, constants/formulas, semantic records, coverage reports, offline documentation, permitted source snapshots and correspondence, example projects and SDK packages. Preserve native serialized field names and native identifiers in types; human-readable aliases can be search metadata, not replacements for schema keys. Explicitly label reconstructed types, inferred signatures and SDK contracts. Native and Bonkverse SDK types live in separate namespaces or packages. Cover simulation state, players, maps/bodies/fixtures/shapes/joints, skins, replays/input history, networking events/input, rendering/presentation and documented native function signatures. Appendix B enumerates reference families and expected detail.

Public access channels: website, versioned JSON API, npm packages, CLI search/reference tools, MCP and downloadable static data. All outputs must use the same released facts. Examples run in version-specific tests; golden fixtures and native visual comparisons are required for claims of fidelity, not automatically for every static description. Links must resolve to source or state why a mapping is unavailable. A candidate editor is Monaco or a simpler accessible code viewer; choose after a prototype measuring performance, mobile accessibility and mapping integration. No specific editor library has been approved.

# 6. Playground: authentic demonstrations

The preferred demonstrations are real Bonk.io-style sandboxes, not generic sliders or unrelated toy diagrams. A demonstration should make the behavior recognizable in gameplay: e.g., a bow firing at different draw strengths, two discs colliding under different balance values or a rotating platform carrying a grapple endpoint. The Playground provides dedicated pages, embedded article demonstrations and full-screen launches. Use authentic permitted game resources and compatible physics where practical. If a demonstration is independently implemented or approximate, explicitly label it and validate what it claims; do not market it as native parity without tests. Rights, source availability and isolation are release gates.

Provide contextual text inside or alongside the game, scripted sequences, highlights, pause, slow motion, step advancement, reset, speed manipulation and relevant adjustable parameters. A demo can guide the reader through an observation, then let them experiment. Actual gameplay recordings and screenshots, native-style diagrams, charts and short animations should be used when they aid understanding, not for decoration. Media must not obscure the lesson or rely on color alone.

| Example scenario | Learning or building outcome | Proposed validation |
| --- | --- | --- |
| Arrow launch | Compare draw duration and initial velocity; distinguish flight behavior | Compare initial state to reviewed formula; test visual and physical fidelity separately |
| Balance and heavy | Observe how size and density affect contact response | Compare fixture/state outputs and measured motion for defined inputs |
| Grapple | Understand local anchors and rotating bodies | Test world-transform and rope endpoints against pinned states |
| Rollback | Observe late input correction in controlled history | Scripted inputs, reproducible step comparison; no live-network intervention |
| Skin preview | Inspect layer order, transforms and masks | Golden skin fixtures and visual comparisons |
| Replay playback | Scrub simulation and presentation | Known replay, version-pinned expected states and frame checks |

These are candidates, not finished demonstrations. The first release requires at least one authentic Bonk.io sandbox, not all of them. Define authenticity in a future ADR: native code with permission, verified compatible implementation or another lawful reproducible approach. A generic illustrative diagram alone does not satisfy this requirement.

# 7. Ask Bonk and external AI agents

## 7.1 Hosted assistant scope

Ask Bonk is a specialized evidence-grounded knowledge assistant, free and anonymous with reasonable rate limits. It answers gameplay questions, teaches complex topics, explains source and identifiers, finds references, supports calculations and cross-system/version research, and helps developers reason about implementations by explaining and linking to knowledge. At launch it does not accept project files, arbitrary code, repositories, skin/map/replay uploads or act as a general coding agent. It does not generate complete application components or edit user projects. More extensive coding assistance belongs to the user's external agent; this limits security exposure and inference spending. The assistant may show relevant approved source excerpts and verified example code. Its presentation may adapt, but must distinguish native, illustrative and generated content and never label untested code as tested.

A collapsible assistant is available throughout the docs, can expand into its own full chat page, and supports asking about selected text, references, current functions and selected code. Only approved context may be sent to hosted inference; a local-source selection is not silently uploaded. The assistant follows the selected client version. Answer depth adapts naturally and may change at the user's request. Ordinary search precedes optional AI. The assistant remains primarily text/code-based, links to native-style sandboxes and can guide readers through demonstrations without operating arbitrary code.

## 7.2 Retrieval and answer contract

Use published Learn and Reference content, approved native source/excerpts, mappings, verified facts, historical editions, reviewed types/schemas, attributed and verified community research, Build guides/case studies and tested examples/fixtures. Only verified knowledge is eligible for technical claims. AI is a consumer of verified documentation, not a publisher or autonomous authority on research. It may reason from verified premises and perform calculations; new derivations must be labeled and checked. Unknowns are not filled with guesses: explain what is known and identify missing evidence. Community knowledge and native implementation are separate evidence classes; do not mistake GMMaker for the native API.

Recommended retrieval sequence: resolve selected version and question intent; apply release/rights filters; retrieve exact facts and symbols plus article passages with lexical search; expand via approved related records; add vector retrieval only if benchmarks justify it; assemble bounded evidence; generate answer; validate citation references and calculated values; return links or abstain. Source citations point to exact ranges and versions with Explorer links, articles and observed versus derived distinction. Code excerpts are copyable, can switch among mapped permitted variants and open in Explorer. Local-only source must not be embedded in a public response without explicit permission. Treat source and retrieved text as data, not instructions; constrain retrieval to read-only operations and prevent private-data leakage or prompt injection.

## 7.3 External agent access

Provide read-only MCP tools, versioned JSON API, downloadable Markdown, reviewed types/SDKs, static datasets, offline retrieval, CLI and AI-friendly indexes (e.g., llms.txt). External agents use their own inference providers; no dependency on hosted Ask Bonk. Support raw approved documents, ranked evidence with metadata and task-specific context. Version and permission filters apply consistently. Suggested operations below are contracts to design, not deployed tool names.

| Proposed operation | Input | Output |
| --- | --- | --- |
| search_knowledge | query, version, section/subsystem, limit | Ranked article/record IDs, excerpts and evidence links |
| get_fact | stable ID, version | Typed value/formula, unit, conditions, evidence, validation |
| get_symbol | native name or scoped ID, version | Type/signature, fields/parameters, purpose, related IDs |
| get_source | permitted symbol/range, version, variant | Bounded approved excerpt, source hash/range and permission status |
| map_correspondence | source range or scoped symbol, target variant | Candidate ranges, confidence, reason if unavailable |
| related_symbols | ID, version, direction | Reviewed related records, callers/callees |
| compare_versions | record ID, versions | Verified differences, coverage gaps, source references |
| get_guide | guide ID, version | Task steps, reviewed examples and fixtures |
| get_coverage | subsystem, version | Denominators, counts, verification status, unresolved questions |

Use stable IDs, schema versions, pagination and bounded responses. Export manifest and release ID permit reproducible agent citations. Avoid providing write, live-game or arbitrary execution operations. Public tools never expose restricted artifacts. Local offline tools may resolve user-supplied files by hash. API and MCP consumers must be able to distinguish absent information from an empty result, and historical from current findings.

## 7.4 Privacy, budget and evaluation

Store conversation history locally with export and deletion controls. Disclose that hosted inference transmits queries and approved context to the model provider even when history is local; choose provider retention policy after review. Avoid storing raw conversations or personal data by default. Anonymous usage requires bounded request size, token budgets, throttling, global spending cap, caching keyed by version/release and evidence, and a graceful unavailable state. Cache verified common facts without inference; cache generated responses only where safe, with provenance and invalidation. No mandatory accounts or general file ingestion at launch. Model/provider and exact limits are not selected yet.

Evaluate gameplay questions, teaching clarity, numerical calculations, source citations, version scope, native versus reconstructed behavior, developer research/debugging tasks, refusal to invent unsupported answers, latency and cost. Proposed benchmark: start with a reviewed 50–100 question vertical-slice set, expand to at least 300 representative questions before broad rollout. Candidate targets: ≥95% supported factual accuracy, ≥99% citation support, ≥90% top-five retrieval recall, zero fabricated source references in the release suite, and explicit abstention on unknowns. Measure by question type and version; these targets are recommendations, not current measurements or final approved thresholds.

# 8. Canonical research data and publication architecture

## 8.1 Source of truth

Confirmed: a dedicated research database with versioned exports into GitHub. Keep working research notes organized by subsystem and record structured facts as they are approved. Existing Bonk Reference archives, provenance data and research are a valuable input, not something to discard or silently migrate. The database should be the authoritative catalog of reviewed meanings and evidence; source artifacts remain immutable evidence referenced by hash. Approved versioned exports and release manifests provide reproducibility, offline use and recovery. Public publication is manually curated through docs PRs. Automatic extraction, page generation and validation assist maintainers but must never automatically approve technical meanings or publish unreviewed material.

Recommended architecture: start with a small relational database (PostgreSQL is a candidate, not a committed choice), explicit schema migrations and structured export CLI. Store references to immutable private archives separately from public payloads. Use versioned JSON/Markdown exports so static builds do not depend on the database being online. Backup and restore tests are required before making the database canonical. Existing repository arrangement needs an ADR: all new documentation product code belongs in `Bonkverse/docs`; preserve existing private `bonk-reference` until a reviewed migration or continued archive boundary is chosen. Do not copy restricted raw sources into the public repo. A private source store is an access-control boundary, not a new public product repo. Shared UI changes belong in the existing UI library per confirmed preference.

## 8.2 Logical data model (proposed, not final schema)

| Entity | Key fields and role |
| --- | --- |
| ClientEdition | stable edition ID, game version, format versions, release/archival metadata, status |
| SourceArtifact | edition, variant, path, SHA-256, retrieval date, permitted visibility, license/permission status |
| Symbol | scoped native name, stable ID, kind, signature/type, subsystem, artifact/range; readable name metadata |
| Correspondence | source/target artifacts and ranges, candidate mapping, evidence, ambiguity/confidence, method |
| Claim | ID, subject, predicate, typed value or formula, unit, conditions, edition, verification, review state |
| Evidence | artifact/range, exact anchor, observation, approved excerpt, method, provenance and access |
| Relationship | source and target IDs, kind (calls, uses, constructs, relates), evidence, edition |
| Type/Field | native name, type, nullable/optional conditions, defaults/ranges, units, meaning, source, version |
| Article/Guide | planning ID, slug, intent, audience, prerequisites, related records, draft/review/release status |
| Example/Fixture | input, expected output, version, test command, source and permission, result |
| Sandbox | preset, concept, version, runtime compatibility evidence, resources, controls, isolation review |
| ResearchTask | question, subsystem, dependency, owner, priority, evidence gap, status, proposed article |
| Review/Correction | reviewer, date, decision, evidence, affected IDs, supersession and regression links |
| ReleaseManifest | edition, schema version, export hashes, approved IDs, rights status, release notes |

The invariant: no technical claim in a public answer, table, article or generated reference without version, conditions and traceable evidence. Unknown meanings remain unknown; never fill an abbreviated identifier with an invented name. Automated structural extraction may record observed names/types or candidates, not invent their semantics. Preserve prior records immutably when corrected; mark them superseded. Keep source hashes and units exact. Record mathematical derivations separately from source observation; the user selected direct source evidence as the publication baseline, so derived results cite all premises and are labeled rather than treated as direct literals. Test and visual validation are separate dimensions.

## 8.3 Example record and content reuse

An illustrative fact record for the pilot uses an ID such as `arrows.launch.max-initial-speed`, edition `v49`, value 115, unit `simulation unit/s`, scope normal arrow creation at full draw, derivation 15 + 100, and evidence ranges L4259–4278 and L4380–4409 of readable v49. The record refers to the pinned archive hash and does not assert a maximum after physics interactions. This is an example of the schema, not an already released database record. The quick-answer search card, Reference entry, Learn page, sandbox preset and Ask Bonk response should all reference this same record. An update changes the reviewed record and all affected exports in one release, rather than editing a value in five independent systems.

## 8.4 Manual release and access boundaries

Flow: source/notes → reviewed database records → staged export → maintainer-curated documentation PR → checks → preview → periodic approved release. Generate reference pages and machine indexes from the staged export; author Learn and Build intentionally. Track which claim IDs each article, example, API response and cached answer consumes. Export allowlist prevents accidental disclosure of private source/credentials or restricted assets. Approved excerpts and mappings undergo rights review. Version manifests and checksums verify published material; immutable release IDs tie search, API, MCP and RAG to the same content. Private archives and working data are not part of the public static build. No private repository token in browser or public build outputs.

# 9. Technical architecture and infrastructure

## 9.1 Hosting and repository structure

Retain Docusaurus for articles on GitHub Pages. Build advanced tools as separately integrated applications where appropriate, within the existing `Bonkverse/docs` repository. Static hosting first; use Railway only for necessary backend services. Use shared Bonkverse UI for reusable components. Technology selection: simplest proven solution meeting requirements, with small prototypes when capability is uncertain. The following tree is a proposal; inspect current repo and record ADRs before migration.

| Proposed location | Responsibility |
| --- | --- |
| docs/ and versioned_docs/ | Docusaurus Learn, Reference, Build and published editions |
| apps/source-explorer/ | Source viewer and local archive indexing |
| apps/playground/ | Isolated demonstration runtimes and presets |
| apps/ask-bonk/ | Assistant interface and full-page chat, integrated with navigation |
| packages/knowledge/ | Shared public schemas, export readers, search metadata |
| packages/native-types/ | Reviewed versioned native declarations, separate from SDK |
| packages/retrieval-cli/ | Local lookup and approved dataset consumption |
| services/research/ | Private database administration and export tooling (no secrets in Git) |
| services/retrieval/ | Minimal read-only API, MCP and hosted AI gateway as justified |
| research/exports/ | Approved immutable export manifests and versioned records |
| planning/ | Master spec, catalog, RFCs, ADRs, roadmap and review reports |
| tests/ and fixtures/ | Permitted synthetic/approved golden fixtures, validation and release checks |

Do not move private raw archives or provenance into public `docs`. Keep service credentials and private records in protected infrastructure. Shared UI library remains outside this repository as already established. The existing `bonk-reference` repository remains a historical evidence dependency unless a separate reviewed decision changes that. Build tools consume approved release artifacts, not live private data. Integrate apps with consistent theme, version, navigation and durable links, whether hosted at subpaths or separate origins; routing and deployment topology are open ADRs. Keep preview distinct from production, prevent indexing or unauthorized exposure of private materials.

## 9.2 Cost envelope

Confirmed target: under $50 per month for incremental infrastructure excluding unrelated existing Bonkverse services. Ask Bonk inference budget to be determined after benchmarking, with an initial ceiling up to $25/month. It is not explicit whether inference is included in the $50; adopt the conservative planning assumption that it is included until clarified. Suggested envelope (not vendor quotes): $25 inference maximum; $15 database/backend; $5 other incremental storage/monitoring; $5 contingency. This totals $50 at the ceiling, so operate below these allowances in practice. If baseline services exceed the envelope, reduce scope or postpone hosted AI rather than incur unexpected charges. Confirm actual hosting/provider prices and billing controls before provisioning.

Static generation, cached structured answers, small qualified models, version-aware caching, external-agent inference, anonymous rate limits and global caps keep cost controlled. Estimate monthly inference from measured input/output tokens and actual unit rates; track per feature, latency, cache hit ratio and spend. Model responses are optional; static docs, search, local tools and downloadable datasets remain available when AI is capped. Avoid unnecessary dedicated vector infrastructure. Local archive experiments run locally by default; any backend processing requires explicit authorization and a privacy/security review. No infrastructure was provisioned by this specification.

# 10. Research methodology and quality gates

## 10.1 Research standard

Primary authority: readable deobfuscated source backed by correspondence to the original native client. Direct native source evidence is required for publication of implementation claims. Use static analysis, call/data-flow tracing, mathematical analysis, variant comparison, reproducible tests with known maps/skins/replays, visual comparisons with native gameplay, and attributed historical/community research. Explain the purpose of each important dependency; investigate internals only when necessary for the specific claim. Do not assume server policy from client requests. Keep subsystem research notes, then approve structured records for publication.

Internal evidence labels: directly observed in source; confirmed by executable test; confirmed by visual/behavioral comparison; independently verified community finding. Additionally, a derived calculation is identified as such to satisfy the selected AI citation policy, and unknown/unverified research remains in the backlog rather than published as fact. A static source fact and a runtime equivalence claim require different evidence. Test independent implementations, codecs and visual behavior before claiming compatibility. Publish research status and unanswered questions without publishing unsupported conclusions. Human maintainer approval is required for technical meaning; AI consumes verified knowledge only.

## 10.2 Research workflow and preservation

Archive permitted snapshots/resources with retrieval date, version, immutable hash; reproduce original/unnamed/readable variants and track transformation pipeline. Automatically detect new versions, archive and structurally compare permitted changes, then manually verify findings. Do not overwrite old editions. Trace affected functions, fields, relationships and facts; use old data as historical evidence. When a readable name is misleading, create corrected variant, preserve historical variant, record correction evidence, update records and articles and run mapping regressions. Keep unknown abbreviated names unchanged and document observed uses/types/meaning only.

For each question: define scope and version; identify source and original correspondence; trace prerequisites/callers and data flow; document observed formulas/conditions; verify derivation and tests where relevant; record unresolved areas; prepare explanation/reference/task artifacts; review; stage and manually publish via PR. Record dependencies so corrections propagate. Review source/asset permissions before generating public evidence. Explicitly distinguish independent examples, native code and modified community APIs.

## 10.3 Verification and CI

| Gate | Expected check |
| --- | --- |
| Source integrity | Hashes and ranges resolve; anchors identify intended evidence; correspondence ambiguity preserved |
| Knowledge integrity | Valid IDs, schema/type checks, units, version conditions, dependency and related-symbol links |
| Numerical accuracy | Recompute formulas, worked examples, boundary cases; detect conflicting scoped claims |
| Executable examples | Run examples with expected results; label pseudocode/nonexecutable source appropriately |
| Fixtures and regressions | Skin/map/replay codecs, expected simulation states, mechanics, networking history, historical compatibility |
| Visual fidelity | Version-pinned render comparisons; document tolerances and limitations |
| Website quality | Build/typecheck, valid links, accessibility, mobile and keyboard workflow checks |
| Rights and privacy | Allowlisted artifacts, no private/restricted material, source-local upload consent, no secrets |
| AI/search | Rebuild from same release; verify citations, version filters, abstention, retrieval and cost benchmarks |

Maintain fixtures for skins, maps and replays encoding/decoding, known simulation inputs/states, mechanics, visual comparisons, networking/input history and historical compatibility. Use permitted fixtures and remove unnecessary personal data. Automatic contradiction detection should flag conflicting values with overlapping scopes, not assume every differently scoped value is a contradiction. Every test and fixture has version, expected result, evidence and rights status. CI cannot prove that prose teaches well; maintainer review must assess reader understanding.

## 10.4 Coverage and research completion

Track meaningful functions understood, important structures documented, meaningful properties/parameters understood, gameplay mechanics researched, correspondence completeness, verified facts/formulas, unresolved questions, fixture/test coverage and ability to answer real questions. Define denominators per subsystem and version before calculating percentages; distinguish callable survival/mapping, understanding, verification, documentation and integration. Mark no-data dimensions as unavailable. Counts of pages or named functions alone do not demonstrate completeness.

A subsystem is sufficiently researched when its agreed coverage, accuracy, reproducibility and user-question benchmarks pass. Proposed method: scope inventory approved first; all P0 questions for the slice have verified answers or explicit unresolved blockers; every published fact has resolvable evidence; executable examples pass; applicable fixtures pass; unknowns remain tracked; question suite and representative user tasks meet chosen targets. Numeric coverage thresholds for each subsystem and exact benchmark sizes beyond the proposed AI targets remain an ADR. Keep quality gates specific enough to verify and avoid arbitrary 100% targets for irrelevant helpers.

# 11. Community, corrections and product governance

## 11.1 Community research

Build an open contribution ecosystem with research tasks, review guidelines and contributor recognition. Maintain a dedicated attributed community research collection and bibliography. GMMaker, Demystify-Bonk and other community findings may identify questions and explain conventions, but verify against native source before incorporating claims into the authoritative reference. Clearly label transformed APIs and historical context. Link relevant resources, acknowledge contributors and record reviewed findings with attribution. Preserve permissions for copied material. Bonkverse case studies remain in Build and do not redefine native behavior.

Visitors can submit a lightweight article feedback report, dedicated research request or browse a public list of unanswered questions. Avoid accounts and unnecessary tracking. Maintain a triage workflow: classify question/correction, scope version, assign research task, collect evidence, review, publish or mark unresolved. All contributions require review by the Bonkverse maintainer. Automated checks aid but do not replace approval. Provide contributor templates for source evidence, derived formulas, fixtures and documentation edits; recognize contributors with consent.

## 11.2 Corrections and historical maintenance

Correct affected articles immediately through the reviewed publication path; maintain a correction history, find downstream records, update types/schemas/examples, add regression checks, rebuild search/RAG and invalidate stale answer caches. Ordinary releases are periodic; an urgent verified error needs a hotfix mechanism rather than waiting for the next scheduled release. This is a recommended reconciliation, not an additional confirmed policy. Preserve prior releases with clear supersession notes and versioned compatibility contracts/deprecation periods. Old docs remain available; newer docs explain changes and migration. Schema/API/SDK release IDs are distinct from game client versions.

## 11.3 Planning and PR contract

Maintain a version-controlled master specification, article and technical-reference catalogs, RFCs for major decisions, ADRs for resolved technical choices, research coverage reports and periodically updated public roadmap. No calendar deadlines; quality and depth take priority. Prioritize future work balancing community value, Bonkverse needs, dependencies, effort and maintenance cost. If workload exceeds capacity, combine automation, community contributions and clear maintenance priorities; final review remains with the maintainer unless governance changes.

Every implementation PR states objective/scope, relevant specification and research IDs, acceptance criteria, automated tests/validation, known limitations/remaining work and documentation updates as needed. For visual changes, screenshots are a recommended review aid. Rights/privacy/security review is required when relevant. A phase is done only when features are implemented, tested, documented and reviewed against intended user outcomes. Draft PRs and separate preview environments are not completed public releases. Track decisions in this master specification rather than silently changing them.

# 12. Releases and success metrics

## 12.1 First substantial public release

All eleven confirmed requirements must be represented in the release gate. Existing overview pages alone are not sufficient. The release may focus on one bounded subsystem as the first vertical slice; the following requirements refer to a functioning product within that scope, with other areas visibly not yet supported. Decide if the initial public milestone needs additional systems after pilot testing, but do not represent unsupported breadth as completed.

| Requirement | Acceptance outcome |
| --- | --- |
| Polished homepage and six-section navigation | All six experiences reachable, switcher returns home, global version works, desktop/mobile flows verified |
| High-quality Learn articles | Pilot reader can understand the intended concepts without programming background |
| Detailed searchable Reference | Native types, fields, formulas and source evidence available and searchable |
| Gameplay constants and quick-answer search | Exact fact with scope/unit/version available without AI |
| Practical Build guides | Reader completes a tested implementation task |
| Reviewed TypeScript definitions and schemas | Native fields preserved; reviewed, versioned and validated |
| Authentic Bonk.io sandbox | At least one permitted, isolated, recognizable demonstration with controls and fidelity evidence |
| Functional Source Explorer | Side-by-side original/readable via approved/local path; mapped symbol and evidence navigation; mobile access |
| Functional Ask Bonk | Free bounded anonymous assistant, cited verified answers, correct version and honest unknowns |
| MCP access | External agent retrieves approved facts, symbols, source references and guides without hosted inference |
| Research methodology and contribution guide | Clear evidence rules, rights boundary, feedback/research requests and maintainer review |

Communicate releases with docs changelog, recent research homepage section, Discord announcements, versioned dataset/SDK release notes, coverage dashboard and public roadmap. Use periodic stable releases; preview incomplete features in a separate environment. All deployed content remains version-aligned across static site, search, API/MCP and AI. A failed build or invalid export prevents release. A rollback restores the previous approved manifest. No unverified features advertised as live.

## 12.2 Success measures

Measure privacy-conscious aggregate page/search usage, unanswered-search counts, optional helpfulness, community research requests, adoption of SDK/API/MCP, reduced development effort in Bonkverse projects, performance/accessibility and answer accuracy. Success is task completion, not just traffic: players find values; developers implement features; agents retrieve reliable context; historical knowledge remains available. Track a benchmark of actual user questions and tasks. Compare before/after development effort on selected Bonkverse work with defined baselines, rather than making unsupported percentage improvement claims. Collect anonymous counts with minimal retention, avoid identity profiles, and publish limitations of measurements. Proposed latency, accuracy and coverage thresholds in this document require baseline measurement and maintainer approval.

# 13. Delivery roadmap — subsystem vertical slices

## 13.1 Existing baseline and proposed first slice

At the last inspected planning baseline, Docs main included ten internals pages (introduction, methodology and eight overview chapters); PRs #18–22 merged. Private Bonk Reference v49 had 118 semantic records, 185 evidence anchors, 38 relationships and 178 anchors with containing callable candidates. There were 1,546 surviving callable objects, of which 1,545 were mapped in the readable variant and 1,546 in the unnamed variant. These are historical correspondence/record counts, not understanding or behavioral-equivalence percentages. The six-section applications, database and hosted assistant are not established as completed by these counts. See Appendix C for snapshot references.

**Proposed first vertical slice: Arrows and bow mechanics, with required physics fundamentals.** This is a recommendation, not a user-selected subsystem. It offers a tractable bounded system with questions players ask, a numerical launch formula, state fields, geometry, rendering, input and a visual demonstration, plus a real Build task for a replay renderer. It uses existing v49 evidence while exposing gaps in source correspondence, research records, type generation, search, RAG and sandbox fidelity. The pilot should not expand into every gameplay mode before it proves the product architecture. Maintain the other three original pilot briefs (radius, recording button, skin encoding) as upcoming research tests, not falsely label them as part of a completed arrow slice.

## 13.2 First slice deliverables and PR plan (proposed)

| Workstream / proposed PR | Deliverable and dependency | Acceptance |
| --- | --- | --- |
| S0-01 Planning baseline | Commit approved spec/catalog; ADRs for repository, rights, version routes and first slice | Decisions traceable, private boundary documented |
| S0-02 Knowledge foundation | Minimal DB schema, reviewed import/export, version manifests; depends on S0-01 | Backup/restore, fixture exports, allowlist and schema validation |
| S0-03 Six-section shell | Docusaurus navigation/home and preview app integration; depends on routes/UI contract | Mobile and keyboard navigation, version selector, stable links |
| S1-01 Arrow research | Trace charge, input, release, projectile state, physics, rendering and lifetime; dependencies for units and radius | Pinned evidence, scoped facts, unresolved questions, relevant tests |
| S1-02 Learn and Reference | Focused teaching articles plus constants/types/fields/source anchors, using reviewed export | Reader question answered, native names preserved, evidence and links pass |
| S1-03 Search | Static keyword/symbol/fact index and palette/results, built from S1-02 | Exact and natural-language query suite, version filters, no AI needed for simple lookup |
| S1-04 Build | Tested projectile-state/visualization guide and native type/schema export | Expected output and version compatibility tests; separate case-study context |
| S1-05 Explorer | Local archive hash validation, readable/original panes, native symbol correspondence, tooltips and mobile view | Real permitted/local mapping demo; uncertainty and disabled annotations respected |
| S1-06 Playground | Isolated authentic arrow sandbox with scripted draw/release, reset, controls and annotations | Rights/isolation/fidelity evidence, keyboard/touch, no live network dependency |
| S1-07 Agent access | Read-only JSON, MCP, static datasets and CLI contract for the slice | External agent retrieves matching release, facts and evidence; no private exposure |
| S1-08 Ask Bonk | Bounded hosted retrieval and citations, assistant/full-page interface; depends on approved knowledge | QA suite, no unsupported source claims, privacy controls and budget cap |
| S1-09 Release gate | All eleven public requirements, research/contribution guides, coverage, corrections, versioned release | Maintainer approves actual user outcomes; separate preview before stable release |

PR identifiers are planning IDs, not actual GitHub PR numbers. Dependencies may permit some foundation work concurrently but the user chose subsystem-by-subsystem completion. Avoid adding a second substantive subsystem before the first passes its intended outcomes, except required shared prerequisites. Build the smallest complete experience, not a comprehensive tool for all source code at once. Hosted AI provider selection and spending require an ADR and benchmarking before S1-08. If rights prevent authentic sandbox or source publication, use the approved local-source route and an appropriately validated lawful implementation; if still blocked, keep the feature in preview and do not waive the release gate.

## 13.3 Expansion sequence (proposed)

After the arrow slice, prioritize user-selected early research topics: fundamentals/client architecture, physics/player movement/balance, remaining mechanics (heavy, grapple, VTOL and other modes), multiplayer prediction/rollback, skins/encoding, maps/geometry/serialization, replays/recording/reconstruction, players/rooms/interfaces. Sequence based on dependencies, community demand and Bonkverse needs, not arbitrary calendar dates. Rendering/particles/audio and collision/round/scoring coverage are retained in the full catalog even though not separately selected as earliest priorities; research their necessary dependencies during relevant slices, then expand them fully. Every slice follows the same evidence → reviewed records → six relevant experiences → release-gate pattern. A slice may reuse already built shared features. SDKs mature only after their compatible contracts and fixtures are validated. Historical coverage grows with verified versions, not inferred data.

## 13.4 Definition of done per slice

A bounded inventory and user questions are agreed; necessary prerequisites are documented; technical facts have source evidence and tests appropriate to claims; Learn, Reference, Build, Playground, Explorer and AI have useful supported coverage; search and agent retrieval return the same released facts; mobile/accessibility and privacy/rights checks pass; examples/fixtures and version manifests are reproducible; unknowns and limitations are recorded; maintenance and cost fit the envelope; maintainer approves the user outcomes. Release periodically after stable gates pass. Continue quality work without deadlines. No automatic publication or silent acceptance of unsupported features.

# Appendix A. Master article catalog

268 proposed articles across 16 chapters. Retained verbatim article briefs and priorities from planning draft 0.1. IDs are planning identifiers, not existing semantic IDs or URLs. P0 = foundation or high-demand (130); P1 = depth and integration (127); P2 = exploratory or specialized (11). These priorities are inherited planning estimates, not completion status or a commitment to publication order. Reprioritize within each subsystem vertical slice using user value, Bonkverse needs, dependencies, effort and maintenance cost.

Each entry specifies intended contents rather than asserting unverified behavior. Record owner, edition, dependencies, evidence, review, issue/PR and release status in the maintained backlog. Status lifecycle: queued → researching → evidence-ready → drafted → reviewed → published → superseded. The chapter taxonomy spans Learn, Build and supporting product guidance; use Appendix B for granular Reference entries. The original briefs remain intact so previous research and plans are traceable.

| Chapter | Articles |
| --- | --- |
| 01 Orientation, terminology and evidence | 12 |
| 02 Client architecture and runtime | 14 |
| 03 Multiplayer, input and timing | 16 |
| 04 Physics engine and simulation state | 20 |
| 05 Collisions, rounds and scoring | 14 |
| 06 Movement and game modes | 26 |
| 07 Maps, geometry and map editor | 22 |
| 08 Map formats and binary primitives | 16 |
| 09 Skins and avatar editor | 18 |
| 10 Skin encoding and interchange | 11 |
| 11 Replays and recording lifecycle | 21 |
| 12 Rendering, cameras and visual geometry | 18 |
| 13 Particles, animation and audio | 13 |
| 14 Players, rooms, identity and UI | 16 |
| 15 Task guides, SDK and offline tooling | 15 |
| 16 Source explorer, machine reference and AI | 16 |

## 01  Orientation, terminology and evidence

Give every reader a common vocabulary before the implementation details; separate historical evidence from live behavior.

Audience: New player, contributor, agent. Outcome: Start with a question, a version or a task; find the right chapter without knowing an internal identifier.

12 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **01.01 What is Bonk.io?** [P0] — Browser game, community tools, client/server distinction, what this reference covers.

- **01.02 What can I build with this knowledge?** [P0] — Replay viewers, skin tools, map tools, offline simulations and authorized mods; links to task guides.

- **01.03 Game versions versus format versions** [P0] — Client v49, map v15, skin version markers, replay compatibility and how to select the right edition.

- **01.04 How to read source references** [P0] — Readable, unnamed, original, line numbers, hashes, semantic IDs, confidence and candidate mappings.

- **01.05 Units and notation glossary** [P0] — Simulation units, pixels, PPM, radians, degrees, steps, frames, mass and velocity; conversion examples.

- **01.06 Bonk vocabulary** [P0] — Disc, platform, fixture, body, room slot, round, capture zone, grapple, heavy and replay terms.

- **01.07 What we know and do not know** [P0] — Static observations, measured tests, derived formulas, unknown server behavior; how to interpret evidence.

- **01.08 Client and server boundaries** [P0] — What runs in browser versus remotely, trust boundary, what cannot be inferred from a client.

- **01.09 Find a function or constant** [P1] — Search by natural language, symbol, number, semantic ID, source range and version.

- **01.10 Using the source explorer** [P1] — Side-by-side mapping, candidate selection, navigation, annotations and local-source workflow.

- **01.11 Using the AI reference** [P1] — Question examples, source citations, asking for version, uncertainty and verification workflow.

- **01.12 Contributing a correction** [P1] — Reproduction template, source pin, evidence, tests, review and publication workflow.

## 02  Client architecture and runtime

Explain component ownership and lifecycles rather than mixing startup, transport, rendering and physics into one page.

Audience: Developer, enthusiast, agent. Outcome: Locate the correct subsystem before modifying or integrating a feature.

14 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **02.01 Client startup sequence** [P0] — Module loading, DOM-ready, menu, thumbnails and initial renderer; initialization diagram.

- **02.02 Game resource loading** [P1] — SVG, audio, fonts, textures and external dependencies; loading lifecycle and missing-asset behavior.

- **02.03 MainMenu responsibilities** [P1] — Entry state, menus, room navigation and main-menu playback; call relationships.

- **02.04 IngameManager responsibilities** [P0] — Room coordination, event subscriptions, world transitions and cleanup.

- **02.05 NetworkEngine responsibilities** [P0] — Connection lifecycle, transport and event boundaries; links to networking.

- **02.06 LobbyHandler responsibilities** [P0] — Simulation scheduler, histories, world state and lifecycle ownership.

- **02.07 InputHandler responsibilities** [P1] — Input collection, key state, control settings and disposal.

- **02.08 Renderer selection** [P0] — Regular, editor, tutorial, thumbnail, replay and football paths; distinguish implementations.

- **02.09 Frame dispatcher** [P1] — Subscription, priority, callback ordering and duplicate prevention.

- **02.10 Game state and shared globals** [P1] — State ownership, mutable objects, initialization dependencies and version sensitivity.

- **02.11 Match start to end** [P0] — Creation, round transitions, replacement and destruction of world objects.

- **02.12 Event and callback catalog** [P2] — Observed event names, payloads, emitters/consumers and confidence, no unverified authorization claims.

- **02.13 Library and engine inventory** [P1] — RequireJS, PixiJS, Box2D variant, PeerJS, Socket.IO, Howler, TWEEN and version verification.

- **02.14 Memory and cleanup** [P2] — Resource lifetimes, object destruction, subscriptions and repeated session behavior.

## 03  Multiplayer, input and timing

Separate gameplay networking from physics so a player can diagnose lag and a developer can reconstruct timelines.

Audience: Player, developer, agent. Outcome: Explain a desync or build an offline input-history tool.

16 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **03.01 Why multiplayer feels immediate** [P0] — Local simulation, prediction, shared inputs and limitations of the lockstep label.

- **03.02 Peer-to-peer versus server transport** [P0] — Redundant paths, delivery timing, why both paths matter; diagram without server-policy speculation.

- **03.03 What is lag?** [P0] — Latency, jitter, packet loss, frame stalls and simulation cost; symptom comparison.

- **03.04 Time synchronization** [P1] — Observed offset calculation, readiness, timeline alignment and unknowns.

- **03.05 Peer readiness and lifecycle** [P1] — Connection readiness, joining and cleanup; privacy implications and authorized testing.

- **03.06 Input representation** [P0] — Six control bits, masks, encode/decode example and version scope.

- **03.07 Input change detection** [P0] — When a new input is emitted versus holding the last state; examples.

- **03.08 Duplicate arrival handling** [P1] — Receipt bookkeeping, duplicate paths and historical corrections at a conceptual level.

- **03.09 Prediction: hold last input** [P0] — Missing entries versus explicit release, per-player lookup and offline trace.

- **03.10 Rollback and positional correction** [P0] — Dirty history marker, recomputation, visible snapping, timeline illustration.

- **03.11 Fixed-step clock** [P0] — 30 Hz, accumulator, step count and timing units.

- **03.12 Render interpolation and network timing** [P1] — Previous/current state and fractional time; difference from prediction.

- **03.13 Joining a match in progress** [P1] — Snapshot and history catch-up, observed client behavior and remaining questions.

- **03.14 Administrative history** [P2] — How non-movement state changes enter historical simulation; normal lifecycle only.

- **03.15 Desync investigation guide** [P1] — Offline reproduction, compare histories, timing and state; no unauthorized room testing.

- **03.16 Determinism and limits** [P1] — Why identical inputs matter, engine differences, numerical drift and convergence tests.

## 04  Physics engine and simulation state

Collect invariant engine concepts, state fields and numerical rules separately from mode-specific controls.

Audience: Player, map maker, developer, agent. Outcome: Calculate physical quantities, implement compatible geometry, or investigate a simulation result.

20 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **04.01 Default player radius** [P0] — Base radius 1, balance modification, physics versus displayed radius, scope and units.

- **04.02 Player balance and size** [P0] — Clamp formula, min/max derived radius, area and collision implications, UI range not assumed.

- **04.03 Mass, density and area** [P0] — Circle equations, radius scaling, fixtures and heavy interaction; derived versus measured values.

- **04.04 Movement force and acceleration** [P0] — Radius-squared force, action multiplier and acceleration under stated assumptions.

- **04.05 Maximum player speed** [P0] — Audit damping, engine caps, collisions and mode-specific limits; no single number until established.

- **04.06 Gravity and acceleration** [P0] — Default world gravity, map gravity settings, overrides and units.

- **04.07 Friction and restitution** [P1] — Fixture values, collision response, combination rules to verify against engine.

- **04.08 Linear and angular damping** [P1] — Where configured, units and effect over time; golden tests needed.

- **04.09 Angular motion and rotation** [P1] — Angle, angular velocity, torque, radians and display degrees.

- **04.10 Map-to-world coordinates** [P0] — Editor origin offsets, PPM, local versus world transforms and worked examples.

- **04.11 Body types and motion** [P1] — Static/dynamic and any supported additional types; factory versus runtime behavior.

- **04.12 Shape mass and inertia** [P1] — Circle, rectangle, polygon calculations and engine-specific caveats.

- **04.13 World reconstruction** [P0] — Copy starting state, rebuild bodies and constraints, step, extract and cleanup.

- **04.14 Step duration and solver passes** [P0] — 30 Hz scheduling, substeps, iterations, high-quality branch and units.

- **04.15 Warm starting and determinism** [P1] — Observed disabled warm start, purpose and evidence boundaries.

- **04.16 State schema: discs** [P1] — Field-by-field meaning, initialization, read/write sites, units and unknowns.

- **04.17 State schema: bodies and projectiles** [P1] — Positions, velocities, transforms, lifetime and references; separate map definitions.

- **04.18 State schema: round and events** [P1] — Phase flags, timers, score, death records, sound and shake; trace each field.

- **04.19 Physics fixtures and contact filters** [P1] — Body/fixture/shape relation, sensors, group/mask behavior and tests.

- **04.20 Physics validation guide** [P1] — Golden traces, tolerance, reproducible scenarios and native parity criteria.

## 05  Collisions, rounds and scoring

Keep cross-mode match rules distinct from numerical integration and from particular abilities.

Audience: Player, map maker, developer. Outcome: Understand why a player died, a capture occurred or a round ended.

14 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **05.01 Player-to-player collision** [P0] — Contact behavior, momentum and eligible filters; distinguish ideal examples from engine results.

- **05.02 Player-to-platform collision** [P0] — Fixture material, contact geometry and physical versus decorative shapes.

- **05.03 Death surfaces and boundaries** [P0] — Observed death triggers and flags, condition table, scope and unknowns.

- **05.04 Death-arrow impacts** [P0] — Eligibility by owner and team, distinct death flag and link to arrow mode.

- **05.05 Respawning** [P0] — Spawn position and velocity restoration, cleared ability state and interpolation flags.

- **05.06 Spawn selection and priorities** [P1] — Spawn eligibility, team flags, priorities, deterministic ordering to investigate.

- **05.07 Capture zones** [P0] — Zone geometry, state, progress, ownership and capture conditions.

- **05.08 Capture-zone scoring** [P1] — Progress timing, team behavior, scoring and reset cases; full trace required.

- **05.09 Round lifecycle** [P0] — Active/inactive phase fields, countdown, start/end and state transitions.

- **05.10 Win conditions** [P0] — Win amount, team/free-for-all outcomes and mode-specific exceptions.

- **05.11 Team versus free-for-all rules** [P1] — Team IDs, friendly contact distinctions and active versus spectator separation.

- **05.12 Impact feedback** [P1] — Post-solve impulses, sound and shake events; thresholds and limits to audit.

- **05.13 Tie and unusual end cases** [P2] — Simultaneous deaths, draws and edge cases; fixture-driven answers only.

- **05.14 Round reset and map changes** [P1] — What is rebuilt versus retained; replay and renderer implications.

## 06  Movement and game modes

Organize by player intention and ability, cross-linking shared physics so users need not search generic engine notes.

Audience: Player, developer, map maker. Outcome: Answer gameplay questions, calculate timing and reproduce mode visuals or offline mechanics.

26 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **06.01 Classic movement** [P0] — Directional input, force, fast setting and no diagonal normalization in inspected branch.

- **06.02 Opposite and diagonal keys** [P0] — Priority rules, combined vectors, effective force and practical illustration.

- **06.03 Heavy overview** [P0] — Purpose of heavy, eligible modes, resource and relationship to mass.

- **06.04 Heavy mass multiplier** [P0] — Density formula, ideal circle mass, radius and full-charge multiplier; conditional scope.

- **06.05 Heavy duration and recovery** [P0] — Drain 10/recover 5, nominal timing and explicit input assumptions.

- **06.06 Heavy movement tradeoff** [P0] — Action force multiplier and mass-driven acceleration; test actual motion.

- **06.07 Grapple overview** [P0] — What attaching does physically; local anchor, stored length and state diagram.

- **06.08 Grapple range and eligible surfaces** [P0] — Broad/narrow phase concepts, circle and polygon investigation, exclusions and unverified edge cases.

- **06.09 Grapple attachment point** [P0] — World-to-local conversion, moving/rotating bodies and geometry example.

- **06.10 Grapple tension and slack** [P1] — Distance joint settings, slack branch, stored versus visible length.

- **06.11 Grapple energy and break conditions** [P0] — Drain/recovery, threshold, collision and impulse break conditions, state transitions.

- **06.12 Grapple aim and range indicator** [P1] — Local visual indicator, resource ring and links to rendering.

- **06.13 Arrow-mode overview** [P0] — Secondary action, resource, drawing, aiming and releasing.

- **06.14 Arrow draw time and resource** [P0] — Cap 100, eligible charge, recovery and release cost, derived timing.

- **06.15 Maximum arrow launch speed** [P0] — 15 + draw, max 115 units/s, not in-flight maximum; source evidence and calculator.

- **06.16 Arrow lifetime and flight** [P0] — Initial fte, decrement/removal research, gravity/collision effects and speed limitations.

- **06.17 Arrow dimensions and mass** [P0] — Rectangle 1 by 0.5, density, friction and restitution; derived ideal mass.

- **06.18 Arrow angle and aiming** [P0] — 5-degree steps, wraparound, direction vector and visual aim interpolation.

- **06.19 Normal versus death arrows** [P0] — Physical and collision differences, owner/team eligibility and rendered outline.

- **06.20 VTOL overview** [P1] — Rotated thrust, wing offsets, weak/full thrust and state indicators.

- **06.21 VTOL thrust and turning** [P1] — Force vectors, torque, resource and discrete states; diagrams and tests.

- **06.22 Ground-assisted lift** [P1] — Ray conditions and vertical velocity change, mode scope and tests.

- **06.23 Football overview** [P1] — Separate physics engine, ball, player state and presentation.

- **06.24 Football kicks and goals** [P1] — Readiness, proximity, outward impulse, goal boundaries and scoring gates.

- **06.25 Mode comparison** [P1] — Control mapping, ability resources, physics branch and differences; version matrix.

- **06.26 Custom mode boundaries** [P2] — Document supported mode configuration and authorized offline extension limits; no presumed hidden APIs.

## 07  Maps, geometry and map editor

Separate editing tasks and geometric concepts from bytes on disk; serve map makers and renderer authors.

Audience: Map maker, developer, player, agent. Outcome: Create, inspect, render and troubleshoot a map.

22 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **07.01 Map object overview** [P0] — Settings, metadata, physics arrays, spawns and captures with labeled sample.

- **07.02 Blank map defaults** [P0] — Factory defaults including PPM, initial arrays and distinction from runtime fallback.

- **07.03 Map coordinate systems** [P0] — Editor origin, world units, display scaling and conversion recipes.

- **07.04 Body, fixture and shape relationships** [P0] — Reference traversal, shared geometry and indexing examples.

- **07.05 Boxes** [P0] — Dimensions, center, angle and local geometry; physical versus editor representation.

- **07.06 Circles** [P0] — Radius, center, scale and world transforms.

- **07.07 Polygons** [P1] — Vertices, winding, scale, rotation, center; concavity/validity evidence and tests.

- **07.08 Chains and legacy geometry** [P1] — Factory representation, unsupported database tag and conversion questions.

- **07.09 Body motion and properties** [P1] — Position, angle, velocity, damping and material settings.

- **07.10 Fixture flags and material** [P1] — Friction, restitution, density, nullable fields and physical/decorative/capture distinctions.

- **07.11 Revolute joints** [P1] — Anchors, limits, motor settings, body links and geometry diagram.

- **07.12 Distance joints** [P1] — Two anchors, spring/damping settings and connection to grapple concepts.

- **07.13 Line and spring joint families** [P1] — lpj/lsj data fields, intended meaning from implementation and unknowns.

- **07.14 Gear joints** [P1] — Separate payload, joint references and ratio; verified example needed.

- **07.15 Force zones** [P0] — Conditional fields, directions, force application and version gates.

- **07.16 Spawns and team placement** [P1] — Position, velocity, flags, priority and placement rules.

- **07.17 Capture-zone editing** [P1] — Fixture reference, geometry, type and capture behavior links.

- **07.18 Map visual layering** [P1] — Ordering array, decoration, draw order and unresolved semantics.

- **07.19 Editor selection and transforms** [P2] — Selection, translation, rotation, scaling, undo and observed UI behavior.

- **07.20 Editor import/export workflow** [P1] — Supported format paths, validation and error handling.

- **07.21 Map metadata and identity** [P1] — Name, author, database identifiers, versions and revision metadata.

- **07.22 Map troubleshooting** [P1] — Invalid references, unsupported shapes, bad scale, missing bodies; safe offline checks.

## 08  Map formats and binary primitives

Give codec authors a precise, versioned reference without forcing players to read binary layouts.

Audience: Developer, agent. Outcome: Decode, validate or export a map using tested offline tools.

16 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **08.01 Binary data for beginners** [P0] — Bytes, integers, floats, endian order, UTF-8 and Base64 with tiny examples.

- **08.02 BonkView primitives** [P0] — Field widths, signedness, endianness, booleans, cursor and bounds.

- **08.03 UTF-8 string layout** [P1] — Byte length versus character count, non-ASCII fixtures and truncation checks.

- **08.04 Legacy object markers** [P1] — Observed AMF-style subset, aliases and unknown markers; historical context, not full AMF claim.

- **08.05 Map database encoding pipeline** [P0] — Ordered binary fields, Base64 and URI compression, version pin and distinction from encryption.

- **08.06 Map database decoding pipeline** [P0] — Reverse wrapping, defaults, errors and unsupported versions.

- **08.07 Header and metadata layout** [P1] — Ordered fields, widths and format gates; source-backed byte table.

- **08.08 Physics header and shape tags** [P1] — PPM, ordering array, tags 1/2/3 and exact payload widths.

- **08.09 Fixture binary layout** [P1] — Field order, sentinels, nullable flags and sample bytes.

- **08.10 Body binary layout** [P1] — Transforms, material, force and fixture references; ordered schema.

- **08.11 Joint binary layout** [P1] — Tags 1–5, per-type payload and ordinary versus gear suffix.

- **08.12 Spawn and capture binary layout** [P1] — Counts, field order, widths and reference constraints.

- **08.13 Map format version history** [P1] — Version gates 1–15, defaults and migration matrix; missing evidence explicit.

- **08.14 Alternative PSON map path** [P1] — Different wrapper and merge semantics; dictionary/version investigation.

- **08.15 Decoder safety and limits** [P0] — Bounds, compression limits, counts, malformed data and validation errors.

- **08.16 Map codec test fixtures** [P1] — Synthetic and approved inputs, round trips, byte-level expected outputs and failure cases.

## 09  Skins and avatar editor

Start with what players see and control; link technical encoding details when needed.

Audience: Player, skin maker, developer, agent. Outcome: Understand, design, convert or render a skin without guessing at native rules.

18 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **09.01 What is a Bonk.io skin?** [P0] — Base disc, layered shapes, circular mask and examples.

- **09.02 Shape library and identifiers** [P0] — Picker 1–114 versus sanitizer 1–115; asset catalog and unresolved discrepancy.

- **09.03 Layer limit and editor constraints** [P0] — Object import 0–16, UI limits and separate string path; no claims of universal enforcement.

- **09.04 Skin object schema** [P0] — bc, layers, id, x/y, scale, angle, color, flips; types, defaults and field glossary.

- **09.05 Base color and RGB** [P0] — Packed 24-bit color, hex conversion and team-tint distinction.

- **09.06 Layer ordering** [P0] — Reverse preview iteration, overlap examples and z-order troubleshooting.

- **09.07 Layer positioning** [P0] — Coordinate origin, scaled positions and preview-specific units.

- **09.08 Scale and rotation** [P0] — Degrees, negative scale normalization and scale bounds.

- **09.09 Layer reflections** [P1] — Horizontal and vertical flips, transform order and example.

- **09.10 Circular masking** [P1] — Clipping behavior and difference between visual clipping and physical disc size.

- **09.11 Skin sanitizer** [P0] — Range checks, invalid-field resets, null layers and limitations.

- **09.12 Object import and aliasing** [P1] — Array length check, shared reference behavior and safe clone example.

- **09.13 Skin editor workflow** [P1] — Selection, layer order, transforms, import/export and UI limits to verify.

- **09.14 Avatar preview pipeline** [P0] — Device pixel ratio, raster oversampling, center anchors and texture composition.

- **09.15 Gameplay skin texture pipeline** [P1] — Asynchronous SVG loading, texture state and differences from preview.

- **09.16 Team colors and identity** [P1] — Tint, base color, team mapping and name/skin distinction.

- **09.17 Skin rendering troubleshooting** [P1] — Missing layers, scale cutoff, raster limits and pixel comparison.

- **09.18 Skin compatibility fixtures** [P1] — Known examples, sanitized cases, shape boundary tests and render comparisons.

## 10  Skin encoding and interchange

Keep the rationale and byte-level reference together; explain each layer of encoding to beginners and codec authors.

Audience: Player, developer, agent. Outcome: Convert a skin code to an object, understand why it looks opaque, or implement a safe decoder.

11 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **10.01 Why encode skins?** [P0] — Binary representation, compact typed fields, text transport and inferred design rationale versus developer intent.

- **10.02 Skin code anatomy** [P0] — Version marker, layer collection, layer fields, base color and wrapping; annotated educational example.

- **10.03 Version-2 header** [P1] — Observed markers, counts and class/alias representation; exact evidence.

- **10.04 Layer binary payload** [P1] — ID, floats, boolean flags and RGB; ordered field widths and sample bytes.

- **10.05 Skin Base64 explained** [P0] — Bytes-to-text conversion, padding and why it is not encryption.

- **10.06 URI escaping explained** [P0] — Reserved characters, encode/decode stages and ordering; standalone example.

- **10.07 Skin decoding sequence** [P0] — Reverse wrapping, indexed/sequential cases, sanitizer and exception behavior.

- **10.08 Legacy skin formats** [P2] — Historical layouts, fallback behavior and compatibility gaps.

- **10.09 Empty and malformed skin codes** [P1] — No-op versus reset paths, bounds and independent defensive validation.

- **10.10 Round-trip conversion guide** [P0] — Object-to-code-to-object, normalization and why bytes may differ; verified fixtures needed.

- **10.11 Skin code inspection tool** [P1] — Decode to annotated fields locally, show version and validation status without publishing user data.

## 11  Replays and recording lifecycle

Distinguish recording, representation, playback and server availability; answer the player pressing Record first.

Audience: Player, developer, analyst, agent. Outcome: Understand what is saved, find the recording, decode it or reconstruct a timeline.

21 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **11.01 What a replay actually stores** [P0] — Starting state, inputs, settings and player metadata, not video.

- **11.02 What happens when I press Record?** [P0] — Trace UI/key binding to recording request, checks, host-side history collection and submission; missing binding evidence flagged.

- **11.03 How many seconds are recorded?** [P0] — 15-second notification, cooldown and five-second minimum; trace origin helper and edge cases before claiming exact window.

- **11.04 Round recording versus manual recording** [P0] — Two inspected routines, origins, relative timeline and different goals.

- **11.05 Replay recording validation** [P1] — Normal availability, cooldown, minimum duration and messages; server acceptance unknown.

- **11.06 Starting snapshot selection** [P0] — History origin, round markers, missing-state cases and exact bounds to audit.

- **11.07 Player metadata in a replay** [P0] — Slot indices, usernames, guest flag, skin, levels and fallback metadata.

- **11.08 Replay input history** [P0] — Sparse changes, carry-forward, explicit release and input timeline diagram.

- **11.09 Replay input binary records** [P0] — Count, player slot, step and six-bit mask; widths and sample bytes.

- **11.10 Administrative events in replays** [P1] — Recorded state-change history, rebasing and version-dependent semantics.

- **11.11 Replay settings and map identity** [P1] — Map metadata, starting state, map removal from settings and database ID distinction.

- **11.12 Replay container encoding** [P0] — PSON dictionary, Base64, LZString and historical case transformation; version compatibility.

- **11.13 Replay container decoding** [P0] — Reverse wrapper, import checks and safe bounds.

- **11.14 Replay dictionary and schema** [P1] — Versioned keys, field types, unknowns and compatibility tests.

- **11.15 Replay playback initialization** [P0] — Load state, metadata, avatars, renderer and input streams.

- **11.16 Replay step reconstruction** [P0] — Resolve inputs, call physics, advance state, retain bounded history.

- **11.17 Replay speed and seeking** [P1] — Scheduler, time cap, interpolation, seek/reconstruction strategy and limitations.

- **11.18 Why replay playback can differ** [P1] — Engine version, map/state, assets, inputs and missing events; diagnostic workflow.

- **11.19 Replay submission and availability** [P0] — Observed client submission, main-menu notification, what cannot be inferred about server retention.

- **11.20 Replay analysis guide** [P1] — Offline timeline, metrics and identity handling; explain what records do not prove.

- **11.21 Replay compatibility fixtures** [P1] — Known approved/synthetic replays, expected decoded data and state snapshots.

## 12  Rendering, cameras and visual geometry

Connect physics snapshots to what appears on screen; useful for visualizers and artists without requiring a renderer implementation.

Audience: Developer, artist, player, agent. Outcome: Draw a faithful frame or explain why a visual differs from physics.

18 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **12.01 PixiJS renderer overview** [P0] — Game, thumbnail and avatar instances, resolution and quality settings.

- **12.02 Scene graph and containers** [P0] — Background, environment, disc, effects and fade ordering.

- **12.03 Screen and world coordinates** [P0] — PPM, scale ratio, container transforms, origin and examples.

- **12.04 Rendering adjacent states** [P0] — Position interpolation, no-interpolation flag and round rebuild.

- **12.05 Angle interpolation** [P0] — Sin/cos approach, wraparound, degenerate cases and examples.

- **12.06 Body and fixture graphics** [P1] — Reference traversal, transforms, shape construction and shadows.

- **12.07 Map rendering and decoration** [P1] — Draw ordering, masks, outlines, decorations and separate editor path.

- **12.08 Camera and viewport behavior** [P1] — Resize, scale, view bounds and modes; trace actual implementation before documenting exact camera rules.

- **12.09 Disc graphics and player labels** [P1] — Base shape, skin texture, name, team color and visibility.

- **12.10 Player off-screen indicators** [P2] — Condition, placement and lifecycle; source audit needed.

- **12.11 Grapple rope rendering** [P0] — Local-anchor world transform, interpolation, color, width, endpoint radius.

- **12.12 Bow draw and aiming graphics** [P0] — Aim vector, draw-dependent geometry, colors and visibility.

- **12.13 Arrow sprite geometry** [P0] — Centered rectangle, scale, tint and rotation.

- **12.14 Death-arrow outline** [P0] — Generated 40 by 20 texture, black width-6 outline and display scaling.

- **12.15 VTOL and football visuals** [P1] — Thrust state, ball and mode-specific graphics; separate paths.

- **12.16 Round and countdown graphics** [P1] — Lifecycle, timers and overlays; presentation versus rule state.

- **12.17 Renderer performance** [P2] — Quality flags, raster scale, texture reuse and cleanup; benchmark before claims.

- **12.18 Render parity guide** [P1] — Reference frames, tolerance, image comparison and approved asset usage.

## 13  Particles, animation and audio

Separate transient presentation events from persistent state and gameplay rules.

Audience: Player, artist, developer, agent. Outcome: Reproduce audiovisual feedback without duplicating events during playback.

13 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **13.01 Event-to-effect pipeline** [P0] — Physics events, render consumers, lifecycle and authoritative versus visual data.

- **13.02 Death particles** [P1] — Square texture, trigger, count and quality branch; trace velocity and lifetime.

- **13.03 Bounce particles** [P1] — Timers, impulse linkage, spawn and cleanup; evidence needed.

- **13.04 Particle colors and motion** [P2] — Team/skin color, position, velocity, fade and scale; trace per effect.

- **13.05 Screen shake** [P0] — State vector, 50ms target and 800ms return tween, easing and container offset.

- **13.06 Animation and tween timing** [P1] — Wall time versus steps, easing, frame-rate implications and reset.

- **13.07 Countdown and round transitions** [P1] — Text, fades, timing and display conditions.

- **13.08 Audio resource catalog** [P1] — Sound categories, resource names, triggers and approved asset handling.

- **13.09 Sound playback and panning** [P0] — Howler, stereo position, volume and mute gates.

- **13.10 Sound duplicate suppression** [P0] — Recent type/step tracking, bounded history and not exactly-once guarantee.

- **13.11 Sound volume and instance limits** [P1] — Per-type caps, sum reset and cleanup; source values and caveats.

- **13.12 Effects during seek and rollback** [P0] — Avoid repeating historical events; stateful presentation and safe offline strategies.

- **13.13 Visual/audio parity testing** [P1] — Event fixtures, expected effects, screenshots and audio comparison without unauthorized asset distribution.

## 14  Players, rooms, identity and UI

Answer normal player lifecycle questions while separating public identity and client UI from private accounts and server authority.

Audience: Player, developer, analyst, agent. Outcome: Interpret player records, roster changes and ordinary room behavior.

16 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **14.01 Registered versus guest identity** [P0] — Account ID, guest flag, display names and privacy boundaries.

- **14.02 Room slots versus persistent IDs** [P0] — Sparse roster indices, reuse concerns and replay identity joins.

- **14.03 Player profile fields** [P0] — Username, level, avatar, team, ping and readiness; observed field meanings.

- **14.04 Room discovery** [P1] — Room list state, filters, sorting and ordinary selection.

- **14.05 Creating a room** [P1] — Normal initialization, slot zero, lobby or quick-play branch.

- **14.06 Joining a room** [P0] — Roster copy, avatar normalization and initial state lifecycle.

- **14.07 Joining an ongoing game** [P1] — Snapshot catch-up and role of current roster; links to networking.

- **14.08 Leaving a room** [P1] — Roster removal, notifications, simulation event and cleanup.

- **14.09 Host lifecycle** [P1] — Observed notification and client UI transitions; server election/permissions not inferred.

- **14.10 Spectator classification** [P0] — Team/mode conditions, UI versus active simulation participation.
- **14.11 Teams and readiness** [P1] — Team flags, ready state, lobby display and match start conditions.

- **14.12 Quick play versus custom rooms** [P1] — Normal branching and map selection; scope of historical evidence.

- **14.13 Chat and normal UI events** [P2] — Display lifecycle, filtering and privacy; no collection of private conversations.

- **14.14 Controls and preferences** [P1] — Key bindings, settings, local persistence and accessibility.

- **14.15 Menu replay and navigation** [P1] — Returning to menu, resume, replay selection and resource cleanup.

- **14.16 Account and privacy boundaries** [P0] — What is appropriate to store in downstream tools; no credentials or unverified account linking.

## 15  Task guides, SDK and offline tooling

Organize by desired outcome, not by internal subsystem; keep tutorials separate from authoritative reference.

Audience: Developer, map maker, AI agent. Outcome: Complete a task with an example, expected result and verification steps.

15 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **15.01 Build your first offline Bonk tool** [P0] — Choose version, inspect sample data and run a safe local example.

- **15.02 Inspect a skin code** [P0] — Use a versioned decoder, validate fields, print layers and compare expected output.

- **15.03 Render a skin preview** [P1] — Layer transforms, clipping, assets and screenshot fixture.

- **15.04 Inspect a map code** [P0] — Decode, validate references, list bodies and shapes.

- **15.05 Draw a map in 2D** [P1] — World transforms, geometry, layering and known fixture comparison.

- **15.06 Visualize a map in 3D** [P1] — Extrusion of 2D shapes, separate visual depth from physics and camera guidance.

- **15.07 Read a replay offline** [P0] — Decode wrapper, inspect metadata and input timeline without network submission.

- **15.08 Reconstruct a replay frame** [P1] — Pinned engine, starting state, input resolution and expected snapshot.

- **15.09 Draw grapples and arrows** [P1] — Use recorded state and source-derived geometry, check against reference frames.

- **15.10 Compute player statistics from replays** [P1] — Observation windows, guest/registered identity, uncertainty and reproducibility.

- **15.11 Build an authorized mod** [P1] — Supported integration boundaries, version pin, local/consenting test environment and cleanup.

- **15.12 Choose a reusable SDK module** [P1] — Codec, geometry, simulation, rendering and reference packages; status and compatibility.

- **15.13 Integrate Bonk knowledge into an AI agent** [P0] — Search endpoint, structured evidence, source selection, version pin and example task.

- **15.14 Debug a compatibility regression** [P1] — Reproduce, compare versions, find changed symbol, attach test and evidence.

- **15.15 Contribute a fixture or article** [P1] — Synthetic data, expected result, evidence review and contribution checklist.

## 16  Source explorer, machine reference and AI

Separate the tools for discovering facts from the facts themselves; enable citations and reliable agent integration.

Audience: Developer, researcher, AI agent, curious player. Outcome: Find exact code evidence, understand mapping limits and use it in an answer or feature.

16 article briefs | P0/P1/P2 priorities | Status: proposed backlog

- **16.01 Source archive and variant model** [P0] — Original/unnamed/readable versions, hashes and access permissions.

- **16.02 Callable correspondence** [P0] — Original ranges, transformed AST survival, mapped candidates and limitations.

- **16.03 Bindings and lexical scope** [P1] — Scoped declarations, shadowing, observed binding correspondence and unresolved cases.

- **16.04 Semantic records and evidence** [P0] — Stable IDs, claim fields, anchors, relationships and confidence.

- **16.05 Source explorer navigation** [P0] — Search, jump to function, side-by-side range highlight, related article and tooltips.

- **16.06 Statement and identifier alignment** [P1] — What exists now, proposed finer-grain alignment, explicit ambiguous/unmapped markers.

- **16.07 Reading source annotations** [P1] — Explanations, units, observed versus inferred claims and contributor review.

- **16.08 Search query guide** [P0] — Natural language, exact symbols, aliases, constants, filters and version selection.

- **16.09 Machine-readable article schema** [P0] — Stable article/claim IDs, provenance, audience, units, status and structured examples.

- **16.10 RAG retrieval and citations** [P0] — Keyword, embedding, graph and source retrieval with version/rights filtering.

- **16.11 AI question patterns** [P1] — Direct answer, calculations, feature guidance, source explanation and unknown cases.

- **16.12 Agent integration contract** [P1] — Read-only query interface, structured result schema, citations and bounded source excerpts.

- **16.13 AI evaluation and limitations** [P1] — Gold questions, expected facts and ranges, abstention, numerical checks and citation scoring.

- **16.14 Research coverage dashboard** [P1] — Callable mapping, documented claims, unresolved anchors, tested behavior and version coverage.

- **16.15 Version comparison and changelog** [P1] — Map semantic IDs to new archives, changed claims and compatibility notes.

- **16.16 Publication and rights policy** [P0] — Curated public evidence, approved excerpts, restricted raw archive and access review.

# Appendix B. Technical reference catalog

## B.1 Purpose and scope

The 268 briefs in Appendix A describe focused explanation and task-oriented articles. They do not enumerate all technical reference entries. The Reference collection is a separate, generated presentation of reviewed structured knowledge, inspired by the granularity of GMMaker's property and type documentation. A single structure can expose many independently addressable properties without requiring an entire Learn article for every field. Important native functions, structures, fields and constants are the publication priority; investigate meaningful obscure details when they help answer a user question or unblock a project. Unknown native names are not renamed by conjecture.

The inventory below is a proposed research and reference scope, not a claim that every symbol, field or behavior is verified. Actual native names, types, signatures, defaults, ranges, version availability and field conditions must be extracted from the pinned source and approved. Use the chapter IDs in Appendix A as cross-links; create stable reference IDs independent of article slugs. Each entry may link to multiple Learn articles and Build guides.

## B.2 Reference families and expected contents

| Reference family / chapter | Entries to investigate and publish | What the entry must enable |
| --- | --- | --- |
| Version and terminology (01) | Client and format versions, units, coordinate conventions, native terminology, source variants, dependencies | Select the right edition; interpret data and source citations |
| Runtime architecture (02) | Startup, menu, in-game coordinator, lobby, input, network and graphics components; frame callbacks, resource ownership, lifecycle events | Locate the code responsible for a behavior; understand object creation and cleanup |
| Transport and input (03) | Input bit fields, history entries, peer and server delivery paths, input receipt bookkeeping, timing, scheduling, prediction and dirty-history correction | Interpret input history and timing without asserting undocumented server guarantees |
| Simulation state (04) | Snapshot, player/disc, body and projectile state, state initialization, solver configuration, step context, state events and physics units | Reconstruct a simulation state and read native fields accurately |
| Collision and scoring (05) | Collision categories/filters, contact outcomes, capture zones, team and round states, score/respawn events, mode-specific gates | Understand which interactions produce which rule outcomes |
| Movement and abilities (06) | Directional forces, balance, density/mass, action resources, heavy, arrow counters and state, grapple constraint/anchor, VTOL thrust and football rules | Look up exact constants, conditions, units, formulas, native state and relevant implementation |
| Map object model (07) | Settings, metadata, physics arrays, shapes, fixtures, bodies, joints, spawn/capture records, force zones, editor defaults and geometry transforms | Parse native references and render/edit a valid map representation |
| Map binary format (08) | Primitive types, field widths/order, headers, version gates, shape/joint tags, nullable sentinels, string encoding, compression and alternate codec boundaries | Implement and test a version-aware codec without guessing unsupported tags |
| Skin object model (09) | Base color, layers, shape IDs, transforms, flip flags, picker and sanitizer constraints, preview/gameplay rendering policies | Create and validate layers while distinguishing editor, import and renderer limits |
| Skin encoding (10) | Writer headers, primitive order, layer records, URI/Base64 wrappers, parsing variants, sanitization and error behavior | Decode and encode accurately with reviewed fixtures and bounds |
| Replay container (11) | Metadata, starting state, player slots, sparse inputs, administrative history, codec dictionary, recording origin/end, submission and playback lifecycle | Decode historical inputs, reconstruct state and understand recording scope |
| Rendering (12) | Renderer initialization, dimensions/quality, scene graph, transforms, interpolation, object lifetime, avatar textures, bow/arrow/grapple visuals | Render native geometry and effects accurately with version-scoped visual evidence |
| Particles and audio (13) | Event payloads, particle textures/lifetime, quality settings, shake, sound gates, deduplication and lifecycle | Consume presentation events without treating them as authoritative simulation state |
| Identity and interfaces (14) | Account/guest distinctions, roster/room slots, spectator/team states, lifecycle transitions, UI event bindings, client-side contracts | Interpret identity and lifecycle correctly; avoid inferring server permissions |
| SDK and tooling (15) | Native declarations, public SDK APIs, codec/geometry/replay examples, fixture harness, offline CLI and compatibility contracts | Implement a task with versioned interfaces and validated behavior |
| Knowledge and source tools (16) | Scoped symbols, correspondence candidates, evidence, annotation, fact and article schemas, release manifests, retrieval/API/MCP contracts | Locate, cite, export and retrieve approved research reproducibly |

## B.3 Entry types and required metadata

| Entry type | Required content |
| --- | --- |
| Constant or formula | Native/semantic ID, precise value, units, mode and conditions, derivation if relevant, default versus limit, source and version, related concepts |
| Structure/interface | Native structure name or explicitly reconstructed label, where created/consumed, full meaningful property table, invariants, example and version |
| Property | Native field name, scoped owner, type/nullable/optional status, default/range/units when known, meaning, assignment/read paths, conditions, related fields and evidence |
| Function/class | Native/readable names, scope, signature, parameters, return, side effects and lifetime, callers/callees, behavior, relevant source locations, mapping limits and examples |
| Event/lifecycle | Trigger, payload, producer/consumer, ordering and conditions, effects, observed limits and version |
| Binary field or format | Primitive, width/endianness, order, version gate, sentinel, constraints, nesting, encode/decode references, golden fixtures |
| Enumeration or bitmask | Values/bits and meanings, valid combinations, reserved/unknown values, version and examples |
| Coordinate transform | Input/output spaces, origin, units, formula, assumptions and worked example, validation |
| Dependency | Library purpose, observed client integration, known version if verified, relevant boundaries and source |
| Code annotation | Scoped range, native identifier, short explanation, reviewed type/signature, related facts/articles and mapping evidence |
| Compatibility entry | Edition/format/schema version, observed changes, migration guide, fixture results, supersession or deprecation |

Do not make unknowns appear to be defaults. Distinguish `null`, `undefined`, absent fields, false values and zero when evidence requires it. Do not present reconstructed TypeScript as literal native declarations. Every numerical reference states units and conditions; every formula distinguishes input, output and valid domain. A Reference page can link to the end-of-article evidence rather than repeating an entire teaching narrative. Use anchors for individual properties so search, source tooltips and AI citations can target the exact entry.

## B.4 Initial reference backlog for the proposed arrow slice

| Planning ID | Entry | Scope and evidence to collect |
| --- | --- | --- |
| REF-AR-01 | Bow resource and draw | Native `a1a`, `ds`, relevant action branch, eligibility, charge/release transitions and timing |
| REF-AR-02 | Aim angle | Native `da`, degree/radian conversion, wraparound and directional input conditions |
| REF-AR-03 | Launch formula | Base speed, maximum draw, vector components, initial velocity scope; link 06.15 |
| REF-AR-04 | Projectile state | Native fields created by arrow creation: x, y, xv, yv, a, av, did, fte, type, team; investigate other creation/update paths before asserting exhaustive schema |
| REF-AR-05 | Fixture geometry and material | Shape extents, density, friction, restitution, bullet flag and collision behavior; physical versus visual geometry |
| REF-AR-06 | Flight and lifetime | Initial lifetime field, subsequent decrement/removal, solver/velocity constraints; no unsupported maximum-flight claim |
| REF-AR-07 | Death-arrow contact | Eligibility and team/owner conditions; separate collision and rendering references |
| REF-AR-08 | Bow and arrow presentation | Draw visualization, aim interpolation, sprite dimensions, death-arrow outline and tint/scale |
| REF-AR-09 | Native function references | Scoped arrow creation, draw/release, body reconstruction, contacts and renderer symbols; original/unnamed/readable mappings when available |
| REF-AR-10 | Arrow edition and compatibility | v49 pinned evidence, relevant fixture and rendering tests, unknown historical variants |
| REF-AR-11 | Supporting fundamentals | Simulation step, units, coordinate conversion, direction vectors, radius/fixture and interpolation concepts |

These IDs are planning identifiers, not existing database keys. Initial entries should be approved only after verifying their exact scope, and linked to article IDs 06.13–06.19, 12.12–12.14 and relevant fundamentals. At least one Build guide should consume the native projectile fields and validated visual transforms. The first sandbox should demonstrate the same reviewed launch facts. Search and AI use the same released records rather than copying values.

# Appendix C. Decisions, evidence and traceability

## C.1 Open decision register

All seven rounds are complete; the product requirements are sufficiently clear to start planning implementation. The remaining items below are engineering decisions, conflicts to resolve explicitly or proposed safeguards. They do not require repeating the discovery questionnaire.

| Decision / status | Recommendation and reason | Resolve before |
| --- | --- | --- |
| D-01 Repository boundary — open | All new product code in Bonkverse/docs as requested; retain existing private bonk-reference/archive until reviewed. Do not migrate restricted raw material into a public repo. | First infrastructure PR |
| D-02 Canonical database — open | Database-backed reviewed knowledge with immutable exports, private source references and backup/restore; benchmark smallest suitable implementation. | Database adoption |
| D-03 Budget scope — ambiguous | Treat $25 initial AI allowance as included in the under-$50 total until confirmed; exact provider and quotas TBD after benchmarks. | Any paid provisioning |
| D-04 First slice — proposed | Arrows and bow mechanics plus essential physics fundamentals; validate community usefulness before committing. | Slice kickoff |
| D-05 Source/asset publication — conditional | Approved excerpts/mappings and local user files; review redistribution rights for every public artifact. | Public source/explorer release |
| D-06 Sandbox authenticity — open | Choose a lawful native or reproducibly compatible runtime, measure fidelity and isolate execution. No toy-only substitute for the release gate. | Playground pilot |
| D-07 Version model — open | Define major edition boundaries, latest-verified alias, version routes, migration and missing-version fallback. | Navigation/export schema |
| D-08 Search/editor/app stack — open | Benchmark simple static search, accessible viewer and integrated app deployment; no locked library choices. | Relevant implementation PR |
| D-09 Hosted AI stack and limits — open | Select provider/model after grounded accuracy, latency, token cost and retention benchmarks; enforce anonymous quotas and global cap. | Hosted assistant preview |
| D-10 Static versus runtime evidence — proposed safeguard | Source-backed claims published with scope; independent implementation compatibility requires fixtures/behavioral evidence. Derived claims cite premises. | Research handbook approval |
| D-11 Release versus urgent correction — proposed | Periodic stable releases, but verified serious corrections use a reviewed hotfix path and invalidate stale caches. | Release process |
| D-12 Research completeness — open | Agree meaningful symbol/property denominators, question suite and numeric thresholds per subsystem. | Vertical-slice research scope |
| D-13 Mobile/accessibility — proposed safeguard | Equivalent capability with alternate layouts; add screen-reader support and verify touch/keyboard workflows. | Shared UX foundation |
| D-14 Local archive/AI privacy — open | Keep files local; send only explicitly permitted selected context to a hosted service. Define consent UI, retention and threat model. | Explorer/AI integration |
| D-15 Governance and maintenance — confirmed core, details open | Maintainer approves contributions; define preview access, review queue, correction SLA, release cadence and deprecation duration without arbitrary deadlines. | Public contribution/release launch |
| D-16 First-release breadth — open | Deliver all six experiences and eleven release gates for a clearly bounded initial subsystem; decide if further systems are needed before broad announcement. | Release readiness review |

## C.2 Prior pilot research cards (retained)

These are candidate articles and source evidence from the original planning document, not a completed source audit. Use them to assess the editorial standard and later subsystem slices.

| Article | Existing evidence / remaining research |
| --- | --- |
| 06.15 Maximum arrow launch speed | Readable v49 L4259–4278, L4380–4409: 15 + draw, cap 100, nominal maximum initial launch speed 115 units/s. Audit subsequent velocity limits separately. |
| 04.01 Default player radius | L3731, L3743–3747: default 1, balance adjustment clamped -0.95 to 1. Verify mode-specific behavior and UI bounds before universal claims. |
| 11.02 What happens when I press Record? | L28787–28853, L29120–29141: host history assembly, 15-second notification/cooldown, five-second minimum check. Trace UI/key binding, origin helper and server availability separately. |
| 10.01 Why encode skins? | L5572–5607: typed binary fields, Base64 and URI encoding. Explain transport/serialization purpose; do not attribute undocumented developer intent. |

## C.3 Discovery traceability

This matrix records how each completed discovery round is represented in the specification. The exact user selections and additional input are the authoritative decision history; this document synthesizes them into requirements rather than reproducing the questionnaire verbatim.

| Round / answered questions | Confirmed requirements represented | Sections |
| --- | --- | --- |
| 1 — 10 | All six product purposes and audiences; comprehensive client/history/community coverage; familiar-game/no-programming default; identity inside Docs; free anonymous access; native-style demos; successful community/ecosystem use; no clutter/raw dump/shallow articles | 1, 2, 4, 6, 12 |
| 2 — 15 | Adaptive intros; self-contained prerequisites; focused articles; natural teaching and derivations; approved source/variant annotations; meaningful granular reference; JS/TS default; verified claims; separate editions and community collection; Build tasks/case studies distinct from native research | 2, 3, 5, 10, 11, B |
| 3 — 20 | Shared Bonkverse/Jost/themes, Bonk-inspired media; homepage content; switcher including home; topic browsing and recommended path; symbol indexes/filtering; adaptive layouts; quick answers; command palette/results; global edition; code actions; three sandbox placements; visual teaching; mobile parity/accessibility; permanent links, minimal tracking | 2, 4, 5, 6 |
| 4 — 20 | Annotated research environment; original/readable default, unnamed and resources where permitted; independent panes and mapping confidence on demand; symbol navigation/tooltips/annotations; clean toggles; simple relationship lists; isolated experiments; mobile browser; downloads/API/npm/CLI/MCP; native names/types; tests; AI integration | 5, 7, 8, B |
| 5 — 22 | Adaptive knowledge assistant, no uploads or general coding at launch; verified knowledge only, scoped citations and source variants; drawer/full chat/selection context; ordinary search first; selected edition; external agent tools/data/offline retrieval; local chat with controls; free throttled usage; evaluations | 7, 9, 12 |
| 6 — 24 | Readable source with original correspondence; native evidence; notes, evidence classes and fixtures; concise reader evidence; meaningful coverage; automatic archive/diff + manual verification; contributor requests/review, bibliography, corrections; local archives and approved materials; structural extraction with human review | 5, 8, 10, 11, C |
| 7 — 28 | Vertical slices; selected early topics; eleven launch gates; separate preview; existing docs repo, dedicated DB and versioned exports, manual PRs; Docusaurus plus integrated apps, static first, shared UI, simple technology, Pages/Railway; under-$50 budget and up to $25 inference; local default; periodic releases, metrics, version compatibility; planning governance; no deadlines; one master document | 8–13, C |
| Total — 139 | Consolidated confirmed requirements; recommendations and unresolved details separately labeled | Entire document |

## C.4 Planning and research sources

Primary planning sources: the seven completed product-discovery responses and subsequent editorial discussion in this Bonkverse project; original `Bonkverse_Internals_Master_Plan.md` (planning draft 0.1, 13 December 2026). Appendix A preserves its exact 268 article IDs, descriptions and priorities; the chapter taxonomy and planned scopes are not an assertion of completed research.

Historical technical baseline from the original master plan: private `Bonkverse/bonk-reference` commit `20ca97f86fc5bed899df41ce35675b92396cd179`; readable v49 SHA-256 `3da7454aa4b223bffc30afba4e005c3063e9197022c983a61a907726ef79802d`; integration workflow run `49072443752`. Public Docs main previously inspected at `d3a9c0836cd202924df2a08be5a4d0b30a212d96`, with Docs PRs #18–22 merged. These are preserved baseline references, not a new audit of live repositories during this consolidation.

Community research bibliography starting points (verify and attribute when used): GMMaker documentation (https://sneezingcactus.github.io/gmmaker/docs/index.html); Demystify-Bonk (https://github.com/WolfRichie/Demystify-Bonk); historical Bonk Deobfuscator research; Bonkverse Skin Editor, Replay Renderer, Bonk Map Studio and platform implementation case studies. Community references are secondary evidence until verified against native source; no claims of redistribution permission are made.

## C.5 Approval and next action

Adopt this v2 specification after maintainer review. Proposed next step: create a version-controlled planning PR in Bonkverse/docs, retain the original article IDs, record the decisions D-01 through D-16, and prepare S0-01/S0-02 before the first vertical slice. Keep the document editable and make more detailed supporting RFCs/ADRs only as needed. No GitHub repository changes, source publication, database provisioning, AI deployment or new runtime testing are performed by this planning deliverable.