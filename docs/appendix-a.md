# Appendix. A new annotated dialogue

[Print appendix](https://www.shortliffe.net/Buchanan-Shortliffe-1984/Appendix.pdf). This is a fictional library-routing transcript, not a transcription or reproduction of the historical interaction.

## A decision trace to replay

1. Operator enters `item_kind=foldout` and leaves `condition` unknown.
2. Engine asks for condition because the normal foldout route requires an explicitly sound item. It does not infer that the item is damaged.
3. Operator records `condition=sound`; the engine recommends the flat-tray route and shows the two supporting entries.
4. Operator corrects `condition=damaged`; the engine withdraws the first recommendation, routes the item to review, and retains the old trace with its superseded evidence.

## Review Q&A

**Q:** What would an auditor need to reproduce both answers? **A:** The rule version, ordered input revisions, recorded unknown state, and whether the first result was withdrawn or overwritten.
