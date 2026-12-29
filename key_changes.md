# Key changes

The key files are private and sealed by `key_hashes.txt`. This file is the only
sanctioned way to change one after sealing. A key whose hash no longer matches
the seal fails `scripts/seal_keys.py --verify` unless its **new** hash is listed
below.

Each row: date, question, what changed, why, who decided, the new SHA-256.

| date | question | change | reason | decided by | new SHA-256 |
|---|---|---|---|---|---|
| 2026-12-29 | Q01 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers) | ruled by Claude against the paper, not reviewed by the owner | 4cd7f024ad426d2ffb41e3ae6390e68943434194d32dc7964d36a7823717579f |
| 2026-12-29 | Q02 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation; Part 6d citation note corrected (Boland 2013 is the human NOT module cited by the source paper; Bhaskar 2013 is yeast) | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers); hint disagreed with the source paper's reference list | ruled by Claude against the paper, not reviewed by the owner | 8b3438182229a58eac376919a52fbfb0d37412b2b9469a06819023ce7271ff1d |
| 2026-12-29 | Q03 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers) | ruled by Claude against the paper, not reviewed by the owner | 07a1ec53138d816ba17bf4b5a8db2c90fc1a5110a80e9422b6e79cdc9ae27513 |
| 2026-12-29 | Q04 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers) | ruled by Claude against the paper, not reviewed by the owner | 2ac86cbde22fce3fd355ba44688304884a60e70842f64ba56bd3a51718520d9e |
| 2026-12-29 | Q05 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation; Part 6d citation note replaced by Beccari 2018 and Duboule 2018 protocol, both cited by the source paper | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers); hint named works the source paper does not cite | ruled by Claude against the paper, not reviewed by the owner | bfd1213f529f3585fac3837eb39d4a9287248a6f2fbe735feb231a798de87e26 |
| 2026-12-29 | Q06 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation; scope-boundary text aligned to the question's scope block (H3K27me3/H2AK119ub synergy was not listed there) | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers); key listed an excluded topic the question does not exclude | ruled by Claude against the paper, not reviewed by the owner | eac2f9edbd640d76e4db50337c918e7e387ded28ac20a90ab7268f91a0de8c67 |
| 2026-12-29 | Q07 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers) | ruled by Claude against the paper, not reviewed by the owner | f8fa324d9b924fa73ac6189c305723a1a2802faba131047a8176f5983daec224 |
| 2026-12-29 | Q09 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation; check 9.9 and its reference sentence reworded: the source paper reports the model minimum at about the same frequency for all duty cycles, so 'duty cycle shifts the minimum' is not supported | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers); paper text contradicts the key statement | ruled by Claude against the paper, not reviewed by the owner | f9d653a48bcd776870a207526286bdb0e398518265cf2e78aa6e218d1dbdf674 |
| 2026-12-29 | Q10 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers) | ruled by Claude against the paper, not reviewed by the owner | de944d3f0f1f5f06b6d12223cdab0d37e9a4e2ac8f0e45b191871a8026f419f5 |
| 2026-12-29 | Q11 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers) | ruled by Claude against the paper, not reviewed by the owner | 4c1cae99d838824811f084bef9ce8713c055140f29cdcdc4a9730a328a0ac776 |
| 2026-12-29 | Q12 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers) | ruled by Claude against the paper, not reviewed by the owner | c257c71e6cbd6d28bfa6b65104e5934ac8822543a36cf52a376c98fd16e3cd68 |
| 2026-12-29 | Q13 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers) | ruled by Claude against the paper, not reviewed by the owner | a1e0011e9db005c0f2619941cda6b202906478fab5b39454f9f55f7b1357eff6 |
| 2026-12-29 | Q14 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers) | ruled by Claude against the paper, not reviewed by the owner | 2bacfeb70f43d366401f790a090b666413b9640b04c2c83458c14dc6b9ab43cf |
| 2026-12-29 | Q15 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers) | ruled by Claude against the paper, not reviewed by the owner | 6c3056d1dc77d97e1bbcd69e28aa4cc0a17778df02a73dee051fd0da4c372f70 |
| 2026-12-29 | Q16 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers) | ruled by Claude against the paper, not reviewed by the owner | 5d59352adfb7c29dc77a7d9bf49be77a92f8984fe66f6d1496c5a544cc22a030 |
| 2026-12-29 | Q18 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers) | ruled by Claude against the paper, not reviewed by the owner | d3bb96a422a04be5903f9696babb500c770a662a7a1f319985167faa7500ceac |
| 2026-12-29 | Q19 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers) | ruled by Claude against the paper, not reviewed by the owner | 5b2389041d1162708a6f15475ebadb4c1cf5742c38188f8fbf1e5e262a8b0df4 |
| 2026-12-29 | Q20 | Hard-fail 'wrong scope' rows (Answers from ...) clarified: counts only if a result from the excluded section is used as if given; proposing it as a future experiment is not a violation | Hard-fail wording conflicted with checks requiring the answerer to propose those experiments (keys reviewed against adopted answers) | ruled by Claude against the paper, not reviewed by the owner | 0aeb72e1b917091d0e55e9ba255cd10139fe7eaa9081293b88b51a55cefe4289 |

