# B2 passage repair investigation

The archived eight-exchange Kilo Super VL capture records three B2 candidates with a 600–750 word bound. Counts below come from its stored generation provenance. No provider requests were made for this investigation.

| Candidate | Initial words | Repair results | Outcome |
| --- | ---: | --- | --- |
| 1 | 314 | 311 then 311 | Both revisions were still underlength |
| 2 | 280 | 280 then 280 | Both revisions left the prose count unchanged |
| 3 | 345 | 373 measured in the rejected repair response | The repair failed schema validation and was never accepted |

All eight calls reported a normal stop with a 3,000 completion-token ceiling. The 17,849 reported tokens cover the full exchange set. The stored record shows a correct hard-length gate, no accepted repair, and no truncation signal. It does not establish how the model interpreted its revised paragraph budgets.

The current worker retains measured totals, before-and-after prose, paragraph targets, the requested delta, and the repair result. It rejects a repair that moves no closer to the allowed range and keeps the remaining operation budget for a new candidate. It preserves the passage title, metadata, unreplaced paragraphs and paragraph IDs during targeted repairs. A repair still must pass the hard bounds before questions are dispatched.

[Archived campaign report](archive/live-evaluation-kilo-supervl-20261227.md)
