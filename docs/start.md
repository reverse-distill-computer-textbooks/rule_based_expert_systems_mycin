# Start here

A rule-based system can reach a result, record the actual support for it, and ask for more evidence. Those are different jobs. This guide follows a historical study of these design choices while using new, nonclinical teaching examples only.

[Chapter index](../CHAPTERS.md) · [Exact print contents](https://www.shortliffe.net/Buchanan-Shortliffe-1984/Contents.pdf) · [Cross-chapter review](review.md)

![Two rules with intersecting premises](../diagrams/rule-overlap.svg)

## Rule audit lab

Compare a pairwise overlap criterion with enumerating all Boolean assignments. Different conclusions for overlapping premises deserve review but are not necessarily an unintended conflict when a priority policy exists. [Python](../examples/python/rule_audit.py) · [Rust](../examples/rust/rule_audit.rs)

## Why trace lab

Log which toy routing rules the engine considered and the missing premises before a match. A first-match trace cannot claim that the remaining rules are globally inapplicable. [Python](../examples/python/why_trace.py) · [Rust](../examples/rust/why_trace.rs)

[Run both labs](../labs/README.md). Read [rule-base checks](08.md), [explanations](18.md), and [evaluation](30.md) together.