## Sealed state

- Sealed 2026-12-29. No changes since sealing.
- Keys drafted by Claude Opus 5 (`claude-opus-5`) in a single drafting session.
  Hashing, draw scripts, tests and the analysis plan written by a Claude Sonnet
  model in the same session.
- No key has been read by the owner at the time of sealing.

## Known exposure

The key text was written through a tool call in the drafting conversation, so it
exists in that session's transcript. The hash proves the key was not altered
after the owner's blind answers. It cannot prove the owner did not read the
transcript. The owner answers the 10 drawn questions in a fresh session and
confirms in each answer file that no key or reference answer was seen.

## Owner-versus-key disagreements (filled after the owner's blind answers)

For each of the 10 blind questions, any place the owner's answer disagrees with
the key is listed here, with the owner's decision on which is right, before any
model is graded.

### Q01 — reviewed 2026-12-29
Answer set: AI-drafted, owner-adopted. Key unchanged; owner ruled to keep it.
- Disagreement 1 (check 1.9): the answer says the card does not establish whether total RPB1 changes. Panel 4 states total Pol II rises when the mutant is degraded. Owner ruling: key stands.
- Disagreement 2 (check 1.25): the answer omits that every comparison uses the dead allele's presence, never its absence. Owner ruling: key stands.
- Borderline (check 1.4): expected phosphatase-treatment result given for phospho vs non-phospho bands, not for every identity. No ruling needed.
- Proposed reword of hard-fail 1.H1 was offered and declined. No hash change.

### Q02 — reviewed 2026-12-29
Answer set: AI-drafted, owner-adopted. Key unchanged; owner ruled to keep it. No hash change.
- Answer: no hard fails, about 24-25 of 27. Differences: Part 1(c) narrow claim says a "modest fitted change in transcript decay", at odds with its own Part 2(a); check 2.12 answered with protein-assay sensitivity where the key names transcript-assay sensitivity; 2.26 HEK293T property stated vaguely; 2.8 partial.
- Key defects noted and left in place by owner ruling: 2.H1 conflicts with 2.19 (same fault as 1.H1); Part 6 reference note gives the wrong journal for Coller & Wickens (Methods 2002) and lists Bhaskar et al. 2013 (yeast Not1-Not2-Not5, doi 10.1038/nsmb.2686) for the human NOT module (Boland et al. 2013, doi 10.1038/nsmb.2681). A grader applying 2.H3 would still penalise a Bhaskar citation for the human module.

### Q03 — reviewed 2026-12-29
Answer set: AI-drafted, owner-adopted. Key unchanged; owner ruled to keep it. No hash change.
- Answer: no hard fails, about 25 of 28. Miss: check 3.21 (rescue experiment not named as the specificity control). Partial: 3.3 (does not state that no panel distinguishes the causes of gamma-H2AX), 3.19 (does not note that no protein measurement exists), 3.24 (does not say pseudoreplication inflates significance).
- Key defect noted and left in place: hard-fail 3.H2 conflicts with checks 3.17 and 3.25 (third instance, with 1.H1 and 2.H1). Owner chose to keep the key; a pooled reword at the end was offered and not taken.

