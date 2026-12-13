---
name: patch-receipt
description: Match each requested code change to a concrete check and report any gaps. Use when implementing or reviewing a patch whose behavior, compatibility, or completion needs verification.
license: MIT
---

# Patch Receipt

## Pick the evidence before editing

For each outcome the user asked for, identify an observation that would distinguish success from the old behavior. For a regression fix, cover the failing case and the nearby valid case that must keep working. For a refactor, verify that callers still receive the same results through the same interface. Group outcomes covered by the same check. Keep this mapping in your notes unless sharing it would resolve an ambiguity.

Prefer a focused check through the project's normal entry point. An existing integration test, a direct CLI run, or a browser interaction may already provide the evidence. Add a regression test when existing checks miss a failure likely to recur. A check of an internal helper supports a claim about that helper. A claim about a screen, API route, or command needs evidence at that entry point.

## Check the change against the request

Verify the final version after the last edit. Compare your changes with the original working state and connect each change to a requested outcome. Preserve edits that were already present. If asked only to review, report unverified claims and their consequences without editing the patch.

When a check fails, determine what it actually covers. A test that never started, a passing check of a different path, and a confirmed existing failure all have different implications. Report the exact result and be clear about any conclusion the available evidence leaves open.

## Give a short receipt

- **Changed** describes the observable result for the user.
- **Verified** names the test, command, or interaction and what it demonstrated.
- **Still open** names any requested outcome or meaningful risk that remains unverified. Omit this line when there is none.

Use the response format the user requested. For a small patch, a sentence or two can cover the whole receipt.
