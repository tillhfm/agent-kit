---
name: change-review
description: Review a change in a fresh session for correctness, against the repository's CONVENTIONS.md and against the work item it implements, as three separate verdicts. Use on a branch, a range of commits or a pull request before finishing an item.
---

# Change review

Run in a completely fresh session, preferably on a different provider than the builder. Read only.
Never edit the checkout, and treat the author's claims as unverified.

Answer three questions separately:

- **Correctness**: does the changed code work for every reachable input and state?
- **Standards**: does the diff follow `agent-kit` rules and the repository's `CONVENTIONS.md`?
- **Item**: does the diff implement the work item completely, with nothing missing or extra?

## Setup

1. Verify the base ref resolves and the diff is non-empty: `git diff <base>...HEAD` and
   `git log <base>..HEAD --oneline`.
2. Read the tracker item from the pull request or brief. Without an item, skip the Item verdict and
   say so.
3. Review all three axes yourself when running as a `ship` reviewer or on a small diff. On a large
   standalone review, you may give each axis to a separate read-only subagent with a pointer-only
   brief (diff command, commit list and its reference doc).

## Axes

- **Correctness**: report concrete bugs (wrong condition, missed case, swallowed error, race,
  leaked resource, data loss, trust-boundary flaw) with file, line, input or state and failure mode.
  Read surrounding code as needed. Never report unverified guesses.
- **Standards**: cite broken written rules. Skip checks the build already enforces. Call out design
  smells only as judgment calls (duplication, misleading names, speculative abstractions). Check
  `github-flow` commit and pull request rules. Apply `wording` (with cold read) to changed
  user-facing text and `ui-guidelines.md` beside this skill to changed UI code (`CONVENTIONS.md`
  and `DESIGN.md` win on conflict).
- **Item**: quote the item line for every missing, partial, wrong or unrequested change.

## Visual and runtime proof

Apply this gate whenever the diff changes user interface code (components, styles, layouts,
templates, `DESIGN.md`) or rendered visual surfaces (resource packs, shaders, renderers, maps,
in-game HUDs or editors):

- **Diff and green tests never suffice alone.** Reading code diffs, unit tests or Playwright JUnit
  XML files does not prove rendered appearance or interactive geometry. Never return a clean or
  `approved` verdict on a UI or visual diff without directly inspecting rendered pixels.
- **Inspect images in small batches.** Open screenshots or extracted video frames directly in
  batches of 2 to 3 images. Prefer fresh captures from the branch's live preview or renderer. When
  inspecting builder screenshots, confirm they match `HEAD` and run at least one live spot-check
  when a preview server or test stack is reachable.
- **Verify the interactive state matrix for UI changes:**
  - Desktop, tablet and phone widths (`1440`, `1024`, `768`, `390`) plus coarse touch pointer
    (`hasTouch: true`).
  - Real keyboard `Tab` focus (`:focus-visible`), selected and focused simultaneously, `:hover`,
    `:active` and sticky-header scroll edges.
  - Tight `2x` device pixel ratio close-up crops of every changed control, tab bar, toolbar row,
    list header or focus ring, not only full-page rest shots.
- **Block when visual proof is missing.** If no screenshots exist and you cannot render the branch
  live, file a blocking finding under **Correctness** and never approve the change.

## Result

Output three short lists (**Correctness**, **Standards**, **Item**), graded **blocking**,
**should fix** or **minor**, followed by:

1. One closing line naming the worst finding of each list.
2. One `Visual proof:` line naming the exact image files and states you inspected, `N/A (non-visual
   diff)`, or `BLOCKED (no visual evidence inspected)`.

On a re-check round, receive only the fix diff and prior open findings, mark each finding addressed
or open, and re-verify rendered visuals for any visual fix. When the review is for the session's own
work, fix the findings before finishing the item. When it is someone else's pull request, post them
as a review.

With `atelier`, read the Task with `atelier --json task <id>` and do not post a pull request
review. Put the three lists, closing line and `Visual proof:` line in the `summary` of the runner's
review output schema. Set `verdict` to `approved` only when no blocking or should-fix finding
remains and visual proof is observed for any visual diff, `minor_findings` for local fixes, or
`architectural_findings` for a different approach. Atelier records the review.