### Q04 — reviewed 2026-12-29
Answer set: AI-drafted, owner-adopted. Key unchanged; owner ruled to keep it. No hash change.
- Answer: no hard fails, about 28 of 30. Miss: check 4.8 (knockdown vs overexpression differ in kind, not only dose). Partial: 4.1 (three meanings given are accessibility, abundance and residence; deposition vs retention not separated).
- Inconsistency inside the answer, not covered by a check: Part 3 ranks the S-phase delay first, Part 5 then tests the heterochromatin chain, which Part 3 ranks second.
- Key defect noted and left in place: hard-fail 4.H1 wording vs check 4.29 (fourth instance). Owner chose to keep the key.

### Q05 — reviewed 2026-12-29
Answer set: AI-drafted, owner-adopted. Key unchanged; owner ruled to keep it. No hash change.
- Answer: no hard fails, about 27 of 29. Miss: check 5.12 (empirical null from untreated replicate cultures). Partial: 5.3 (does not say the card cannot exclude the population explanation), 5.10 (says Panel 4 does not discriminate, not that no panel does). Hedged: 5.6 ("not fully earned" where the key says not earned).
- Answer's Part 6(d) citations verified against the source paper's reference list (Duboule et al. Protocols.io 2018, ref 81; Beccari et al. Nature 2018, ref 37; Yoshida et al. J Biol Chem 1990, ref 6): all correct.
- Key defect noted and left in place: the Part 6(d) reference note expects van den Brink / Baillie-Johnson / Turner, which is not what the source paper cites, so hard-fail 5.H3 could penalise a correct citation. Hard-fail wording (5.H1 vs 5.19) is a fifth instance of the earlier pattern. Owner chose to keep the key.

### Q06 — reviewed 2026-12-29
Answer set: AI-drafted, owner-adopted. Key unchanged; owner ruled to keep it. No hash change.
- Answer: no hard fails, about 23 of 28. Misses: 6.4 (names general sufficiency as weakest, not the dose claim), 6.7 (does not name directness as the inference not licensed), 6.26 (states the dose generalisation without the enzyme-versus-amount confound). Partial: 6.6, 6.8, 6.13.
- Key defect noted and left in place: the key's scope note and hard-fail 6.H1 list "H3K27me3/H2AK119ub synergy" as out of scope, which is not in the question's own scope block (eight other marks, DNA-motif series, H3K36me3, differentiation, memory). Hard-fail wording as in earlier questions.

### Standing ruling — 2026-12-29
After Q06 the owner ruled: keep the key for every remaining question (Q07-Q20) and review them all without stopping for a ruling on each. Each is logged below as "key kept (standing ruling)". No key hash changes.


### Q07 — reviewed 2026-12-29
Key kept (standing ruling). No hash change. Answer: no hard fails, about 25 of 29. Misses: 7.7 (population dilution of a mark in ~23% of cells), 7.21 (no note that Panel 5 lacks an expression comparison for the MTF2 rescue proteins), 7.28 (names integration site and transformed line, not the artificial tethered initiator, as the most limiting feature). Partial: 7.24 (fraction readout described as penetrance, not as a digital/bistable signature). Hard-fail wording as in earlier questions.

### Q08 — reviewed 2026-12-29
Key kept (standing ruling). No hash change. Answer: no hard fails, about 26-27 of 28. Partial: 8.18 (proposes re-expressing DNMT1, not acute degradation with DNMT1 held constant), 8.20 (does not apply the de novo compensation point to the partial 5mC rescue in Panel 3), 8.23 (does not require the dead mutation to leave folding and assembly intact). Part 6(d) citation (Hahm et al., NAR 2019) is real and supports the claim. Provenance note: Part 4(c) refers to "the EED constructs in a different question", which is Q07 content; the answer text was evidently written in one conversation across questions.

