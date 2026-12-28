# ADR-003: The repo graph is generated; no separate documentation site

## Decision

The repo's map is `graph/repo_graph.json`, generated deterministically from the canonical data and the tree by parsing and imports, rebuilt in the gate. CODEOWNERS is generated from the same graph. No separate documentation site or wiki is maintained.

## Basis

The predecessor corpus litigated this internally: a playability-packet document proposed a generated doc graph with a documentation-site viewer, and its own challenge review returned a revise verdict on two grounds, split-brain (the site becoming a second home for facts held elsewhere) and maintenance weight. The split-brain ground lapses in a local repo where the graph is generated from the same tree it maps and can hold no fact of its own. The maintenance ground stands against the site, not against the graph.

## Consequences

The graph is a generated surface under ADR-001: it owns nothing, and a hand edit to it is a defect. The viewer question is closed unless a later ADR reopens it with the maintenance cost priced.
