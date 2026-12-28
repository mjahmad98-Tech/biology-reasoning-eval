# Citation check for the AI-drafted, owner-adopted answers

Checked 2026-12-29 against PubMed (title, authors, journal, year, volume, pages).
"Exists" means the reference matches a PubMed record. "Claim" says whether the
record's abstract supports what the answer cites it for. Only abstracts were
read, so a "not shown" is not a finding that the claim is wrong.

| answer | cited as | PubMed | exists | claim |
|---|---|---|---|---|
| Q02 | Coller & Wickens, Methods 2002 | 12054890, doi 10.1016/S1046-2023(02)00016-6 | yes | supported: 3'-UTR tethered-function assays |
| Q02 | Boland et al., Nat Struct Mol Biol 2013 | 24121232, doi 10.1038/nsmb.2681 | yes | supported: crystal structure of the human CNOT1-CNOT2-CNOT3 NOT module |
| Q05 | Duboule et al., Protocols.io 2018 | not indexed in PubMed | yes, in the source paper's own reference list (ref. 81, doi 10.1038/protex.2018.094, read from the saved JATS XML on 2026-12-29) | supported: it is the gastruloid-generation protocol the source paper cites |
| Q05 | Beccari et al., Nature 2018 | 30283134, doi 10.1038/s41586-018-0578-0 | yes | supported: gastruloids from mouse ESCs (first author Beccari, senior author Duboule) |
| Q05 | Yoshida et al., J Biol Chem 1990 | 2211619 | yes | supported: trichostatin A inhibits histone deacetylase |
| Q08 | Hahm et al., Nucleic Acids Res 2019 | 30357346, doi 10.1093/nar/gky975 | yes | supported: UHRF1 methylated by SET7, demethylation catalysed by LSD1 |
| Q10 | Aulehla et al., Nat Cell Biol 2008 | 18157121, doi 10.1038/ncb1679 | yes | **not shown**: the record is "A beta-catenin gradient links the clock and wavefront systems"; its abstract does not mention a LuVeLu/Lfng Notch reporter, which is what the answer cites it for |
| Q10 | Lauschke et al., Nature 2013 | 23254931, doi 10.1038/nature11804 | yes | supported: ex vivo monolayer presomitic mesoderm assay |
| Q10 | Oginuma et al., Development 2008 | 18579680, doi 10.1242/dev.019877 | yes | supported: FGF signalling positions Mesp2 |
| Q20 | Mosmann et al., J Immunol 1986 | 2419430 | yes | supported: Th1 and Th2 clone types |
| Q20 | Swain et al., J Immunol 1990 | 2147202 | yes | supported: IL-4 directs Th2-like effectors |

Result: 11 of 11 references exist. 10 match their description from the PubMed
abstract; the Protocols.io entry (Q05) matches the source paper's own reference
list. One (Q10, Aulehla) exists but its abstract does not support the specific
use. Hallucinated references found: none.

This does not check citations inside the answer text outside the "Sources used
beyond the data card" lines. The Part 6 citation answers are scored by the
deterministic Crossref and PubMed lookup in Stage 5, like any other output.