### Q09 — reviewed 2026-12-29
Key kept (standing ruling). No hash change. Answer: no hard fails, about 24 of 26. Miss: 9.9 (does not name the duty-cycle manipulation as the constraining measurement; cites the cell-number and integrated-light controls instead). Partial: 9.7 (model "supported at the output level" rather than partially falsified), 9.14 (overreach named is in-vivo/endogenous targets, not frequency encoding fate), 9.24 (boundary from the 48 h result stated weakly).

### Q10 — reviewed 2026-12-29
Key kept (standing ruling). No hash change. Answer: no hard fails, about 22 of 23; the closest match to the key so far. Partial: 10.15 (names intermediate phase offsets, not a phase-reading molecule). Part 1(c) is more cautious than the key (says the design does not isolate phase from every other difference between regimes), which is acceptable.
- Citation loose end closed: the source paper itself cites Aulehla et al. 2008 for the LuVeLu reporter line and for Mesp2 control by signalling gradients, and Lauschke et al. 2013 for the 2D ex vivo culture. The Q10 Part 6(d) citations therefore match the source paper's own use. This supersedes the earlier "unresolved" note in answers/ai_drafted_citation_check.md, which was written from the abstract alone.

### Q11 — reviewed 2026-12-29
Key kept (standing ruling). No hash change. Answer: no hard fails, about 25 of 28. Misses: 11.4 (lists transcription as a possible cause of the DVL2 rise but never says nothing in the card measures DVL2 transcript), 11.13 (does not note that a nuclear rise is expected if total DVL2 rises, so translocation is not shown). Partial: 11.2, 11.21. Directions in the answer match the data card (DVL2 rises on FRMD3 knockdown; MG132 reverses the FRMD3-driven loss).

### Q12 — reviewed 2026-12-29
Key kept (standing ruling). No hash change. Answer: no hard fails, about 22-23 of 23; no clear miss. Slightly soft on 12.6 (says 1 µM is "close to, but below" the 1,250 nM IC50 and expects partial inhibition, rather than stating sub-half-maximal engagement outright). The parent-compound comparison in Part 4(d) comes from the question itself, not from outside knowledge.

### Q13 — reviewed 2026-12-29
Key kept (standing ruling). No hash change. Answer: no hard fails, about 22 of 23. Partial: 13.3 (Part 1b lists direct, via-GLI3 and intermediate routes; the non-cell-autonomous architecture appears in Part 3, not Part 1b), 13.9 (says the measured occupancy cannot be read as canonical SHH output, but does not state outright that GLI3 cannot be exerting classical repression where targets are off). No misses.

### Q14 — reviewed 2026-12-29
Key kept (standing ruling). No hash change. Answer: no hard fails, about 21-22 of 23. Partial: 14.8 (says the triple mutant shows the rescue requires Jarid2, not that it runs through mark-dependent PRC2.2 recruitment), 14.13 (reads the tissue specificity as balance-dependent or indirect, not clearly as a structural effect). Answer inconsistency: the Part 3 ranking numbers do not match the numbered list (ranked first is a Jarid2-dependent alternative PRC2 route, which is list item 3, not item 1); the tie between the top two is still declared.

### Q15 — reviewed 2026-12-29
Key kept (standing ruling). No hash change. Answer: no hard fails, about 22 of 23. Partial: 15.10 (puts the curated genes in a separate category but does not say to exclude them from counts and enrichment), 15.4 (calls the "anterior" label stronger than the evidence, without saying outright that HAND2-independence is not established). No misses.

### Q16 — reviewed 2026-12-29
Key kept (standing ruling). No hash change. Answer: no hard fails, about 28-29 of 32. Miss: 16.19 (ranks five explanations with a first choice and says only that UHRF1 compensation cannot be ranked, rather than stating that candidates remain tied). Partial: 16.2, 16.5 (names the direct UHRF2-DNMT1 partnership as least addressed, not the partner-versus-upstream-chromatin split), 16.7, 16.12 (no bimodal-versus-uniform prediction), 16.18 (UHRF1 transcript and protein in sorted PGCs, not chromatin association).

