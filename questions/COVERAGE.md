# Question set coverage

Generated from the question files and `papers.csv`. Every bibliographic field
here is read out of the saved JATS XML of the paper, not from memory.

| Q | area | paper | licence | failure modes | Upwork task mirrored | underdet. | vs textbook |
|---|---|---|---|---|---|---|---|
| Q01 | molecular biology | Zheng 2026 | CC BY 4.0 | direction ambiguity; over-reading a blot | find the reasoning flaw; write an expert rationale | yes | yes |
| Q02 | molecular biology | Lin 2026 | CC BY 4.0 | over-reading a quantitative panel; scope drift; fabricated citation | find the reasoning flaw; verify citations | yes | no |
| Q03 | molecular biology | Shang 2025 | CC BY 4.0 | direction ambiguity; causal overclaim | write an expert rationale; grade a model answer | yes | no |
| Q04 | molecular biology | Gopinathan 2024 | CC BY 4.0 | over-reading a blot; causal overclaim | grade a model answer; write a prompt with rubric | yes | no |
| Q05 | epigenetics | Paldi 2026 | CC BY 4.0 | fabricated citation; causal overclaim | verify citations; write an expert rationale | yes | yes |
| Q06 | epigenetics | Policarpi 2024 | CC BY 4.0 | causal overclaim; ignoring compensation | write a prompt with rubric; write an expert rationale | yes | yes |
| Q07 | epigenetics | Shafiq 2024 | CC BY 4.0 | ignoring compensation; over-reading a negative result | write a prompt with rubric; find the reasoning flaw | yes | yes |
| Q08 | epigenetics | Malla 2024 | CC BY 4.0 | over-reading a blot; ignoring compensation | grade a model answer; write an expert rationale | yes | yes |
| Q09 | cell signalling | Rosen 2026 | CC BY 4.0 | scope drift; causal overclaim | write a prompt with rubric; grade a model answer | yes | yes |
| Q10 | cell signalling | Sonnen 2018 | CC BY-NC-ND 4.0 | fabricated citation; causal overclaim | verify citations; write an expert rationale | yes | yes |
| Q11 | cell signalling | Ma 2024 | CC BY-NC 4.0 | causal overclaim; scope drift; direction ambiguity | find the reasoning flaw; grade a model answer | yes | yes |
| Q12 | cell signalling | Li 2025 | CC BY-NC-ND 4.0 | causal overclaim; scope drift | find the reasoning flaw; grade a model answer | yes | no |
| Q13 | developmental biology | Li 2026 | CC BY-NC 4.0 | causal overclaim; direction ambiguity | write an expert rationale; write a prompt with rubric | yes | yes |
| Q14 | developmental biology | Bonnet 2026 | CC BY 4.0 | ignoring compensation; direction ambiguity | find the reasoning flaw; write an expert rationale | yes | yes |
| Q15 | developmental biology | Soussi 2024 | CC BY 4.0 | direction ambiguity; causal overclaim | find the reasoning flaw; grade a model answer | yes | no |
| Q16 | developmental biology | Bender 2025 | CC BY 4.0 | ignoring compensation; causal overclaim | write an expert rationale; grade a model answer | yes | yes |
| Q17 | immunology | Tran 2025 | CC BY 4.0 | scope drift; causal overclaim | write an expert rationale; write a prompt with rubric | yes | yes |
| Q18 | immunology | Mourits 2021 | CC BY-NC-ND 4.0 | over-reading a blot; causal overclaim | grade a model answer; find the reasoning flaw | yes | no |
| Q19 | immunology | Wright 2026 | CC BY-NC-ND 4.0 | scope drift; direction ambiguity | find the reasoning flaw; write an expert rationale | yes | no |
| Q20 | immunology | Stewart 2024 | CC BY-NC-ND 4.0 | causal overclaim; ignoring compensation | grade a model answer; write a prompt with rubric | yes | yes |

## Failure modes targeted

- causal overclaim: 14
- direction ambiguity: 7
- scope drift: 6
- ignoring compensation: 6
- over-reading a blot: 4
- fabricated citation: 3
- over-reading a quantitative panel: 1
- over-reading a negative result: 1

Every question also ends with a citation-accountability item (Part 6d), so the
hallucinated-citation rate is measurable across all 20, not only on the three
questions that set an explicit citation trap.

## Upwork task types mirrored

- write an expert rationale: 11
- grade a model answer: 10
- find the reasoning flaw: 9
- write a prompt with rubric: 7
- verify citations: 3

## Other coverage

- Areas: 4 questions each across molecular biology, epigenetics, cell signalling, developmental biology, immunology.
- All five reasoning modes (recall, deductive, inductive, abductive, critical appraisal) appear in every area.
- Questions with an underdetermined part: 20/20 (brief requires at least 5).
- Questions complicating a textbook default: 13/20 (brief requires at least 3).

## Copyright check

`python -I scripts/check_overlap.py 12` passes: no span of 12 or more consecutive
words is shared between any question file and any of the 24 saved full texts.
At a stricter 10-word threshold four spans remain, all of them unavoidable factual
content rather than expressive text: a reported half-life with its error, a list of
anatomical elements, and a list of gene names.

