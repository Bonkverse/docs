# Internals publication contract

The private Bonkverse/bonk-reference repository remains the research source of truth. This public repository contains a curated educational edition. Initial research commit: 20ca97f86fc5bed899df41ce35675b92396cd179.

## Reviewable publication path

1. Update and validate research in the private repository.
2. Write independently authored explanations, diagrams and offline examples in a docs PR. Cite version, readable source line ranges and semantic IDs. Record the research commit.
3. Review third-party rights, privacy, authorization boundaries and factual claims before merging. Never copy archives, raw source, provenance assets, private identifiers/credentials or unreviewed research files.
4. Run the existing Docs PR workflow (typecheck and static build). Merge only after review; main deploys to GitHub Pages.

No credentials for the private repository are added to the public build, and no automatic import of private artifacts is enabled. Research updates require an explicit curated PR. This is intentional until a reviewed export format exists.

## Article template

Title, version and scope; conceptual explanation; data model or diagram; independently written code example with execution instructions or explicit pseudocode label; source references with semantic IDs and line ranges; limitations and related chapters. Separate observed behavior from derivations and hypotheses. Preserve the shared Bonkverse theme and existing navigation.

## Planned chapters

Architecture and networking; simulation and mechanics; maps and skins; replays and rendering; player lifecycle; interactive examples; curated searchable symbol index; publication validation. No raw source explorer in the public site without an explicit rights review.