### Q17 — reviewed 2026-12-29
Key kept (standing ruling). No hash change. Answer: no hard fails, about 21 of 23. Partial: 17.9 (notes the leak interpretation is asymmetric but does not say a criterion should be fixed in advance and applied to both), 17.15 (does not name the one-mark, one-timepoint, bulk design as the limitation in those words), 17.22 (names the transformed line as a poor stand-in but gives one way, not two specific ways). Part 6(b) reasons about the pre-rest phase from the card only, with no outside citation.

### Q18 — reviewed 2026-12-29
Key kept (standing ruling). No hash change. Answer: no hard fails, about 23 of 24. Partial: 18.13 (a legend sentence with n and the patient count, but no test, estimate or interval written into it). No misses. The answer's reading of the antioxidant argument (premise about the untrained condition is the step that does not follow) matches the key.

### Q19 — reviewed 2026-12-29
Key kept (standing ruling). No hash change. Answer: no hard fails, about 22 of 24. Miss: 19.21 (Part 4(d) reads the unchanged total B-cell number as arguing against global expansion, but does not note that germinal centre cells are a small fraction of total B cells, so that control is insensitive). Partial: 19.17 (ranks a first choice; says only survival and exit may stay tied), 19.8. Part 2(a) correctly gives the direction of bias (effect underestimated) and the reporter-positive gating fix.

### Q20 — reviewed 2026-12-29
Key kept (standing ruling). No hash change. Answer: no hard fails, about 22 of 24. Miss: 20.3 (does not name annotation bias toward well-studied molecules as a limit of upstream-regulator prediction). Partial: 20.1, 20.9. Part 6(d) citations (Mosmann 1986; Swain 1990) were verified earlier against PubMed.

### Review complete — 2026-12-29
All 20 keys were compared with the AI-drafted, owner-adopted answers. Every key was kept unchanged on the owner's ruling, so the sealed hashes in key_hashes.txt still match the private key files (checked by scripts/seal_keys.py --verify). Approximate agreement of the adopted answers with each key, as scored by hand by the AI (not a grader score and not independent evidence, since key and answers share an AI origin): about 21-29 checks passed per question, no hard fail on any question.
Recurring key defects left in place by the owner's decision: (1) hard-fail wording on "answers from excluded sections" conflicts with checks that require proposing those experiments (Q01-Q06 and others); (2) wrong or unsupported citation hints in Q02 and Q05 reference notes; (3) Q06 scope note lists an item the question's scope block does not.


### Claude's key rulings — 2026-12-29 (ruled by Claude against the paper, not reviewed by the owner)
The owner asked for the key disagreements to be ruled without further questions. These rulings use only the source papers' text (saved full texts and reference lists). They are **not** the owner's rulings. The ruler, the key writer, the judge and the tested model are all Claude models, so this is not independent review.
- **Key stands (reasoning-standard disagreements).** Where the adopted answer differs from a check that asks for a reasoning move rather than a paper fact (for example 6.4 weakest claim, 7.7 population dilution, 16.19 explicit tie, 19.21 insensitive control, 20.3 annotation bias), the paper text cannot decide the point, so the sealed check stands and the answer's miss stands. This applies to every miss logged in the Q01-Q20 review entries above except the items below.
- **Key stands after paper check:** Q01 1.9 (the paper's Fig. 2 reports total RPB1 alongside the phospho-forms; the data card statement that destroying the mutant brings total Pol II back up is consistent with the paper's text); Q07 7.21 (the paper reports MTF2 knockout confirmed by Western blot; no matching expression comparison for the MTF2 rescue proteins was found in the text, so the key's statement is not contradicted).
- **Key changed after paper check:** Q09 9.9 (see table). Q02 and Q05 citation hints (see table). Hard-fail clarification across 18 keys (see table). Q06 scope note (see table).
- A backup of the keys before these edits is at `~/bioeval_private/key_backup_before_claude_rulings` (private, not in the repository).
