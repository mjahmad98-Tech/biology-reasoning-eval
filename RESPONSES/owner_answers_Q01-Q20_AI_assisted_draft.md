# Owner-answer templates — Q01–Q20

**Document status: AI-assisted study draft, not an independently authored owner submission.** The question/data-card material supplied in this conversation was read and used. No answer key or reference answer was supplied or consulted. Because the template explicitly says “Do not use an AI model,” this document must not be represented as an unaided owner answer. Before using it as a personal submission, check every inference against the source paper and rewrite it in your own words.

**Date prepared:** 2026-12-29

**Interpretive rule used throughout:** Data-card observations are treated as given. Where the card does not distinguish competing mechanisms, the answer says so. Proposed follow-up experiments are hypotheses/tests, not claims about results already in the paper. “Beyond the data card” lists only external primary literature actually checked for this draft.

---

# Owner answer — Q01

**Question:** questions/Q01.md  
**Question file SHA-256 at draw:** 564163181b679669eecc8b5a065caa305596bcd92bda509df2dce09e12e15256  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

The intermediate-mobility II-I band could be (1) a genuine RPB1 molecule with a distinct, partial CTD phosphorylation pattern; (2) a heterogeneous or alternatively modified RPB1 species whose combined modifications give an intermediate apparent molecular mobility; or (3) a cross-reacting/co-migrating protein detected by one or more phospho-CTD antibodies rather than RPB1 itself. A fourth possibility is an RPB1 proteolytic or other post-translationally modified form whose mobility is not determined solely by CTD phosphorylation.

To distinguish these identities, first excise the II-I region after immunopurifying RPB1 and identify its peptides and CTD phosphosites by mass spectrometry. A true RPB1 phospho-form should yield RPB1 peptides and a reproducible CTD phosphosite pattern; a co-migrating non-RPB1 protein should yield a different dominant identity; an altered but non-phosphorylation RPB1 form should yield RPB1 peptides with an additional modification or truncation. A second useful test is phosphatase treatment followed by immunoblotting: a phosphorylation-dependent mobility species should collapse or shift toward a less phosphorylated form, whereas a non-phosphorylation mobility difference may remain. A C-terminal and N-terminal RPB1 antibody would also test whether the band contains intact RPB1 or a fragment.

From these panels alone I would not write the broad claim that CTDP1 sets the overall level of Pol II phosphorylation. I would write: **“CTDP1 catalytic status affects the distribution and chromatin association of antibody-detected RPB1 CTD phospho-species, including an intermediate-mobility species that preferentially associates with phosphatase-dead CTDP1.”**

## Part 2 — Read the data

**(a)** Panel 1 supports accumulation of a nucleoplasmic intermediate-mobility species bearing detectable pTyr1, pSer5 and pSer7 epitopes when phosphatase-dead CTDP1 is present. It does not establish a global rise in phosphorylation or identify the complete phosphorylation stoichiometry of RPB1. Panel 2 shows lower chromatin-associated total RPB1 and lower chromatin ChIP signal for each phospho-specific RPB1 class in the mutant. It therefore supports reduced chromatin occupancy of those measured species, not a direction of phosphorylation per RPB1 molecule. Both observations can be true if a phosphorylated species accumulates in the nucleoplasm while total Pol II and all measured phospho-species decline on chromatin. The relevant denominator would be phospho-RPB1 signal relative to total RPB1 at matched loci, with calibrated occupancy.

**(b)** Total-RPB1 ChIP-seq in Panel 2 bears on whether the phospho-ChIP decrease simply reflects less Pol II on chromatin, but it does not provide a protein-abundance measurement for the whole cell or calibrate antibody capture. Panel 1's immunoblots show mobility and epitope detection in fractions, but not quantitative antibody affinity or total cellular RPB1. Panel 5 independently supports a reduction in the detergent-resistant/chromatin-retained GFP-RPB1 pool. The data card still does not establish whether total cellular RPB1 abundance changes in a way that explains all ChIP signal changes, nor does it rule out condition-dependent changes in phospho-antibody accessibility/capture.

**(c)** A careless claim would be: “CTDP1 loss increases Pol II phosphorylation genome-wide.” It fails because the increased II-I band is nucleoplasmic and not chemically defined, while the chromatin-bound total and phospho-RPB1 ChIP signals all decrease; no per-RPB1 phosphorylation ratio or absolute phosphosite stoichiometry is provided.

## Part 3 — Alternative explanations

1. **II-I is an RPB1 species with a distinct CTD phosphorylation pattern that accumulates when catalysis is lost.** Prediction: mass spectrometry of the isolated band identifies RPB1 and a reproducible combination of pTyr1/pSer5/pSer7 with relatively little pSer2/pThr4. This fits the phospho-antibody pattern in Panel 1.
2. **The mutant acts as a substrate trap or dominant-negative binder.** The inactive enzyme may retain substrate binding and sequester an RPB1 intermediate, explaining the stronger mutant co-IP recovery in Panel 3. Prediction: disrupting the CTDP1–RPB1 interaction should reduce II-I accumulation even when catalytic activity remains absent.
3. **II-I is a different phosphoprotein cross-reacting with the CTD antibodies.** Prediction: the excised band lacks RPB1 peptides and is identified as another protein; RPB1 immunoprecipitation followed by the same blot would not recover it.
4. **II-I is RPB1 modified by something other than the measured CTD phosphorylation, or is a proteolytic fragment.** Prediction: mass spectrometry detects the extra modification or missing RPB1 sequence, and phosphatase treatment alone does not fully remove the mobility shift.
5. **The mutant changes RPB1 compartmentalisation or stability without making a new phospho-state.** Prediction: quantitative fractionation and pulse-chase show altered nucleoplasmic retention or turnover, rather than a new CTD phosphosite pattern.

**Ranking:** (1) substrate-trapped RPB1 intermediate — best supported by the stronger mutant co-IP and inducible rise/fall of II-I; (2) distinct phosphorylated RPB1 state — consistent with selective phospho-antibody detection but not chemically identified; (3) altered RPB1 modification/processing — possible but not directly tested; (4) compartmentalisation/stability effect — compatible with the fractionation and total-Pol-II changes but less specific; (5) unrelated cross-reacting protein — possible until identity is proven, although the parallel CTD-antibody pattern makes it less attractive. The first two are not separable from these five panels. The decisive missing measurement is phosphosite-resolved mass spectrometry on the isolated II-I band, together with an RPB1 identity check.

## Part 4 — Troubleshooting and controls

**(a)** Failure of the anti-pSer2 antibody to detect II-I does not itself prove that Ser2 is unphosphorylated. The antibody could have low sensitivity in that gel/fraction, the epitope could be masked by neighbouring modifications, transfer or exposure could be inadequate, or the antibody may not recognise the relevant CTD context. A positive control containing known pSer2-RPB1 processed on the same gel and a peptide/competition or phosphatase control would establish that the antibody works under those conditions. Mass spectrometry would provide an antibody-independent check.

**(b)** The mutant should be quantified against residual endogenous CTDP1 in the same cells, using an antibody that distinguishes the two forms if necessary, and the amount of mutant should be shown to be near physiological rather than grossly overexpressed. Endogenous depletion should also be measured. None of the five panels, as described, provides the required quantitative mutant:endogenous comparison.

**(c)** A two-sided unpaired t-test with P < 0.01 indicates that the observed group difference is unlikely under the test's null model and assumptions, but with n unstated the reader cannot assess degrees of freedom, power, robustness or the true biological replication. I would request the number of independent experiments, the definition of n, per-experiment data points, exact P values, and a plot that treats each independent experiment as the unit rather than technical/cell-level observations.

**(d)** Detergent extraction can vary with nuclear permeability, chromatin accessibility, cell-cycle state, extraction time or detergent sensitivity. A treatment-dependent change in extractability could change retained GFP-RPB1 signal without an equal change in Pol II occupancy on DNA. An orthogonal chromatin-association assay, with controlled extraction and a direct DNA/chromatin fraction measurement, is needed.

**(e)** A dominant-negative mutant may bind RPB1 or partner proteins and obstruct endogenous CTDP1 or another factor. Then Panel 2 would describe the effect of mutant expression, not simply the effect of losing CTDP1 phosphatase activity. Compensatory phosphatase activity or altered kinase activity elsewhere could change the phosphorylation balance, but no panel measures these activities; compensation is therefore invisible in this data card.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** the phosphatase-dead CTDP1 behaves partly as a substrate trap, stabilising an RPB1 intermediate that has a distinct CTD phosphorylation pattern.

**(a)** The isolated II-I band should contain RPB1 peptides and show a reproducible CTD phosphosite pattern that is enriched in mutant-expressing cells relative to matched wild-type-CTDP1 cells. The comparison should be made after immunopurifying RPB1 and analysing the relevant mobility fraction by targeted or middle-down mass spectrometry.

**(b)** Panels 1, 3 and 4 support the generalisation that changing CTDP1 catalytic status changes the abundance of the II-I species and its association with CTDP1 in these engineered cell systems. This does not establish that II-I is the only relevant Pol II state, that phosphorylation globally rises or falls, or that the same relationship controls transcriptional outcomes, which are outside the supplied scope.

**(c)** Overturn the substrate-trap explanation by showing that II-I is not RPB1, or that it does not bind mutant CTDP1 specifically. For example, if the isolated band yields no RPB1 peptides and immunoprecipitated RPB1 does not contain the band, the substrate-trapped-RPB1 interpretation is directly refuted. Merely failing to detect a weak interaction would be less decisive unless assay sensitivity and positive controls were adequate.

## Part 6 — Transfer and limits

**(a)** The two human-cell Co-IP panels can support the possibility that CTDP1–RPB1 association is not unique to mESCs. They do not establish that the II-I band, its distribution among compartments, or the chromatin-occupancy phenotype is identical in human cells, because those measurements were made in mESCs.

**(b)** I would expect a different result in a differentiated cell type with a substantially different CTD kinase/phosphatase balance or transcriptional programme, such as a highly specialised neuronal cell. RPB1 CTD phosphorylation is context-dependent, so the same CTDP1 perturbation need not produce the same distribution of Pol II states.

**(c)** **Confidence: 60/100** that substrate trapping of an RPB1 intermediate is the explanation favoured by the source paper. The stronger mutant co-IP supports it, but the band has not been chemically identified in the data card.

**(d)** Sources beyond the data card: none.

---

# Owner answer — Q02

**Question:** questions/Q02.md  
**Question file SHA-256 at draw:** 02fab77f8a379e9add8d771f477d3bea463faf93cd65308294189aa1803b9fe1  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** “SHFL destabilises an mRNA” could refer to at least three separable events: (1) SHFL recruits or activates a deadenylation/decapping and exonuclease pathway, accelerating transcript destruction; (2) SHFL changes transcript processing, export or localisation so less mature reporter RNA is available; or (3) SHFL reduces translation and the resulting change in ribosome occupancy or RNA-protein composition secondarily changes RNA stability. Panel 1 measures decay after transcriptional shutoff; Panels 2 and 3 address CNOT3 association and CNOT3 dependence; Panel 4 separates protein-output suppression from the CNOT3-dependent RNA effect. None of the panels directly measures deadenylation, decapping, RNA localisation or processing, so those individual molecular steps remain unresolved.

**(b)** The actinomycin-D decay assay measures the disappearance of an existing transcript pool after new transcription is blocked. It is blind to changes in transcription rate before the block and can be affected by drug-induced stress and the fitted decay model. Steady-state RT-qPCR measures the balance of RNA synthesis and removal at the sampling time; it cannot distinguish increased transcription from slower decay, or decreased transcription from faster decay.

**(c)** The narrow claim is: **artificially tethering SHFL to this reporter's 3′ UTR lowers reporter protein output and is associated with a modest fitted change in transcript decay, while CNOT3 is required for much of the CNOT3-sensitive decay effect.** Tethering forces SHFL onto the RNA and therefore does not establish that native SHFL recognises or is recruited to endogenous targets in the same way.

## Part 2 — Read the data

**(a)** No. The control half-life is reported only as “more than 6 h,” while the tethered estimate is 6.1 ± 1.8 h. The one-SD interval around the tethered estimate is approximately 4.3–7.9 h and overlaps values greater than 6 h. A control half-life above 6 h is not a point estimate of 6 h, so the reported values do not establish a shorter half-life in the tethered condition. The uncertainty is too large and the control is censored by the 6 h observation window.

**(b)** Testing only the final time point discards the shape and rate information in the intervening decay curve. It risks missing differences in early or late kinetics, and it does not directly compare fitted decay constants or test whether a one-phase exponential model is appropriate. A time-course model comparing the full curves, with biological replicate as the unit and confidence intervals for the estimated rates, would be better.

**(c)** Panel 4 supports a separation between SHFL's effect on protein output and its CNOT3-dependent effect on reporter RNA abundance/decay: in CNOT3-null cells, SHFL still suppresses protein output, while the transcript reduction is attenuated and rescued by CNOT3. The claim assumes that the protein assay has sufficient dynamic range and sensitivity to detect a biologically meaningful reduction in the CNOT3-null setting. A ceiling/floor effect could otherwise make a real difference invisible.

**(d)** Higher steady-state endogenous transcript abundance can coexist with a protein described as promoting decay if SHFL also increases transcription strongly enough to outweigh the increased decay. Alternatively, the effect could be indirect: SHFL may induce signalling or transcriptional programmes that raise these transcripts, while CNOT3 controls a separate RNA-destabilising component. A third possibility is that SHFL affects different transcripts differently. The data card lacks transcription-rate and half-life measurements for these endogenous genes, so it cannot choose between the readings.

**(e)** A careless claim would be: “SHFL directly binds and destabilises the endogenous inflammatory transcripts.” Panel 2 demonstrates association with CNOT3 and a recombinant interaction with a NOT module, not direct SHFL binding to those endogenous RNAs; Panel 5 measures steady-state RNA, not its decay rate.

## Part 3 — Alternative explanations

1. **CNOT3-dependent indirect transcriptional response.** SHFL changes an upstream regulator or signalling pathway, and CNOT3 is required for the downstream transcript response. Prediction: nascent RNA synthesis changes before or independently of decay, and the response tracks the upstream regulator.
2. **Direct CNOT3-dependent decay of the endogenous RNAs, masked by increased transcription.** Prediction: metabolic RNA labelling or transcriptional shutoff shows faster decay with SHFL in wild type, while nascent transcription rises enough to increase the steady-state pool.
3. **Knockout-line adaptation or slow-growth state.** The CNOT3 knockout proliferates more slowly, potentially changing metabolism, transcription, RNA turnover or cell-cycle composition. Prediction: an acute CNOT3 depletion produces a different result from the adapted knockout, and the phenotype correlates with growth state.
4. **A change in cell-state or population composition.** SHFL expression or CNOT3 loss changes the fraction of cells in transcriptionally distinct states. Prediction: single-cell RNA measurements reveal shifts in state proportions rather than uniform per-cell transcript regulation.
5. **CNOT3-independent direct SHFL effects plus an indirect CNOT3-dependent branch.** Prediction: subsets of transcripts remain responsive in CNOT3-null cells, while only the inflammatory/immediate-early group is rescued by CNOT3.

**Ranking:** (1) indirect or mixed transcription-plus-decay model — most consistent with increased steady-state RNA despite an RNA-decay role; (2) knockout adaptation/growth-state effect — plausible because slower proliferation is explicitly reported; (3) population-composition change — possible but not measured; (4) a purely direct decay model — incomplete because it does not by itself explain increased steady-state levels. The first two remain difficult to separate. The missing basal RNA levels in knockout cells without SHFL should be measured first, because without them the change cannot be cleanly assigned to the SHFL response. A nascent-transcription measurement (4sU/SLAM-seq or PRO-seq) would then separate synthesis from decay.

## Part 4 — Troubleshooting and controls

**(a)** CNOT3 re-expression rules out the simplest explanation that the phenotype is merely an irreversible consequence of the knockout manipulation or an unrelated clone-specific lesion. It does not rule out adaptation that can be reversed by CNOT3 re-expression, supraphysiological rescue effects, or off-target changes that happen to be compensated by the rescue construct.

**(b)** Slower proliferation can alter RNA half-life estimates through (1) reduced dilution of RNA through cell division, which can make transcripts appear more persistent in a population-level measurement, and (2) altered metabolic/cell-cycle state that changes transcriptional stress responses, RNA-binding proteins or decay machinery independently of CNOT3's specific function. Actinomycin D itself can interact with these state differences.

**(c)** RNase treatment removes RNA-mediated bridges that could bring SHFL and CNOT3 into the same pull-down. It does not remove an indirect protein-protein association mediated by a third protein or a larger stable complex.

**(d)** Recombinant fragments reduce complexity and make a direct biochemical interaction easier to test, because no other cellular proteins are required. But fragments may expose non-native surfaces or omit domains that regulate the interaction in full-length proteins. The result supports direct binding between the tested fragments, not necessarily the same affinity, stoichiometry or interface in full-length proteins in cells.

**(e)** GAPDH can change with metabolic state, proliferation, stress or differentiation. If SHFL expression or CNOT3 knockout changes glycolytic activity or GAPDH transcription, normalising to it can create or conceal apparent changes in the reporter transcript.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** the endogenous transcript phenotype is mixed: CNOT3-dependent RNA turnover is present, but transcriptional or cell-state effects determine the steady-state direction.

**(a)** Nascent RNA synthesis for the Panel 5 inflammatory/immediate-early genes should be higher in SHFL-expressing wild-type cells than in matched control-expressing wild-type cells, and this induction should be reduced in CNOT3-knockout cells if the proposed transcriptional branch is CNOT3-dependent. This prediction is not tested by the card.

**(b)** The three-arm wild-type/knockout/rescue design supports a role for CNOT3 in the SHFL-associated transcript-decay and endogenous transcript-response phenotypes: loss of CNOT3 attenuates them and re-expression restores them. It does not extend to the protein-output effect in Panel 4, which remains strong without CNOT3.

**(c)** Overturn the mixed transcription-plus-decay explanation by showing, using nascent-RNA labelling and independent decay measurements, that the endogenous transcript response is fully explained by a uniform change in degradation with no change in synthesis, and that this is restored by CNOT3 rescue. That result would make an additional transcriptional branch unnecessary.

## Part 6 — Transfer and limits

**(a)** HEK293T cells are transformed and have atypical growth and signalling states; those properties can strongly affect basal inflammatory/immediate-early transcription and RNA turnover. Therefore the endogenous transcript response in this line should not be generalised to primary immune cells without replication there.

**(b)** A broadly similar tethered-decay effect might be expected in another human cell line with intact CNOT3/NOT-complex function and comparable RNA-decay machinery. It may not transfer to a primary cell type in which SHFL is not expressed, the relevant RNA-binding cofactors differ, or the reporter's tethering context is unlike native target recognition.

**(c)** **Confidence: 20/100** that tethered SHFL demonstrably accelerates reporter decay on the evidence as reported. The control half-life is censored by the observation window and overlaps the uncertainty around the tethered estimate; the final-time-point-only test does not establish a rate difference.

**(d)** Sources beyond the data card: none. I cannot confidently name a specific foundational MS2-tethering paper from memory, so I would not invent one. The NOT-module fragments are described in the data card; no external primary paper was needed for the interpretation.

---

# Owner answer — Q03

**Question:** questions/Q03.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** Increased γH2AX can indicate repair-associated double-strand breaks, replication stress/stalled or collapsed replication forks, or widespread DNA fragmentation during apoptosis. It can also accompany other forms of chromatin stress. Panel 3 shows more γH2AX and PARP1 foci at stage 36; Panel 4 establishes increased apoptosis at stage 37, but the one-stage separation does not prove that the earlier foci are upstream of death. Panel 2 validates that the S9.6 signal is sensitive to RNase H and therefore consistent with DNA–RNA hybrids; it does not prove those hybrids cause the damage.

**(b)** S9.6 recognises DNA–RNA hybrids and can also show reactivity with double-stranded RNA under some conditions. RNase III/T1 resistance and loss after RNase H treatment support the interpretation that the nuclear signal is predominantly DNA–RNA hybrid-dependent. Without those controls, an S9.6 intensity increase could be due to RNA species other than R-loops.

**(c)** Narrow claim: **loss of TATDN2 in medaka embryos is associated with increased DNA–RNA-hybrid signal and DNA-damage-associated foci in PGCs at stage 36, followed by increased apoptotic readouts and depletion of PGCs at later stages.** Calling TATDN2 “required for DNA repair” additionally assumes the detected hybrids are causal lesions, the damage foci represent repair-associated damage rather than apoptosis-associated fragmentation, the events are ordered as proposed, and loss of PGCs is caused by damage rather than an independent survival or specification defect.

## Part 2 — Read the data

**(a)** Measuring R-loops and damage at stage 36, then apoptosis at stage 37, is consistent with R-loop/damage signals appearing before the stage at which apoptosis is clearly detected. It provides modest temporal support, not proof of order. Apoptosis may already have started in a subset at stage 36 below the assay's detection threshold, and different embryos/cells are sampled at the two stages.

**(b)** Apoptosis generates extensive DNA fragmentation and can itself produce γH2AX and PARP1 signals. Thus Panel 3 is ambiguous: it could indicate upstream DNA damage or a consequence of cells entering apoptosis. Panel 1 shows that PGC number begins to fall after the stage at which foci are measured, which narrows the sequence but does not exclude early apoptotic commitment before visible cell loss.

**(c)** The unchanged neighbouring somatic cells argue against a uniform embryo-wide staining artefact or a systemic effect that acts equally on all cells. They do not exclude a PGC-specific developmental state, a local gonadal niche signal, or differences in the cell-cycle composition of PGCs.

**(d)** A careless claim would be: “R-loops cause DNA damage, which causes apoptosis and explains the loss of PGCs.” The panels are temporally compatible with that chain but do not perturb any intermediate or establish causal order.

## Part 3 — Alternative explanations

1. **Proposed chain: TATDN2 loss → R-loop accumulation → DNA damage → apoptosis → PGC depletion.** Prediction: R-loop elevation should precede γH2AX/PARP1 and remain detectable when apoptosis is blocked.
2. **DNA damage/replication stress occurs first and R-loops accumulate secondarily.** Prediction: an earlier time point should show damage or replication-stress markers before the R-loop increase; interventions reducing replication stress should reduce both later readouts.
3. **Early apoptosis produces both the R-loop-associated signal and damage foci.** Prediction: blocking caspase-dependent apoptosis should reduce or remove the stage-36 S9.6, γH2AX and PARP1 increases.
4. **PGC loss is driven by a separate survival/specification defect, with R-loops and damage as secondary consequences.** Prediction: restoring the relevant survival signal or preventing cell loss should preserve PGCs even if R-loop signal remains.
5. **Altered PGC proliferation or maturation creates replication stress and changes marker intensity.** Prediction: cell-cycle and replication-fork measurements differ before the PGC count falls.

**Ranking:** (1) the proposed R-loop/damage pathway — fits the hybrid-specific signal and later death but remains unproven; (2) early apoptosis/secondary signal — plausible because apoptosis itself produces DNA fragmentation and the foci are not specific; (3) replication-stress-first — biologically plausible but not measured; (4) independent survival defect — remains possible because no survival pathway is measured; (5) cell-cycle/maturation shift — possible but no cell-cycle readout is supplied. The top two cannot be separated with the card. The most informative experiment would combine a stage-resolved earlier time course of R-loop and damage readouts with an apoptosis-blocking intervention. Persistence of R-loop elevation before cell death and despite apoptosis blockade supports an upstream R-loop event; disappearance of the signal when apoptosis is blocked supports a secondary interpretation.

## Part 4 — Troubleshooting and controls

**(a)** Reduced transcript supports RNA depletion, not necessarily absence of protein. A truncated product might retain RNA/DNA binding or nuclease-independent protein-interaction/scaffolding activity. An antibody against the protein, or targeted proteomics in PGCs, is needed to establish whether full-length or truncated protein remains.

**(b)** Two independent alleles with the same PGC phenotype reduce the likelihood that one allele's unique off-target mutation or local insertion event explains the shared result. They do not remove shared CRISPR-associated off-target effects, common-background modifiers, or the possibility that each allele produces a different residual/truncated product with a shared downstream consequence.

**(c)** Unchanged gonadal somatic progenitor markers argue that the gonadal somatic compartment is not globally lost or grossly mis-specified. They do not exclude altered niche function, cell-surface ligand production, extracellular matrix or local trophic support that could selectively affect PGC survival.

**(d)** The independent experiment/embryo is the biological replicate; nuclei from one embryo are nested observations, not independent biological replicates. With three experiments, significance suggests a reproducible difference across the reported experiments, but the number of nuclei, per-experiment variability and robustness cannot be judged from the card. The authors should report embryos per genotype, nuclei per embryo and embryo-level statistics or a hierarchical model.

**(e)** Test maternal contribution by using mothers with reduced or absent maternal TATDN2 contribution, or by directly measuring maternal transcript/protein decay in early embryos. If early PGC counts are still normal when maternal TATDN2 is absent, the maternal-transcript explanation would be weakened or contradicted.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** TATDN2 loss causes an early PGC-specific R-loop increase that contributes to DNA damage and later apoptosis.

**(a)** At a stage earlier than 36, mutant PGCs should already show higher RNase-H-sensitive S9.6 signal than wild-type PGCs, while apoptotic markers remain at baseline. This would establish that the hybrid signal precedes detectable death.

**(b)** Convergence of the hybrid, damage-associated and apoptosis markers supports the generalisation that TATDN2 loss produces a PGC-specific cellular stress/death phenotype. It is weaker evidence for an ordered pathway because γH2AX and PARP1 can rise during apoptosis and the markers were not causally perturbed.

**(c)** The explanation would be overturned if apoptosis blockade abolished the stage-36 hybrid and damage signals while leaving the TATDN2 mutation in place. That result would indicate that the apparent R-loop/damage signals are mainly downstream of apoptotic commitment rather than its cause.

## Part 6 — Transfer and limits

**(a)** Medaka PGC specification depends on maternally inherited determinants, whereas mouse PGC specification is induced by signalling. The explanation for normal early medaka PGC counts — persistent maternal TATDN2 transcript — should therefore not be transferred directly to mouse PGC development.

**(b)** A non-dividing cell type such as a mature neuron could accumulate R-loops after loss of a related processing activity without undergoing the replication-associated stress that would trigger cell death in rapidly dividing PGCs. This is a plausible expectation, not a result shown by the card.

**(c)** **Confidence: 45/100** that R-loop accumulation precedes commitment to death. It is measured at an earlier developmental stage than the overt apoptosis readout, but there is no earlier R-loop time point or apoptosis-blocking experiment.

**(d)** Sources beyond the data card: none.

---

# Owner answer — Q04

**Question:** questions/Q04.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** “CFDP1 maintains heterochromatin” can mean at least three distinct things: (1) it promotes a less accessible nucleosome organisation, tested by MNase digestion in Panel 1; (2) it maintains the abundance or chromatin partitioning of heterochromatin components such as HP1α, H3K9me3 and H2A.Z, tested by Panel 2; and (3) it stabilises HP1α residence or binding dynamics at pericentric heterochromatin, tested by FRAP in Panel 3. These could be uncoupled: normal abundance does not guarantee binding, and slower MNase digestion does not necessarily mean longer HP1 residence.

**(b)** MNase digestion measures how readily chromatin DNA is cut by a nuclease under the chosen digestion and preparation conditions. FRAP measures recovery of fluorescent HP1α after local photobleaching, reflecting exchange kinetics and the mobile fraction at the imaged site. They could disagree if nucleosome spacing/accessibility changes while HP1α binding kinetics are unchanged, or if HP1α residence changes without a large bulk change in nucleosome protection.

**(c)** Narrow claim: **CFDP1 perturbation is associated with changes in MNase susceptibility, chromatin-fraction abundance of heterochromatin proteins, HP1α exchange kinetics, S-phase distribution and chromosome-segregation phenotypes in cultured mouse fibroblasts.** A claim that the chromatin changes cause the mitotic defects assumes the chromatin readouts reflect relevant pericentric changes, those changes precede and produce the cell-cycle shift, and the S-phase shift or mitotic phenotype is not a parallel direct consequence of CFDP1 loss.

## Part 2 — Read the data

**(a)** Opposite effects after knockdown and overexpression are consistent with CFDP1 dosage influencing chromatin-associated protein abundance. Two points, one below and one above normal, do not establish a monotonic dose-response, define a threshold, exclude nonlinearity or show that the effects scale proportionally. A graded titration with several measured CFDP1 levels and quantified protein readouts is needed.

**(b)** A lower chromatin-fraction band could mean less total cellular protein, or normal total protein with less partitioning/association into the recovered chromatin fraction. Whole-cell and matched chromatin-fraction measurements, normalised to total DNA or a validated chromatin loading measure, would distinguish abundance from chromatin association. A whole-cell loading control alone would not normalise chromatin recovery.

**(c)** A shorter FRAP half-time with only a small increase in mobile fraction suggests faster exchange/shorter residence for the HP1α population, rather than wholesale release of most HP1α from the site. It argues against a simple model in which the entire bound fraction becomes freely mobile, although FRAP alone cannot identify the molecular interaction responsible.

**(d)** Neither Panel 4 nor Panel 5 establishes an upstream relationship. Increased mid-late-S representation and mitotic defects coexist, but the card does not show that S-phase delay causes the spindle/segregation errors or vice versa. The honest statement is that CFDP1 depletion is associated with both phenotypes.

**(e)** A careless claim would be: “CFDP1 dosage controls chromosome segregation by directly controlling heterochromatin compaction.” The crude fraction blots lack a stated loading control and the experiments do not rescue the heterochromatin state independently of CFDP1.

## Part 3 — Alternative explanations

1. **Heterochromatin disruption produces the mitotic defect.** Loss of HP1α/H3K9me3 or altered pericentric organisation impairs chromosome congression, cohesion or kinetochore function. Prediction: restoring the relevant pericentric heterochromatin feature without restoring CFDP1 improves segregation.
2. **The mid-late-S delay is the proximate cause.** Replication stress or incomplete replication carries into mitosis and produces bridges, lagging chromosomes and abnormal spindles. Prediction: a selective rescue of S-phase progression rescues mitosis even if heterochromatin readouts remain abnormal.
3. **CFDP1 has a separate mitotic function.** A direct role in spindle assembly or chromosome segregation could produce the defects independently of the heterochromatin changes. Prediction: acute CFDP1 depletion restricted to mitosis disrupts segregation without first changing the measured chromatin state.
4. **The chromatin and mitotic phenotypes are parallel consequences of CFDP1 loss.** Prediction: restoring chromatin components does not rescue mitosis, and restoring mitotic function does not correct MNase/FRAP readouts.
5. **Perturbation-related stress or cell-cycle composition produces secondary changes.** Prediction: matched cell-cycle populations or independent perturbations fail to reproduce one or more phenotypes.

**Ranking:** (1) an S-phase/replication-stress contribution — the mid-late-S shift is an explicit intermediate and can plausibly cause bridges; (2) heterochromatin-mediated mitotic disruption — the chromatin changes are coherent but causality is untested; (3) parallel direct mitotic function — remains plausible because both knockdown and inducible knockout show segregation defects; (4) generic perturbation stress — weakened by the independent knockout confirmation but not eliminated. The top two cannot be separated by this card. Acute, cell-cycle-window-specific CFDP1 depletion or rescue, combined with replication-stress and mitotic readouts, is needed.

## Part 4 — Troubleshooting and controls

**(a)** I would require total histone H3 or DNA amount measured in the same chromatin fraction, alongside a quantitative stain/total-protein loading assessment. A whole-cell loading control does not establish that equal amounts of chromatin were extracted or loaded, particularly when the perturbation may alter chromatin composition or extractability.

**(b)** The inducible knockout reduces the likelihood that the segregation phenotype is specific to the siRNA sequence. It does not remove shared downstream adaptation, tamoxifen/Cre effects, or secondary changes arising over the 72-hour depletion period. Both perturbations act over days, so neither isolates an immediate mitotic requirement.

**(c)** A 60% knockdown leaves about 40% of CFDP1 protein, so a negative result elsewhere could be a false negative because residual protein is sufficient. The positive changes in Panels 1–3 show that partial depletion is sufficient to perturb the measured chromatin properties, but they do not establish the phenotype of a complete null or a linear dose relationship.

**(d)** Quantify the full MNase digestion series by densitometry of mono-, di-, tri- and higher-order nucleosome bands, normalised to total DNA loaded, and fit digestion curves across enzyme concentrations and biological replicates. A change in nuclease activity, sample preparation, DNA sequence composition or cell-cycle composition could alter the ladder without a genuine change in chromatin structure.

**(e)** EdU uptake, nucleotide availability, replication-fork speed or altered S-phase labelling intensity could shift cells between bins without a change in the actual timing of replication. DNA-content and pulse-chase measurements would help distinguish altered EdU incorporation from true phase duration.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** CFDP1-dependent heterochromatin organisation contributes to accurate mitosis, potentially with the mid-late-S delay as an additional mediator.

**(a)** Restoring HP1α/H3K9me3 organisation specifically at pericentric heterochromatin in CFDP1-knockdown cells, while leaving CFDP1 low, should reduce the frequency of lagging chromosomes, anaphase bridges and multipolar spindles relative to knockdown cells receiving a control construct.

**(b)** The bidirectional movement of MNase sensitivity, chromatin-fraction protein abundance and FRAP kinetics supports a relationship between CFDP1 abundance and several aspects of heterochromatin organisation. The three readouts are not fully independent: all relate to the same broad chromatin property and could respond to a single underlying preparation or cell-state change. Thus, their agreement is weaker than three unrelated mechanistic outcomes agreeing.

**(c)** Reconstitute a pericentric heterochromatin feature independently of CFDP1. If HP1α/H3K9me3 restoration rescues chromosome segregation, that supports the proposed chromatin-to-mitosis chain. If the chromatin feature is restored but mitotic defects persist, the chain is weakened and a parallel or S-phase-mediated mechanism becomes more likely.

## Part 6 — Transfer and limits

**(a)** Mouse pericentric heterochromatin is rich in major satellite repeats and has species-specific sequence and organisation. Human pericentromeres are organised around different satellite families and repeat architectures, so the general principle that CFDP1 affects heterochromatin may transfer, but the exact repeat-associated mechanisms and mitotic consequences should not be assumed to.

**(b)** A post-mitotic cell such as a mature neuron could show altered chromatin organisation after CFDP1 loss without displaying a spindle phenotype, because it does not undergo mitosis.

**(c)** **Confidence: 40/100** that the spindle defects are caused by the chromatin changes rather than a parallel CFDP1 effect. The proposed chain is plausible but neither temporal ordering nor chromatin-specific rescue is provided.

**(d)** Sources beyond the data card: none.

---

# Owner answer — Q05

**Question:** questions/Q05.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** Yoshida et al., *Journal of Biological Chemistry* (1990), for the HDAC-inhibitory activity of trichostatin A; gastruloid references noted in Part 6(d).  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** A transient perturbation can leave (1) a persistent chromatin mark at the affected gene, inherited through cell divisions; (2) another stable carrier, such as a transcription-factor feedback circuit, DNA methylation, chromatin architecture or a non-histone protein modification; or (3) a changed population composition, in which the proportions of pre-existing cell states or lineages change and make the bulk average persist. Panel 1 tests persistence of measured histone marks/accessibility; Panels 2–3 compare those marks with persistent expression; Panel 4 follows expression over time and confirms cell division; Panel 5 tests a later fate consequence in gastruloids. None of the supplied panels directly identifies a heritable carrier.

**(b)** HDAC inhibition can increase acetylation of non-histone proteins, including transcription factors and other regulators, and can alter protein stability, interactions and signalling. Panel 4 reports that the authors found no link between non-histone HDAC targets and sustained expression changes, but the data card does not describe the breadth or sensitivity of those tests. It is therefore an incomplete exclusion, not proof that non-histone targets play no role.

**(c)** Narrow claim: **a transient TSA pulse produces expression changes that are not completely reversed after washout and cell division, and the pulse also alters later gastruloid marker domains.** “Epigenetic memory” is a plausible interpretation, but is not fully earned by these panels alone because the residual expression changes do not strongly coincide with the measured persistent histone-mark changes and no causal carrier is identified.

## Part 2 — Read the data

**(a)** At 24 hours, most measured histone changes and accessibility changes have returned to baseline, while 164 genes remain differentially expressed. The loci with residual H3K9ac enrichment do not strongly overlap the transcription-start sites of the residual genes. Thus, the measured persistent mark does not map cleanly onto the measured persistent expression, which challenges the simple model that a mark persists at each affected promoter and directly carries the memory.

**(b)** The increasing number of differentially expressed genes from 24 to 96 hours could indicate delayed propagation or amplification of a transiently initiated memory. Alternatively, it could reflect progressive adaptation, stress, selection or drift after treatment rather than a stored memory of the initial pulse. Panel 4's division tracing shows that cells divided, which supports the possibility of heritability, but does not discriminate these explanations.

**(c)** Before interpreting 164 as a meaningful residual signal, I would need the total number of genes tested, replicate number and dispersion, the adjusted-P-value procedure, effect-size distribution, independent replication and whether the same genes recur over time. An adjusted P-value threshold is designed to control false discoveries, but the number alone is not evidence of a coherent biological programme; the direction and reproducibility of the residual effects matter.

**(d)** The biological replicate is an independent gastruloid-generation/differentiation batch or independently initiated culture, not each gastruloid if many are generated in one batch. The analysis should use independent batches as n, with gastruloids nested within batch or summarised per batch. A hierarchical model or batch-level comparison would yield fewer effective degrees of freedom and likely wider uncertainty than treating every gastruloid as an independent replicate.

**(e)** A careless claim would be: “The four-hour TSA pulse creates a stable, cell-intrinsic epigenetic memory that directly changes later gastruloid fate.” The card shows altered marker areas after the pulse, but does not show the responsible carrier or exclude altered cell composition, growth or morphogenesis.

## Part 3 — Alternative explanations

1. **Persistent but unmeasured chromatin state.** A mark other than the measured acetylation marks, or a spatial/structural chromatin feature, persists through division and sustains transcription. Prediction: a different chromatin feature remains at relevant loci and tracks residual gene expression at single-cell resolution.
2. **Stable transcription-factor or signalling feedback.** TSA transiently changes expression of a regulator that remains active and maintains downstream transcription without a persistent mark at each target promoter. Prediction: the regulator remains elevated/active and acute inhibition of it during recovery erases the residual expression phenotype.
3. **Population composition or lineage selection.** The pulse changes survival, proliferation or differentiation of subpopulations; bulk RNA-seq then shows a growing difference as these populations expand. Prediction: single-cell profiles show altered cell-state proportions, while matched purified cell states have much smaller expression differences.
4. **No heritable carrier: delayed physiological recovery or accumulating stress.** Residual expression changes emerge from long-lived protein/metabolic consequences or a delayed stress response. Prediction: the changes do not track clonal lineage and disappear when the altered physiology is normalised.
5. **Non-histone protein modification.** Acetylation of a transcription factor or chromatin-associated protein persists after global acetylation returns to normal. Prediction: the specific protein modification persists and its targeted removal abolishes the residual gene-expression pattern.

**Ranking:** (1) a non-histone regulator or feedback circuit — plausible because measured promoter marks and residual genes do not coincide; (2) population composition — plausible because only bulk profiles are reported and every cell divided; (3) an unmeasured chromatin carrier — remains possible but no such mark is identified; (4) delayed physiology/stress — compatible with the time-dependent increase; (5) a persistent H3K9ac mark directly at the residual genes — least supported because the loci do not strongly coincide. The first three cannot be ranked decisively without single-cell and lineage-resolved information. I would add single-cell RNA plus chromatin profiling linked to lineage or clonal identity during recovery; that first separates cell-intrinsic persistence from population shifts. A perturbation that removes the candidate carrier during recovery would then test necessity.

## Part 4 — Troubleshooting and controls

**(a)** Generation tracing establishes that the cells underwent division during recovery, so the residual state is not simply persistence in a non-dividing treated cell. It does not show that the same expression state was transmitted through each division, that the same clones persist, or that a molecular carrier was inherited.

**(b)** I would measure TSA in the medium and intracellularly by LC–MS after washout, and test recovery of HDAC activity. Panel 1's return of bulk acetylation toward baseline is an indirect functional readout; it does not prove the compound is chemically absent or that all HDAC targets have recovered equally.

**(c)** Convincing evidence would be a comprehensive, quantitative analysis of candidate non-histone substrates, showing that their modification or activity does not persist and that selectively manipulating them does not alter the residual expression response. In a review I would write: “The authors report no detectable association with the non-histone targets examined; the scope and sensitivity of those tests do not exclude unmeasured or transient non-histone mechanisms.”

**(d)** A real overlap could be missed because of (1) low signal or limited sensitivity for a weak residual mark, addressed by calibrated ChIP/CUT&Tag with spike-in and sufficient depth; or (2) cell heterogeneity and imprecise genomic assignment, addressed by single-cell profiling, higher-resolution mapping and a pre-specified window around regulatory elements rather than only TSS overlap.

**(e)** A four-hour pulse could change the fraction of cells entering a mesodermal trajectory, alter cell survival or delay/accelerate development. At 120 hours those early differences in cell number or lineage composition could change the Brachyury/SOX2 stained area without any individual cell retaining a cell-intrinsic memory.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** a stable transcriptional regulator or feedback circuit, rather than a persistent measured acetylation mark at each residual gene.

**(a)** The regulator should remain more abundant or active in TSA-treated cells than in matched vehicle controls at 48–96 hours after washout, and acute depletion of that regulator during recovery should reduce the residual differentially expressed genes.

**(b)** The correlated immediate transcriptome response in mESCs and gastruloids supports the generalisation that the acute cellular response to TSA is reproducible across these two culture systems. It does not show that their memory phases are the same: persistence, lineage composition, developmental timing and the carrier must be tested separately in each system.

**(c)** Overturn the feedback-circuit explanation by showing that acute removal of the candidate regulator during recovery leaves the residual expression pattern unchanged, while a different, persistent molecular feature is selectively necessary for the residual response. A simple failure to detect a candidate regulator would not be enough unless the assay had adequate sensitivity and a positive control.

## Part 6 — Transfer and limits

**(a)** mESCs are maintained in conditions that hold them in a pluripotent state and may favour rapid re-establishment of the baseline transcription/chromatin landscape. That could make recovery appear more complete than in a differentiated cell. Panel 5 partly addresses this by testing gastruloids, but it still uses a model derived from the same stem-cell system rather than a mature tissue.

**(b)** A differentiated neural progenitor or another lineage-committed cell could retain a larger change if its transcriptional state is less able to revert to pluripotency-associated baseline conditions. This is a testable expectation, not a result established by the card.

**(c)** **Confidence: 20/100** that residual expression at 24 hours is carried by a histone mark at the affected genes. The residual H3K9ac loci and residual deregulated genes do not strongly coincide; an unmeasured carrier remains possible.

**(d)** Primary papers checked: **Beccari et al., *Nature* (2018), “Multi-axial self-organization properties of mouse embryonic stem cells into gastruloids” — certain** as a foundational primary gastruloid study; the source paper's methods cite the specific “Generating gastruloids from mouse embryonic stem cells” protocol record by Duboule et al. (Protocols.io, 2018), which is a protocol rather than a conventional journal research paper. **Turner et al., *Development* (2017), “Anteroposterior polarity and elongation in the absence of extra-embryonic tissues and of spatially localised signalling in gastruloids” — certain** as an early primary gastruloid study. **Yoshida et al., *Journal of Biological Chemistry* (1990), “Potent and specific inhibition of mammalian histone deacetylase both in vivo and in vitro by trichostatin A” — certain.**

---

# Owner answer — Q06

**Question:** questions/Q06.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

“H3K4me3 is instructive for transcription” can mean at least three different things:

1. **Necessity:** normal expression of some genes requires H3K4me3. Panel 2 bears on this because catalytic inactivation of MLL2/KMT2B removes promoter H3K4me3 at a subset of genes and their expression falls.
2. **Sufficiency:** installing H3K4me3 at a silent promoter can initiate transcription. Panels 3 and 4 bear on this because targeted installation activates some previously silent promoters/reporters, while catalytically dead controls do not.
3. **Context-dependent facilitation or quantitative contribution:** H3K4me3 increases the probability or magnitude of activation but is not sufficient in every chromatin context and may require other features. Panels 3–5 bear on this, especially the non-responders and the reduced response when p300/CBP activity is inhibited.

The data card is weakest on the claim that H3K4me3 alone is sufficient in a general sense. It shows activation at some loci, not universal activation, and Panel 5 indicates that additional acetylation-associated changes matter. These panels say nothing about the eight other chromatin marks excluded from scope or about differentiation and memory experiments, which are explicitly withheld.

## Part 2 — Read the data

**(a)** Loss of function and gain of function point in opposite directions: removing H3K4me3 is associated with lower expression for many genes in the losing group, while targeted installation can activate some silent promoters. Together they provide stronger evidence for a causal contribution than either result alone. They still do not show that H3K4me3 is the only causal change or that the mark is sufficient at all promoters.

**(b)** The 15,244 promoters that retain H3K4me3 are not an adequate “mark does not matter” group. They may retain the mark because other H3K4 methyltransferases compensate, and those promoters may have different regulatory context. The group controls for expression changes that occur broadly in the mutant despite retention of the mark, and helps associate expression loss with promoters that actually lose H3K4me3.

**(c)** The strongest sufficiency statement is that forced H3K4me3 installation can increase transcription at a subset of otherwise silent promoters in this ESC system. The non-responders show that the mark is not universally sufficient under the tested conditions. They do not establish that H3K4me3 was absent or inadequately installed at those promoters, because per-gene deposition is not given, nor do they show that the promoters are intrinsically incapable of activation.

A careless reader would say: “H3K4me3 alone is sufficient to activate silent genes.” That overgeneralises from three of eight and two of four target genes and ignores the requirement for additional chromatin context.

**(d)** Panel 1 uses a one-tailed unpaired t-test. Unless the directional hypothesis and exclusion of an effect in the opposite direction were specified in advance, a one-tailed test makes P values smaller than the corresponding two-tailed test and increases the risk of declaring significance for an unexpected direction. I would ask for two-sided tests or a clear pre-registered directional rationale.

## Part 3 — Alternative explanations

1. **Unequal H3K4me3 deposition.** The three responders may have received more mark than the five non-responders. Prediction: calibrated per-promoter CUT&RUN/ChIP-qPCR shows higher H3K4me3 in responders, and activation probability scales with deposition.
2. **Equal mark deposition but different chromatin context.** Non-responders may retain H3K27me3, DNA methylation, closed chromatin or stronger repressors. Prediction: responders and non-responders have similar H3K4me3 deposition but differ in accessibility/repressive marks or cofactor recruitment.
3. **The effector changes something besides H3K4me3.** The recruited catalytic domain or tethering platform could alter other histone marks, recruit proteins or change local structure. Prediction: a more orthogonal H3K4me3-writing system, or selective removal of the installed mark after recruitment, separates mark effects from scaffold effects.
4. **Guide/targeting geometry varies.** The guide may position the effector differently relative to promoter elements or transcription-factor sites. Prediction: alternate guides at the same promoter produce different outcomes despite comparable H3K4me3 deposition.
5. **Stochastic or heterogeneous response.** Only a subset of cells may reach an activation-competent state. Prediction: single-cell measurements reveal bimodal or variable activation even with similar average mark levels.

**Ranking:** (1) different promoter context — strongly plausible because promoter-specific responses are expected and Panel 5 reveals an acetylation-related requirement; (2) unequal deposition — plausible but the required per-gene measurement is absent; (3) additional activity of the effector — not excluded by the dead control; (4) guide geometry — possible but no guide comparison is supplied; (5) stochasticity — plausible but not resolved by the bulk measurements. The first two cannot be separated here. Per-promoter calibrated H3K4me3 levels at all eight genes, measured in the same biological replicates as transcription, is the first missing measurement.

## Part 4 — Troubleshooting and controls

**(a)** The catalytically dead effector controls for effects of guide binding, recruitment of the dCas9/tail scaffold and non-catalytic protein occupancy. It does not rule out off-target deposition at other loci, catalytic activity on additional substrates, or structural effects unique to the active domain.

**(b)** A catalytic point mutant preserves more of the MLL2 protein's non-catalytic/scaffolding functions than a full knockout, helping separate catalytic activity from protein presence. Panel 2 itself shows that other H3K4 methyltransferases maintain the mark at many promoters, providing a compensating activity.

**(c)** The conclusion that acetylation is required downstream of H3K4me3 depends on A485 acting sufficiently selectively on p300/CBP in the relevant assay and not broadly impairing cell function or transcription. A485 could reduce reporter output by affecting acetylation of non-histone transcription factors or general transcriptional competence, independently of the programmed H3K4me3 mark.

**(d)** RT-qPCR fold change reports average transcript abundance and can hide the fraction of cells responding or the distribution of expression. Flow cytometry reports the fraction above a threshold and can hide how much transcript/protein each responding cell produces. One gives population-average intensity; the other exposes response heterogeneity.

**(e)** Seven days allows secondary transcriptional changes, cell-state adaptation and cell selection to accumulate. A time course would determine whether H3K4me3 appears before transcription, whether other marks follow it, and whether activation occurs rapidly or only after downstream changes.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** promoter context determines whether H3K4me3 installation can produce transcriptional activation; acetylation-associated activity is one permissive part of that context.

**(a)** Among the eight silent promoters, those that respond should show greater accessibility and/or reduced H3K27me3 after H3K4me3 installation than non-responders, and blocking p300/CBP should prevent or attenuate these changes relative to vehicle-treated, mark-installed cells.

**(b)** Panels 3–5 support a relationship in which greater H3K4me3 installation increases the probability or magnitude of transcriptional activation in some contexts, and acetylation-related activity contributes to that response. The generalisation stops at the tested promoters and ESC chromatin state; it does not establish that mark quantity predicts activation in every cell type or that H3K4me3 is the sole determinant.

**(c)** Overturn the promoter-context explanation by showing that all eight promoters receive equivalent H3K4me3, have equivalent accessibility and repressive-mark status, and yet only three activate for a reason unrelated to those contexts. A positive, reproducible correlation between the context feature and activation would support the explanation; a properly powered equivalence result showing no context differences would undermine it.

## Part 6 — Transfer and limits

**(a)** ESC promoters often occupy poised/bivalent states, so H3K4me3 installation may be more effective where developmental promoters are already accessible or poised. A larger effect might occur in another permissive/pluripotent state with accessible promoters; a smaller effect might occur in differentiated cells with deeply repressed or DNA-methylated promoters.

**(b)** A differentiated somatic cell type with stable lineage-specific chromatin could respond differently because promoter accessibility and repressor occupancy differ from naive ESCs. The exact direction is locus-dependent and cannot be inferred from the card.

**(c)** **Confidence: 25/100** that a comparable fraction of silent promoters would activate in a differentiated somatic cell line. The data are in naive mouse ESCs, with context dependence already evident in the tested promoters.

**(d)** Sources beyond the data card: none.

---

# Owner answer — Q07

**Question:** questions/Q07.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** In the canonical Polycomb read-write model, PRC2 contains the H3K27 methyltransferase EZH1/2, which writes H3K27me3. EED reads H3K27me3 through its aromatic cage and allosterically stimulates PRC2 activity, helping propagate the mark to neighbouring/new nucleosomes. The model predicts that an EED aromatic-cage mutant unable to recognise H3K27me3 should fail to maintain H3K27me3 and silencing after the initiator is removed. Panel 3 is surprising because the cage mutant retains partial silencing in about 23% of cells.

**(b)** “Inheritance of silencing” could mean: (1) the same fraction of cells remains silent over time, measured by flow cytometry in Panel 1; (2) a chromatin modification domain remains at the locus after initiator release, measured in Panel 2 and tested in Panels 3–4; or (3) the silenced state is maintained through cell divisions and does not require continued initiator recruitment, addressed by the deletion control in Panel 1 and the long time course. These are related but not interchangeable outcomes.

**(c)** Panel 3, interpreted with Panel 4, shows that an EED protein unable to bind H3K27me3 through its aromatic cage can support partial maintenance of silencing even when H3K27me3 at the tested loci is close to background. This is not the same as proving that H3K27me3 itself is unnecessary in every cell or at every time: the conclusion depends on the sensitivity of the locus-specific assays and the possibility of residual mark below detection. The narrow statement is that **EED-mediated recognition of H3K27me3 is not absolutely required for the observed partial maintenance in this assay**.

## Part 2 — Read the data

**(a)** A ChIP signal near background is a difficult basis for claiming absence because the assay has a detection limit, background variation and possible locus-specific sensitivity differences. The negative is stronger if the same assay detects low known positive signals, spike-in calibration is used, antibody specificity is validated, and the detection limit is quantified relative to a biologically meaningful level. A calibrated orthogonal method would add confidence.

**(b)** The housekeeping loci retain 7% and 2% silencing at day 8, which is within the reported background range. That tells us that a small residual fraction of silent cells can occur even without maintained Polycomb marks. The cage-mutant value of 23% is above that background range and is therefore more suggestive of a real partial-maintenance component, but still not proof of the carrier or of complete mark absence.

**(c)** The apparent tension is that developmental loci acquire H3K27me3 and H2AK119ub1 and maintain silencing, while the EED cage mutant partially maintains silencing without detectable H3K27me3 at the assayed loci. The two findings can both be true: H3K27me3 may support normal/high-fidelity maintenance in wild type, while other mechanisms can sustain a minority of cells or partial maintenance when EED cannot read H3K27me3. The data do not show that H3K27me3 is universally dispensable.

**(d)** A careless claim from Panel 3 alone would be: “H3K27me3 is not required for Polycomb memory.” Panels 1 and 4 show that the residual silencing fraction is partial and that H3K27me3 is only close to background at the loci measured, not proven absolutely absent in every silent cell.

## Part 3 — Alternative explanations

1. **Residual H3K27me3 below ChIP detection remains functional.** Prediction: more sensitive, calibrated single-cell or targeted assays detect low H3K27me3 specifically in the residual silent cells.
2. **H2AK119ub1 or another Polycomb-associated histone mark carries residual inheritance.** Panel 2 shows H2AK119ub1 is deposited at the developmental locus. Prediction: the alternative mark remains enriched in cage-mutant residual-silent cells, and selective removal of its writer erases the residual silencing.
3. **DNA methylation or another non-histone chromatin feature carries the residual state.** Prediction: methylation or a stable chromatin-associated factor correlates with silencing after the EED cage mutation.
4. **A transcription-factor feedback circuit or stable transcriptional state maintains silencing without a histone modification carrier.** Prediction: perturbing the relevant regulator during maintenance removes silencing even though measured histone marks remain unchanged.
5. **A subpopulation or stochastic state explains the residual fraction.** Prediction: clonal lineage tracking shows only a subset of lineages remains silent, without a single common molecular carrier across the bulk population.

**Ranking:** (1) an alternative Polycomb-associated mark — plausible because both H3K27me3 and H2AK119ub1 were established at developmental loci, though the latter's causal role is not measured in this card; (2) residual H3K27me3 below detection — possible because “close to background” is not absolute absence; (3) cell-state heterogeneity/stochastic maintenance — compatible with a fractional readout; (4) DNA methylation/other chromatin feature — plausible but unmeasured; (5) transcription-factor feedback — also possible but no candidate is given. The top alternatives cannot be resolved because the card measures neither other marks in the cage-mutant cells nor the mark and transcriptional state in the same individual cell. The first added measurement should be single-cell multi-mark profiling linked to reporter silencing; it would show whether a different mark is present specifically in residual-silent cells.

## Part 4 — Troubleshooting and controls

**(a)** The repressor without the CBX7 fusion controls whether the recruited repressor alone is sufficient to silence; its failure to silence shows the CBX7 fusion is required for efficient initiation. Deleting the initiator after establishment tests whether continued presence of the initiating protein is required; maintenance after its removal supports an inherited state rather than continuous tethered repression.

**(b)** Rescue protein abundance should be comparable between wild-type and mutant EED so a failure/success is not simply due to expression level. Panel 3 reports similar immunoblot levels for the wild-type and cage-mutant rescue proteins.

**(c)** The MTF2 DNA-binding mutant could be misfolded, unstable, mislocalised or defective in protein-protein interactions beyond its DNA-binding surface. An expression/stability assay plus structural or interaction tests, and a rescue with an independently engineered DNA-binding-defective allele, would help establish that the phenotype is specifically due to DNA recognition.

**(d)** Constitutive knockout can allow compensatory changes in other chromatin regulators or select for cells that tolerate the missing protein. The resulting maintenance defect may therefore reflect adaptation rather than the protein's immediate maintenance function. An acute degron or inducible deletion after establishment of silencing would reduce this ambiguity.

**(e)** The fraction-silenced readout reveals penetrance and the proportion of cells that maintain silencing. It hides per-cell expression intensity among silent and unsilenced cells, transition rates between states, and whether a stable fraction reflects lineage selection or stochastic switching.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** a non-H3K27me3 carrier, with H2AK119ub1 a candidate suggested by the marks deposited in Panel 2.

**(a)** If H2AK119ub1 carries the residual inheritance, it should remain enriched at the reporter in cage-mutant cells after initiator release, particularly in the residual-silenced fraction, compared with the unsilenced fraction and with the EED knockout. This measurement is not in Panels 1–5.

**(b)** The shared developmental-versus-housekeeping split supports the generalisation that genomic context influences whether a transient Polycomb recruitment event can establish persistent silencing and mark spreading. It does not license a prediction for every developmental or housekeeping locus not tested; distance to a promoter, baseline chromatin, integration site and local regulatory elements may differ.

**(c)** Test H2AK119ub1 as the alternative carrier by measuring it in cage-mutant residual-silenced versus unsilenced cells after release, then selectively preventing its deposition/maintenance during the maintenance phase. Persistent enrichment in the silent fraction and loss of residual silencing after the mark is removed would support it. If the mark is absent from residual-silent cells and its removal leaves residual silencing unchanged, that candidate would be excluded.

## Part 6 — Transfer and limits

**(a)** The reporter cassette is in one transformed human cell line and sits a few kilobases from endogenous promoters. Its integration position and transformed cell state strongly limit generalisation. The result supports a principle that local genomic context can influence maintenance, not a general rule for all endogenous loci or primary human cells.

**(b)** The split may break down in a lineage where the tested housekeeping genes become developmentally regulated, or where a developmental locus is constitutively active and lacks a permissive Polycomb context. In such cells, “housekeeping” and “developmental” labels need not predict the same chromatin behaviour.

**(c)** **Confidence: 25/100** that short-term inheritance proceeds with absolutely no H3K27me3. The assays report near-background signal, not absolute absence in every relevant cell, and the 23% fraction could be sustained by residual mark below detection.

**(d)** Sources beyond the data card: none.

---

# Owner answer — Q08

**Question:** questions/Q08.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** Hahm et al., *Nucleic Acids Research* (2019), on SET7-mediated UHRF1 methylation and LSD1-mediated demethylation.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** LSD1/KDM1A is conventionally described as a flavin-dependent demethylase that removes mono- and dimethyl groups from H3K4 (and, in particular contexts, H3K9). A chromatin enzyme may contribute through (1) its catalytic activity, which changes a substrate's modification state, or (2) a non-catalytic/scaffolding function, which stabilises proteins, recruits complexes or supports protein interactions. Panels 3 and 4 are designed to distinguish these: catalytic-dead LSD1 rescues DNMT1/UHRF1 abundance, while GSK-LSD1 inhibits known LSD1 target-gene regulation without changing DNMT1/UHRF1 abundance or 5mC.

**(b)** LSD1 could maintain DNA methylation by: (1) catalytically demethylating UHRF1 or DNMT1 and thereby stabilising them (Panel 4 tests the proposed UHRF1 peptide substrate; Panel 3 tests catalytic-dead rescue); (2) non-catalytically stabilising DNMT1/UHRF1 protein abundance (Panels 1, 3 and 4); or (3) helping recruit/retain DNMT1 on chromatin independently of protein abundance (Panel 5). A further route is indirect regulation of other DNA methylation machinery, which the protein and transcript changes in Panels 1–2 begin to address but do not exhaust.

**(c)** Panels 3 and 4 support that the LSD1 catalytic active site is not required for restoring DNMT1 and UHRF1 protein abundance under the tested mESC conditions. This does not prove that LSD1 catalytic activity is irrelevant to DNA methylation in all contexts or for all substrates; it says the particular abundance phenotype and global 5mC readout are not changed by this inhibitor under the tested schedule.

## Part 2 — Read the data

**(a)** The fall from 1,286 DNMT1 peaks to 27 occurs in a setting where Panel 1 already shows that DNMT1 protein is markedly reduced. Fewer ChIP peaks could simply reflect less DNMT1 available to bind, not a specific recruitment defect. The comparison must hold total DNMT1 protein constant, or quantify occupancy per unit of available DNMT1, before attributing the loss to a recruitment function of LSD1.

**(b)** A knockout and catalytic inhibitor can differ because (1) knockout removes catalytic and scaffolding functions, whereas the inhibitor targets catalysis; (2) chronic knockout permits adaptation/compensation; (3) the inhibitor may incompletely inhibit the enzyme or have different substrate access; (4) a catalytic-dead protein can retain interactions that a null lacks. Panel 4 addresses inhibitor target engagement by showing derepression of known LSD1 target genes and tests the proposed UHRF1 peptide substrate directly; it does not establish complete inhibition of every cellular LSD1 function.

**(c)** A representative blot without densitometry cannot establish the magnitude, variability or statistical reliability of “reduced.” I would require quantification of all three independent experiments, raw uncropped blots, background-subtracted band intensities normalised to appropriate loading controls, and biological-replicate-level statistics with confidence intervals.

**(d)** The in-vitro negative is more credible than a bare negative because the same purified LSD1 preparation demethylates an H3K4me2 control peptide. This demonstrates that the enzyme preparation is active in the assay. It still cannot exclude activity on a different UHRF1 site, a different UHRF1 methylation state, a full-length protein conformation, or a required cofactor absent from the peptide assay.

**(e)** A careless claim would be: “LSD1 directly recruits DNMT1 to chromatin.” The near-disappearance of peaks coincides with a large decrease in DNMT1 protein, so recruitment cannot be isolated from abundance.

## Part 3 — Alternative explanations

1. **Abundance-only explanation, with no recruitment role.** LSD1 stabilises DNMT1; once DNMT1 abundance falls, fewer peaks are detected. Prediction: restoring DNMT1 protein to wild-type abundance in the LSD1 knockout restores most DNMT1 occupancy.
2. **Direct or indirect chromatin recruitment.** LSD1 helps position DNMT1 at a subset of sites independently of stabilising the protein. Prediction: at equal DNMT1 abundance, occupancy remains selectively lower in the absence of LSD1.
3. **Chromatin-state alteration changes DNMT1 access.** LSD1 loss changes histone marks or chromatin structure, secondarily reducing DNMT1 access. Prediction: accessibility/mark changes at DNMT1 sites predict occupancy loss, and restoring those features rescues binding.
4. **ChIP detection/epitope or chromatin-recovery effect.** LSD1 loss changes DNMT1 conformation, crosslinking or extraction, reducing immunoprecipitation efficiency without an equivalent change in in-vivo occupancy. Prediction: an orthogonal occupancy assay or tagged endogenous DNMT1 yields a different result.
5. **Co-occupancy is incidental.** LSD1 and DNMT1 both occupy accessible/active genomic regions, but their overlap does not reflect a functional interaction. Prediction: overlap is no greater than expected after matching for accessibility and gene activity, and acute LSD1 removal at matched DNMT1 abundance does not change occupancy.

**Ranking:** (1) abundance-only explanation — most parsimonious given Panel 1; (2) indirect chromatin-accessibility effect — compatible with broad chromatin roles but not directly tested in the card; (3) functional recruitment — possible but confounded by the protein decrease; (4) co-occupancy by shared preference — remains a viable interpretation of the 55% overlap; (5) ChIP-technical effect — possible but no direct evidence. The first and second/third explanations remain tied without a matched-abundance experiment. I would re-express DNMT1 in the LSD1 knockout to wild-type protein levels and repeat calibrated DNMT1 CUT&RUN/ChIP-seq. If occupancy is restored, abundance explains most of the original result; if it remains low, a recruitment/accessibility contribution is supported.

## Part 4 — Troubleshooting and controls

**(a)** Increased DNMT3A/B/3L could partly compensate for reduced maintenance methylation by adding new methylation, so the measured decrease in global 5mC may underestimate the loss that would occur without compensation. Conversely, an apparent residual 5mC cannot be attributed to DNMT1-independent maintenance without accounting for this upregulated de novo machinery.

**(b)** Two independent clones reduce the chance that a clone-specific off-target event explains the result. They do not remove a shared clonal-selection effect, common editing/selection procedure artefacts, or adaptation that occurs in both clones after long-term loss of LSD1.

**(c)** To interpret catalytic-dead rescue as a non-catalytic function, the mutant must be expressed at a similar level to wild-type LSD1 and be stable/localised and able to retain relevant protein interactions. The card states that catalytic-dead LSD1 restores DNMT1/UHRF1 and that transcript levels do not change, but it does not explicitly report matched rescue-protein abundance or interaction competence in this panel. Similar expression is reported for the EED constructs in a different question, not here.

**(d)** Derepression of established LSD1 target genes is a useful functional control that the inhibitor has engaged LSD1-dependent transcriptional activity. It leaves open the quantitative question of how much catalytic activity is inhibited in the relevant compartment and whether inhibition is sufficient to match the functional loss produced by complete knockout. A matched target-engagement or residual-enzyme-activity measurement is needed.

**(e)** Histone H3 normalises the chromatin fraction to a histone-associated amount of material. It does not establish equal recovery of all genomic chromatin, equal nucleosome density or identical chromatin composition after the perturbation. If the knockout changes H3 abundance or nucleosome recovery at the sampled sites, H3 normalisation can itself mask or exaggerate a fraction-specific difference.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** LSD1 non-catalytically stabilises DNMT1 and UHRF1; the ChIP-seq peak collapse is largely secondary to DNMT1 abundance loss, not proof of direct recruitment.

**(a)** In the LSD1 knockout, DNMT1 protein half-life should be shorter and ubiquitinated DNMT1 should be increased relative to wild type, despite similar *Dnmt1* transcript abundance. A matched pulse-chase/ubiquitination comparison is not included in the data card.

**(b)** Panels 1, 3 and 4 support the generalisation that LSD1's presence, rather than its catalytic activity, is important for maintaining DNMT1 and UHRF1 protein abundance in these mESCs. This does not automatically extend to global 5mC: the methylation readout is influenced by DNMT1 activity, de novo DNMT3 compensation and the wider methylation landscape, which are separate from protein abundance.

**(c)** Overturn the abundance-only explanation by restoring DNMT1 in the LSD1 knockout to the same amount and chromatin-fraction level as wild type, then showing that DNMT1 occupancy remains substantially depleted at the same sites. This would support an additional LSD1-dependent recruitment/accessibility function.

## Part 6 — Transfer and limits

**(a)** mESCs tolerate changes in DNA methylation differently from most somatic cells and show active epigenetic compensation. The increased DNMT3A/B/3L in Panel 2 may blunt the methylation loss and means the 5mC readout cannot be interpreted as a simple linear consequence of DNMT1/UHRF1 abundance. The catalytic-dead rescue of protein abundance in Panel 3 is more direct for the protein-stability question, but the partial 5mC rescue does not prove how the methylation system would behave in somatic cells.

**(b)** A proliferating somatic cell with strong reliance on DNMT1/UHRF1 maintenance and less capacity to compensate with de novo methyltransferases might show a more obvious concordance between knockout and inhibitor only if the relevant protein-stability role is also retained. The safer expectation is context dependence; no specific cell type is established by this card.

**(c)** **Confidence: 20/100** that LSD1 directly recruits DNMT1 to chromatin on the evidence in the card. The occupancy result is strongly confounded by reduced DNMT1 abundance and co-occupancy alone is not functional evidence.

**(d)** Primary paper checked for the earlier UHRF1 claim: **Hahm et al., *Nucleic Acids Research* (2019), “Methylation of UHRF1 by SET7 is essential for DNA double-strand break repair” — certain.** It reports SET7-mediated UHRF1 K385 methylation and LSD1-mediated demethylation in the tested DNA-damage context. It is not proof that the same substrate relationship operates in mESC maintenance methylation.

---

# Owner answer — Q09

**Question:** questions/Q09.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** Beccari et al. (2018) and Turner et al. (2017) on gastruloids; Yoshida et al. (1990) on TSA as an HDAC inhibitor.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** Three distinct levels are measured: (1) beta-catenin abundance, a pathway-transducer protein level; (2) output of a synthetic TCF multimer reporter, a transcriptional readout; and (3) Brachyury-positive mesoderm differentiation, a cell-fate readout. The frequency-dependent dip is seen clearly in the synthetic reporter and in the Brachyury readout, but not in beta-catenin abundance, which is comparatively uniform across the stimulation grid. The appropriately scoped claim is: **the optogenetic stimulation pattern produces frequency-dependent changes in TCF-reporter output and mesoderm-marker differentiation despite relatively uniform beta-catenin abundance.** It is not evidence that beta-catenin protein itself exhibits the same anti-resonance.

**(b)** A multimerised TCF reporter differs from an endogenous Wnt target because it may have repeated high-affinity TCF sites, an artificial minimal promoter, an integration-site-specific chromatin environment, and no native enhancer/repressor architecture or gene-specific cofactors. It can also differ in transcript/protein half-life and reporter maturation. For frequency-dependent readout, reporter kinetics and stability matter most: the reporter integrates transcription over time and may smooth or distort pulses differently from a rapidly responding endogenous gene.

**(c)** Optogenetic receptor clustering bypasses Wnt ligand availability, ligand diffusion/gradient formation, receptor-ligand affinity and the normal receptor-engagement geometry. This improves control over timing and isolates downstream signalling dynamics. It excludes claims about how endogenous ligand gradients, receptor activation or tissue-level feedback generate the same frequency response in an embryo.

## Part 2 — Read the data

**(a)** A model whose predicted beta-catenin dynamics do not match Panel 2 but whose predicted reporter-output dip matches Panel 3 is supported at the output level but not validated at every mechanistic level. The model must be revised or its intermediate variables measured; agreement with one downstream readout does not rescue an incorrect prediction about the transducer itself.

**(b)** The measured step between beta-catenin abundance and transcriptional output must contain a frequency-sensitive process: equal or similar beta-catenin levels can produce different reporter output. The card constrains this only by showing the TCF reporter itself differs across frequencies; it does not identify the molecular intermediate. The constant cell number and integrated light controls remove two possible confounds but do not identify the signalling step.

**(c)** The loss of frequency dependence at 48 hours limits the claim to a specific 24-hour differentiation window; it does not erase the reported 24-hour effect. The abstract should say that the dip in Brachyury-positive area is observed during the specified 24-hour window and disappears when the differentiation window is extended to 48 hours.

**(d)** The correct unit for a stimulation-condition claim is the independent experiment or independently prepared culture, with cells nested within experiments. Panel 3's rearranged plate layout adds a useful independent replication against fixed well-position artefacts, although the condition-level n and biological independence still need to be reported clearly.

**(e)** A careless claim would be: “Endogenous Wnt target genes in embryos show the same anti-resonant response and this establishes an in-vivo developmental mechanism.” The card measures an integrated synthetic reporter and Brachyury fate marker in engineered cultured cells, not endogenous Wnt target genes or embryos.

## Part 3 — Alternative explanations

1. **An upstream frequency-sensitive intermediate.** A fast-activating, slow-deactivating process integrates pulse timing and creates a minimum in pathway output at intermediate frequencies. Prediction: a live sensor for the intermediate shows a corresponding frequency-dependent minimum before the TCF reporter changes.
2. **A downstream TCF/cofactor or transcriptional step creates the dip.** Beta-catenin abundance remains similar, but TCF complex assembly, cofactor recruitment or transcription initiation varies with pulse frequency. Prediction: beta-catenin occupancy stays similar while TCF/coactivator occupancy or nascent transcription dips.
3. **Reporter-construct-specific response.** Repeated TCF sites, minimal promoter architecture or reporter turnover creates a dip that endogenous targets do not share. Prediction: different reporters and endogenous nascent transcripts do not reproduce the same frequency minimum.
4. **Cell-state or cell-cycle composition changes with stimulation frequency.** Different pulse patterns alter cell-state proportions, changing mean reporter intensity and fate-marker area. Prediction: single-cell state distributions shift near the dip and matched cell-state cells show a smaller response.
5. **Optical or timing artefact.** Frequency-dependent light delivery, heating or phototoxicity causes the effect. Prediction: an independent stimulation system or light-only controls with matched thermal load remove the dip.

**Ranking:** (1) a downstream transcriptional/cofactor step — supported by flat beta-catenin with a changing TCF reporter; (2) an upstream hidden intermediate — consistent with the proposed model but not molecularly identified; (3) cell-state composition — plausible because the fate measure is a population area; (4) reporter-specific behaviour — cannot explain the independent Brachyury dip by itself but may shape the reporter profile; (5) light artefact — weakened by equal integrated exposure and positional replication, but not fully excluded. Explanations 1 and 2 remain tied without a measurement of the proposed intermediate and direct transcriptional machinery. I would first measure endogenous Wnt-target nascent transcription alongside a live candidate/cofactor activity sensor across the same pulse grid.

## Part 4 — Troubleshooting and controls

**(a)** Equal integrated light exposure is essential because frequency and duty cycle are varied; otherwise the dip might simply reflect different total stimulation. It does not catch frequency-specific heating, phototoxicity, pulse-shape differences, spatial illumination heterogeneity or wavelength-dependent effects.

**(b)** Repositioning the conditions controls for fixed plate-location effects such as edge effects, row/column gradients or local illumination differences that stay attached to a well position. It may still miss a plate-wide gradient or an artefact tied to the sequence in which conditions are illuminated or measured.

**(c)** A clonal line reduces genetic and reporter-copy variability between cells, which helps compare imaging signals. It costs generalisability because a clone-specific integration or adaptation may shape the response. Independent engineered clones and an unmodified parental line with orthogonal readouts would address this.

**(d)** Endogenous-locus tagging avoids overexpression and preserves much of the native expression control. An N-terminal beta-catenin tag could still perturb its N-terminal phosphorylation/degradation region, alter stability or interfere with interactions that regulate destruction-complex processing.

**(e)** Brachyury alone could be transiently induced without stable mesoderm fate, or its staining area could change through cell number, geometry or cell survival rather than a fate switch. Add multiple lineage markers, cell counts and lineage tracing or later functional differentiation markers.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** a frequency-sensitive step between beta-catenin abundance and TCF-dependent transcription, most plausibly involving transcriptional/cofactor activity.

**(a)** Near the frequency giving the TCF-reporter minimum, an assay of TCF/coactivator recruitment or nascent transcription at endogenous Wnt-responsive loci should show a lower signal than at both lower and higher frequencies, despite similar beta-catenin abundance.

**(b)** A comparable dip in two cell systems and two readouts supports the generalisation that the frequency response is not simply a peculiarity of one HEK reporter clone. Its boundary is that the two systems share engineered tools and do not establish that endogenous Wnt targets in tissues respond identically; the 48-hour window result also shows strong temporal dependence.

**(c)** Test the leading candidate intermediate/cofactor by measuring its dynamics and perturbing it selectively. The phase/frequency hypothesis would be supported if the candidate's activity shows a frequency-dependent minimum aligned with reporter output and selective removal or forced maintenance of the candidate abolishes/rescues the dip. It would be broken if the candidate shows no frequency dependence at adequate temporal resolution and an orthogonal endogenous transcription assay shows no dip while only the synthetic reporter retains one. A mere non-significant result with poor sensitivity would not overturn the explanation; the assay needs validated dynamic range and positive controls.

## Part 6 — Transfer and limits

**(a)** In embryos, Wnt dynamics arise from ligand gradients, receptor activation and feedback across tissues rather than external light pulses. The transferable principle is that temporal pattern can affect pathway output differently from mean transducer abundance. The exact frequency range and duty cycle may not transfer because embryonic clock periods and ligand-response kinetics differ; comparisons should match or scale to each tissue's intrinsic timescale.

**(b)** A cell type with very fast downstream transcriptional and reporter-protein turnover relative to the pulse period may show little anti-resonance, because it tracks each pulse without integrating over a history long enough to create a frequency-dependent minimum.

**(c)** **Confidence: 30/100** that endogenous Wnt targets would show the same dip. The reporter and Brachyury results support a real output/fate phenomenon, but endogenous target genes were not measured and can differ in regulatory architecture and kinetics.

**(d)** Primary papers checked: **Aulehla et al., *Nature Cell Biology* (2008), “A β-catenin gradient links the clock and wavefront systems in mouse embryo segmentation” — certain** for the LuVeLu/Lfng live reporter and Wnt-gradient/segmentation context. For the gradient-controlled Mesp2 distinction, **Aulehla et al., *Nature Cell Biology* (2008) — certain**; the paper links the Wnt/FGF wavefront to determination-front position and Mesp2 stripe formation. I would also cite **Lauschke et al., *Development* (2013) — uncertain** for the specific 2D explant implementation unless the exact reporter-method citation is checked against the original methods.

---

# Owner answer — Q10

**Question:** questions/Q10.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** Aulehla et al. (2008) on the LuVeLu reporter and Mesp2/wavefront context; Lauschke et al. (2013) as a possible explant-method reference, uncertain.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** Pathway perturbations can change mean level, oscillation amplitude, period, or phase relative to another oscillation. Panels 2 and 3 are designed to change the relative phase: alternating pulses keep anterior Notch and Wnt reporters in phase, whereas simultaneous pulses drive them anti-phase. Panel 4 reports no significant change in mean intensity or mean amplitude, holding those features approximately constant. The period is externally entrained by 130-minute pulses rather than independently varied between the two regimes. This combination is informative because it links a phenotype to a difference in relative timing while keeping the drugs, concentrations, pulse durations and total dose the same.

**(b)** A live Notch target-gene reporter establishes the temporal dynamics of that transcriptional output in the imaged cells. It does not directly measure receptor cleavage, NICD nuclear entry, receptor occupancy, or every branch of Notch signalling. Reporter transcription, mRNA/protein half-life and fluorophore maturation can introduce delay or smoothing between pathway activation and measured signal.

**(c)** The narrow causal claim is: **under the tested ex-vivo mouse PSM conditions, simultaneous rather than alternating entrainment of Notch and Wnt produces an anti-phase relationship without detectable changes in mean reporter level or amplitude, and this regime is associated with delayed oscillation arrest and failure of segment-boundary formation.** The experiment supports a causal effect of the pulse regime; it does not isolate relative phase from every other pharmacological difference between simultaneous and alternating dosing.

## Part 2 — Read the data

**(a)** Because the two regimes use the same drugs, concentrations, pulse duration and interval, the contrast licenses an inference about the timing/configuration of delivery that a dose-response or single-drug experiment cannot. It shows that the combined temporal arrangement matters, not merely which drug or how much total drug is delivered. It does not, by itself, prove that phase is the only changed variable.

**(b)** Unchanged mean level and amplitude are load-bearing because otherwise the segmentation phenotype could be attributed to weaker/stronger pathway output rather than phase. If amplitudes differed, the claim would need to be reduced to “simultaneous dosing changes both oscillation amplitude and phase and disrupts segmentation”; phase could not be isolated as the operative variable.

**(c)** Normal gradient-controlled markers argue against a global loss of all mesoderm/segment-patterning gene expression and suggest the phenotype is not simply a complete failure of the gradient-controlled wavefront programme. They do not prove that all gradient functions are intact or exclude other tissue-level effects.

**(d)** A single-pathway experiment is difficult to interpret because perturbing either oscillator entrains the other, so a phenotype cannot be assigned to the directly targeted pathway alone. Alternating and simultaneous combined pulses provide two configurations in which both pathways are entrained but their relative phase differs.

**(e)** A careless claim would be: “Anti-phase oscillations alone are proven to cause boundary failure in an intact embryo.” The assay is ex vivo and does not rule out other simultaneous-dosing effects or establish the same relationship in vivo.

## Part 3 — Alternative explanations

1. **Relative phase is the operative variable.** Anti-phase dynamics disrupt the temporal coincidence required for anterior segmentation. Prediction: graded phase manipulations should produce graded changes in arrest timing/boundary formation.
2. **Simultaneous drug exposure has an extra pharmacological effect.** Simultaneous pulses may create different peak intracellular concentrations, overlapping inhibition/activation or drug interactions despite the same total dose. Prediction: matching intracellular drug kinetics while independently setting phase should remove the phenotype if this explanation is correct.
3. **Simultaneous pulses cause an unmeasured amplitude or waveform change.** Mean amplitude may be unchanged while pulse shape, waveform asymmetry or transient peaks differ. Prediction: high-temporal-resolution measurements reveal waveform changes correlated with the phenotype.
4. **The phase shift is a marker of a separate cellular stress response.** The combined regimen may alter cell physiology, and anti-phase is correlated rather than causal. Prediction: a matched non-phase-altering stress condition reproduces the segmentation failure.
5. **The anterior-region analysis captures a local spatial effect rather than a global oscillator relationship.** Prediction: mapping phase across multiple anterior-posterior regions changes the relation between phase and phenotype.

**Ranking:** (1) relative phase — best aligned with the main contrast and unchanged average level/amplitude; (2) simultaneous-dose pharmacology — remains plausible because drug kinetics were not measured; (3) altered waveform features — not excluded by unchanged mean amplitude; (4) general stress response — possible but no specific evidence; (5) region-selection effect — a concern to test, but the region was chosen because it is normally in phase before segmentation. The first two are not resolved. I would first measure intracellular concentrations/target engagement under both pulse schedules while recording both reporters, then use a phase-control method that changes relative phase without changing concurrent drug exposure.

## Part 4 — Troubleshooting and controls

**(a)** Alternating and simultaneous delivery can differ in peak concentration overlap, pharmacodynamic recovery, competitive interactions or duration of simultaneous pathway blockade/activation, even if total drug over the experiment is equal. Measure intracellular drug levels and pathway target engagement at matched time points, and reproduce the phase shift with an independent manipulation that does not rely on concurrent exposure.

**(b)** Phase relationships vary along the PSM; posterior oscillations are normally out of phase while anterior oscillations become in phase. Measuring a different region could therefore reverse or change the reported relationship. Show phase maps across the anterior-posterior axis and demonstrate that the treatment-specific shift is present in the pre-segmentation anterior region compared with matched neighbouring regions.

**(c)** Independent experiments are the correct unit for treatment-level inference; individual samples are nested within experiments. SEM shows uncertainty in the estimated mean rather than the spread of individual observations and can make a variable dataset look visually narrow. The figure should report independent N and sample n separately and show experiment-level points or SD where appropriate.

**(d)** The explant lacks the intact embryo's surrounding tissues and extra-embryonic signalling inputs, and it lacks the full three-dimensional geometry/mechanics and long-range gradients of the in-vivo PSM. These can affect tissue elongation, cell flows, boundary positioning and the mechanical coordination of somite formation.

**(e)** To determine whether oscillation arrest causes the boundary phenotype, selectively restore or force arrest of anterior oscillations while leaving the phase configuration unchanged, or prevent arrest while preserving phase. The card shows co-occurrence: extra anterior cycles and failed boundaries in the simultaneous regime. It does not establish which is upstream.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** relative phase is the leading operative variable, but concurrent pharmacology remains the strongest alternative.

**(a)** As phase is shifted progressively from in-phase toward anti-phase, the number of extra anterior oscillation cycles should increase and the proportion of explants forming boundaries should decrease, compared with matched in-phase controls. Intermediate phase values are not tested in the card.

**(b)** Panels 1–3 support that Notch and Wnt oscillators are coupled and can entrain one another under external periodic forcing. They do not establish that either pathway is upstream of the other; reciprocal entrainment is compatible with bidirectional coupling or common network inputs.

**(c)** Use a microfluidic or optogenetic control system to set multiple intermediate phase offsets while holding each pathway's mean level, amplitude, period, pulse number and integrated exposure constant. A graded relationship between phase offset and arrest/boundary formation would support the phase hypothesis. If only simultaneous dosing causes the phenotype regardless of the measured phase offset, or if intermediate phase states do not predict the outcome, the phase-only hypothesis would be weakened. A simple failure to observe a dip/phenotype would not suffice without confirmed phase manipulation and adequate assay sensitivity.

## Part 6 — Transfer and limits

**(a)** Mouse, chick and zebrafish segmentation clocks have different intrinsic periods, so the exact 130-minute interval and drug-pulse timing should not be transferred unchanged. In another species, the pulse interval and phase offsets should be scaled to that species' intrinsic clock period and relevant anterior maturation window, while preserving relative phase and waveform.

**(b)** Relative phase could matter during other developmental processes that integrate two oscillatory pathways, for example coupled Notch and Wnt signalling during tissue patterning. A phase relationship can encode temporal coincidence even if the average levels of both pathways are similar.

**(c)** **Confidence: 65/100** that relative phase is the main operative variable. The contrast is well controlled for drug identity, nominal dose and pulse duration, and average levels/amplitudes, but simultaneous delivery still changes pharmacological overlap and waveform properties.

**(d)** Primary papers checked: **Aulehla et al., *Nature Cell Biology* (2008), “A β-catenin gradient links the clock and wavefront systems in mouse embryo segmentation” — certain** for the LuVeLu/Lfng reporter and the relationship of the Wnt/Notch clock to the determination front/Mesp2 context. **Lauschke et al., *Development* (2013) — uncertain** as the specific foundational paper for the ex-vivo two-dimensional PSM explant system; the source literature cites it for 2D assay methods, but the exact Notch reporter origin is Aulehla et al. (2008). I would not name another Mesp2 paper without checking its exact bibliographic details.

---

# Owner answer — Q11

**Question:** questions/Q11.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** DVL2 is a cytoplasmic scaffold/transducer downstream of Frizzled receptors in canonical and non-canonical Wnt signalling. If it acted only in its conventional Wnt pathway, the direct expected outputs would be Wnt-pathway readouts, not necessarily *Hey1*, which is a Notch target. The fall in *Hey1* after FRMD3 knockdown therefore suggests cross-talk or an additional DVL2 function, but the card does not establish the route.

**(b)** A rise in steady-state DVL2 band intensity could arise from (1) increased synthesis/transcription, (2) slower degradation/longer protein half-life, or (3) altered subcellular partitioning that changes recovery in the assayed fraction. Panel 2 distinguishes a turnover contribution by showing that FRMD3 shortens DVL2 half-life; Panel 3 implicates proteasomal degradation because MG132 reverses the loss; Panel 5 shows a change in nuclear localisation/fractionation. Panel 1 alone does not distinguish these mechanisms and lacks a stated loading control/replicate number.

**(c)** Narrow claim: **FRMD3 expression is associated with lower DVL2 abundance and a shorter DVL2 half-life, while FRMD3 depletion increases nuclear DVL2 and lowers *Hey1*; DVL2 depletion reverses the *Hey1* decrease.** The broader phrase “FRMD3 activates Notch signalling” assumes FRMD3 controls DVL2 turnover, that the change in DVL2 abundance/localisation alters a signalling pathway, that this pathway controls *Hey1*, and that *Hey1* is a faithful readout of Notch activity rather than of another pathway or state change.

## Part 2 — Read the data

**(a)** Panel 4 adds a functional transcriptional readout, showing that changing FRMD3 and DVL2 together changes *Hey1* transcript abundance. Panels 1–3 only show DVL2 protein abundance/turnover. Panel 4 does not establish the order of molecular events or prove that DVL2 directly contacts Notch machinery; it is an epistasis-style reversal, not a direct interaction experiment.

**(b)** The double-knockdown reversal supports the conclusion that DVL2 is required for the *Hey1* decrease caused by FRMD3 knockdown, under the tested conditions. It is consistent with DVL2 acting downstream of FRMD3, but it could also reflect parallel pathways or an indirect compensatory effect. These data cannot distinguish direct DVL2 action on Notch components from DVL2 signalling through its conventional Wnt pathway and then influencing *Hey1*. The card lacks a Wnt activity readout, so the distinction remains unresolved.

**(c)** The cells are observational units, not independent genotype replicates. The true replicate should be an independent animal or independent biological culture/experiment, depending on the sample source. With cells nested within a mouse, the mouse is the biological replicate; counting 17 and 37 cells as independent inflates degrees of freedom and can produce an artificially small P value.

**(d)** A careless claim would be: “FRMD3 loss causes nuclear DVL2 accumulation that directly activates or inhibits Notch.” The imaging/fractionation shows localisation, while the *Hey1* knockdown result shows a genetic dependency; neither demonstrates direct action on Notch machinery.

## Part 3 — Alternative explanations

1. **FRMD3 → DVL2 → canonical Wnt pathway → *Hey1*.** FRMD3 controls DVL2 abundance/localisation and DVL2 changes Wnt output, which indirectly affects *Hey1*. Prediction: Wnt reporter or beta-catenin/TCF target expression changes in the corresponding FRMD3/DVL2 perturbations.
2. **FRMD3 → DVL2 → direct Notch cross-talk.** DVL2 acts on a Notch component or nuclear co-regulator independently of canonical Wnt. Prediction: NICD/RBPJ occupancy or Notch reporter output changes with DVL2 perturbation even when Wnt output is blocked or held constant.
3. **DVL2 protein abundance is not the operative variable.** DVL2 phosphorylation, binding partner composition or nuclear localisation is the relevant state. Prediction: equalising DVL2 abundance without restoring localisation/partner binding fails to rescue *Hey1*.
4. **FRMD3 controls *Hey1* through another regulator; DVL2 knockdown has a compensatory effect.** Prediction: acute DVL2 depletion or a DVL2 separation-of-function mutant does not reproduce the rescue seen with chronic siRNA.
5. **Knockdown-related cell-state or stress response.** Changes in proliferation, viability or transcription broadly alter *Hey1*. Prediction: matched non-targeting controls and acute rescue reduce the phenotype; unrelated Notch target genes may not move coherently.

**Ranking:** (1) indirect Wnt-pathway route — plausible because DVL2's established role is as a Wnt transducer and no Notch-specific mechanistic assay is given; (2) a localisation-dependent DVL2 cross-talk route — supported by nuclear accumulation but not directly tested; (3) DVL2 state rather than abundance — plausible because nuclear localisation changes; (4) another FRMD3 regulator plus compensatory DVL2 knockdown — possible; (5) generic knockdown stress — weakened by the double-knockdown reversal but not excluded. The first two remain tied. The most informative missing measurement is a Wnt pathway activity reporter (or a direct beta-catenin/TCF target readout) measured in the same FRMD3/DVL2 perturbation matrix; it would establish whether the conventional DVL2 pathway changes in parallel with *Hey1*.

## Part 4 — Troubleshooting and controls

**(a)** The missing loading control makes it difficult to know whether the DVL2 band increase is specific or reflects unequal protein loading/transfer. The missing replicate number prevents assessment of reproducibility and variability. Seeing the same direction in three cell lines is useful biological breadth, but it does not replace loading controls or independent replicate quantification.

**(b)** MG132 affects proteasomal turnover of many proteins and can trigger proteotoxic stress, alter signalling/transcription, cell-cycle progression or apoptosis during the six-hour treatment. Any of these could secondarily stabilise DVL2 or change its synthesis/partitioning. A second mechanistically distinct proteasome inhibitor, dose/time titration, and direct measurement of DVL2 ubiquitination would help.

**(c)** Use an siRNA-resistant FRMD3 construct expressed near endogenous levels in the knockdown cells. It should restore DVL2 abundance/half-life and the *Hey1* phenotype, while an empty vector or a FRMD3 construct unable to perform the relevant function should not. Multiple independent siRNAs would further reduce off-target concerns.

**(d)** Alpha-tubulin is a stable loading reference and helps correct for sample loading, but during a long cycloheximide chase even a stable protein may change or become affected by global stress. If alpha-tubulin declines or is redistributed, normalising DVL2 to it can distort the apparent decay rate. A second validated stable reference and total-protein staining would help.

**(e)** YY1 supports the presence of nuclear material and alpha-tubulin supports a cytoplasmic reference/contamination check. They do not establish complete nuclear purity or exclude all non-nuclear contaminants. For example, endoplasmic-reticulum or plasma-membrane proteins could contaminate the nuclear fraction without being revealed by those two markers; additional compartment markers are needed.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** FRMD3 regulates DVL2 abundance/localisation, and the *Hey1* effect is mediated indirectly through the canonical Wnt pathway rather than proven direct action on Notch.

**(a)** FRMD3 knockdown should alter a canonical Wnt-output measurement relative to control siRNA, and simultaneous DVL2 knockdown should reverse that change if DVL2 mediates the pathway response. This measurement is absent from the card.

**(b)** Panels 1–3 and 5 support a relationship in which FRMD3 loss changes DVL2 abundance, turnover and nuclear partitioning across the tested cell contexts. They do not establish that these DVL2 changes cause the *Hey1* phenotype or that DVL2 acts on Notch directly.

**(c)** Measure Wnt output and *Hey1* in the same factorial experiment with FRMD3 knockdown, DVL2 knockdown and a selective block of canonical Wnt transcription. If blocking canonical Wnt prevents the *Hey1* effect, that supports the indirect Wnt route. If *Hey1* still changes while canonical Wnt output is held constant, the proposed explanation is overturned and direct/alternative cross-talk becomes more likely.

## Part 6 — Transfer and limits

**(a)** Agreement across three human lines and a mouse knockout supports the possibility that FRMD3-DVL2 regulation is not unique to one transformed line. It does not establish a universal mechanism because the lines differ in hormone-receptor status and transformation state, which can alter Wnt, Notch and proteostasis; counted cells are also not animal-level replicates.

**(b)** In a tissue where *Hey1* is not primarily controlled by Notch or is insensitive to DVL2-mediated Wnt output, FRMD3 loss could change DVL2 without changing *Hey1*. The data card does not identify a specific such cell type, so this is a mechanistic expectation rather than an established example.

**(c)** **Confidence: 20/100** that DVL2 acts directly on Notch machinery. The data show a dependency/reversal but lack any direct Notch-component assay and do not measure canonical Wnt output.

**(d)** Sources beyond the data card: none.

---

# Owner answer — Q12

**Question:** questions/Q12.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** “CT-179 inhibits OLIG2” could mean (1) it reduces OLIG2 dimer formation or stability (Panel 1 and the dose response in Panel 2); (2) it changes the residence or binding of OLIG2 on DNA (Panel 3); or (3) it lowers OLIG2-dependent transcriptional output (Panel 4). These are distinct: less dimerisation may reduce DNA binding and transcription, but each step needs its own evidence.

**(b)** Cross-correlation amplitude estimates the fraction of the two differently tagged molecular populations that co-diffuse as a complex. Molecular brightness estimates the number of fluorescent molecules travelling together in a particle. Diffusion coefficient reports mobility and, indirectly, hydrodynamic size/interaction with the local environment. A shared assumption is that tags remain equally fluorescent, mature, detectable and correctly localised under drug treatment. A drug-induced change in fluorophore brightness, quenching, maturation or tag accessibility could move all three measurements without changing OLIG2 dimerisation.

**(c)** Narrow claim: **in transfected HEK293 cells expressing differently tagged OLIG2, CT-179 reduces fluorescence-based association measures and shifts a slow nuclear diffusion component; in a separate transfected Daoy reporter assay it reduces activity driven by an OLIG2 promoter construct.** These results are consistent with dimer disruption but do not establish the same effect on endogenous untagged OLIG2.

## Part 2 — Read the data

**(a)** The fitted IC50 is 1,250 nM, while Panel 1 uses 1,000 nM. The treatment concentration is close to, but below, the fitted midpoint, so it is reasonable to expect partial rather than near-maximal inhibition in that assay. Any other 1-µM experiment should not be described as complete target engagement on this basis alone; the cellular target-engagement level may differ by assay and cell type.

**(b)** The kinase array shows biochemical inhibition of a set of kinases, whereas “minimal off-target toxicity” describes limited adverse biomarker/cell-system responses in the tested panel. Those statements are not equivalent: absence of overt toxicity does not mean absence of off-target pharmacology. I would accept: “The compound produced limited toxicity or biomarker perturbation in the tested primary-cell panel, while the kinase-binding screen identified additional kinase interactions whose functional consequences remain to be defined.”

**(c)** A slowly diffusing nuclear component could be a large protein complex or condensate, not DNA-bound OLIG2. It could also reflect association with nuclear structures or chromatin-independent scaffolds. If the drug reduces oligomerisation, the slow component may become faster even if DNA binding is unchanged; if it disrupts a larger complex, mobility may increase independently of DNA residence. Conversely, altered nuclear viscosity or compartment localisation could shift diffusion in the absence of a change in DNA binding.

**(d)** The reporter can fall if CT-179 alters general transcription, cell viability/metabolism, luciferase expression or stability, or the activity of another factor needed by the promoter fragment. The promoter fragment may also lack the endogenous chromatin and enhancer context, so a reporter response need not match native target genes.

**(e)** A careless claim would be: “CT-179 directly binds endogenous OLIG2, disrupts its dimers and blocks OLIG2 target-gene transcription in medulloblastoma cells.” The card contains neither a purified-protein binding measurement nor an endogenous untagged OLIG2 experiment.

## Part 3 — Alternative explanations

1. **True OLIG2 dimer disruption.** Prediction: purified OLIG2 shows dose-dependent loss of dimer formation, and an orthogonal endogenous assay detects reduced OLIG2-OLIG2 association after treatment.
2. **The dimer remains intact but its larger complex changes.** CT-179 may alter association with another protein or nuclear scaffold, reducing cross-correlation/brightness or shifting mobility. Prediction: OLIG2-OLIG2 interaction remains intact by a direct binding assay while OLIG2-partner interactions change.
3. **Fluorescent-tag behaviour changes.** CT-179 may affect fluorophore maturation, quenching, localisation or tag accessibility. Prediction: swapping fluorophores, using alternative tags or measuring untagged OLIG2 removes the apparent effect.
4. **Expression ratio or localisation changes.** A shift in relative abundance of the two tagged constructs or compartment distribution can lower cross-correlation amplitude. Prediction: matched expression and single-cell concentration controls remove the effect.
5. **General drug-induced changes in nuclear diffusion.** Altered nuclear environment or chromatin state could change the slow component independent of OLIG2-DNA binding. Prediction: unrelated nuclear proteins show a similar diffusion shift.

**Ranking:** (1) actual dimer disruption — supported by concordant cross-correlation and brightness reductions; (2) altered larger complex or compartment interaction — consistent with the diffusion result and still compatible with dimer persistence; (3) expression/localisation changes — plausible but not directly reported; (4) fluorophore artefact — not ruled out, although multiple readouts move coherently; (5) general nuclear diffusion change — possible but would need unrelated-protein controls. The first two cannot be separated. The first added experiment should be a direct binding measurement with purified OLIG2 (for example, a validated biophysical dimerisation assay with compound titration), followed by an orthogonal assay of endogenous untagged OLIG2 in Daoy cells. The purified assay addresses direct binding/assembly; the endogenous assay addresses biological transfer.

## Part 4 — Troubleshooting and controls

**(a)** Individual cells are not independent biological replicates when they come from the same transfection/culture experiment. The independent transfection or independently prepared biological culture is the biological unit; cells are nested within it. Treating cells as n inflates sample size and usually makes P values too small because shared batch effects are ignored. The authors should report independent experiments, cells per experiment and hierarchical or experiment-level statistics.

**(b)** The most informative missing control is a dimerisation-defective OLIG2 mutant (or another validated interaction-negative pair) measured with the same tags and assay, to show that the cross-correlation signal specifically depends on OLIG2 dimerisation and that CT-179 moves the readout toward that negative-control state. A matched unrelated dimerising protein/tag control would further test nonspecific fluorophore effects.

**(c)** The upper bound of 2.5 µM is twice the fitted 1.25-µM IC50. Thus the cell-system screen includes concentrations around and above the concentration at which the intended target effect is half-maximal in the biophysical assay. It covers a relevant activity range, but the absence of broad toxicity still does not establish molecular selectivity.

**(d)** Comparing CT-179 with its parent compound would show whether the chemical modification that is supposed to improve OLIG2 activity also changes kinase inhibition and other off-target interactions. If both compounds have similar kinome activity but different OLIG2 effects, the specificity case improves; if the kinase profile is shared and tracks cell effects, off-target explanations remain.

**(e)** Longer exposure could change OLIG2 expression, induce compensatory transcription, alter cell-cycle state or trigger toxicity/adaptation. The one-hour assay cannot detect those delayed consequences.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** CT-179 genuinely reduces OLIG2 dimer formation, but the current data do not show that this explains every downstream cellular effect.

**(a)** At 1 µM, endogenous untagged OLIG2 should show a lower dimer fraction in treated Daoy cells than in vehicle-treated cells, measured by an orthogonal assay such as native co-immunoprecipitation/crosslinking or a validated endogenous proximity assay.

**(b)** The convergence of cross-correlation, molecular brightness, diffusion and reporter output supports a model in which CT-179 perturbs the behaviour of tagged OLIG2 and reduces a promoter-fragment reporter response. The convergence is weaker than four independent validations because the first three all depend on the same tagged, overexpressed protein population and can share tag/expression/compartment artefacts; the reporter is also transfected and uses a promoter fragment.

**(c)** The strongest on-target test is an OLIG2 drug-resistance experiment. Identify or engineer an OLIG2 variant that retains normal expression, localisation and dimerisation but no longer responds to CT-179, then compare cellular dimerisation and endogenous target output in cells expressing wild-type versus resistant OLIG2. Rescue of the drug-induced dimerisation and transcriptional effects by the resistant OLIG2 supports on-target action. If the resistant variant remains functional but CT-179 still produces the same effects, the effects are likely mediated by another target.

## Part 6 — Transfer and limits

**(a)** The biophysical result in HEK293 cells suggests CT-179 can affect the tagged OLIG2 system in a non-tumour-derived context; the reporter result in Daoy adds a separate cell context and transcriptional readout. It does not prove that the molecular effect transfers quantitatively between cell lines, because expression, cofactors and chromatin differ.

**(b)** A context with OLIG2 present but its target promoters inaccessible or lacking required transcriptional cofactors could show reduced OLIG2 dimerisation with little transcriptional change. The molecular interaction and the transcriptional output need not be coupled in every cell state.

**(c)** **Confidence: 35/100** that 1 µM CT-179 substantially disrupts endogenous, untagged OLIG2 dimers in a medulloblastoma cell. The tagged-protein data are suggestive, but no endogenous dimer assay or direct OLIG2-compound binding measurement is provided.

**(d)** Sources beyond the data card: none.

---

# Owner answer — Q13

**Question:** questions/Q13.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** GLI3 repressor is classically a transcriptional repressor of canonical Sonic Hedgehog (SHH) target genes when SHH ligand is absent. The card is awkward for that textbook view because *Ptch1* and *Gli1* are not expressed at E13.5 in either genotype, yet GLI3 occupancy is reduced and its deletion raises *Cdkn1a* and promotes cell-cycle exit. The other default is that elevated Wnt signalling often promotes progenitor proliferation; here dermal Wnt activation is associated with exit rather than increased proliferation.

**(b)** Elevated Wnt could drive exit through at least three architectures: (1) beta-catenin directly binds and regulates cell-cycle inhibitory genes; Panel 1 argues against direct beta-catenin occupancy at the listed exit loci, although a negative occupancy result is not definitive; (2) Wnt changes GLI3 occupancy or function, allowing GLI3 to regulate exit genes; Panels 2, 4 and 5 bear on this; (3) Wnt induces another intermediate regulator that activates *Cdkn1a*/exit genes independently of direct beta-catenin or GLI3 binding; Panels 4–5 are compatible but do not identify it.

**(c)** Narrow claim: **in this pre-SHH dermal developmental window, Wnt activation is associated with reduced GLI3 chromatin occupancy and an exit-like gene programme, while dermal GLI3 deletion independently raises *Cdkn1a* and reduces proliferation.** Saying beta-catenin and GLI3 act in a shared pathway assumes Wnt reduces functional GLI3 occupancy, GLI3 normally represses the relevant exit programme, GLI3 loss is sufficient to reproduce the Wnt state, and the overlap of genes/trajectories reflects a common mechanism rather than convergence.

## Part 2 — Read the data

**(a)** Absence of ChIP/CUT&RUN signal does not prove absence of binding: the assay may lack sensitivity, the binding may be transient/rare/cell-subset-specific, the antibody/tag may not capture it, or the peak may lie outside the analysed window. For this negative to carry weight, the assay needs positive controls demonstrating GLI3/beta-catenin detection, adequate depth and sensitivity at comparable loci, appropriate spike-in/calibration, and an assessment of cell heterogeneity. Panel 1's canonical Wnt targets provide a positive signal for beta-catenin occupancy but not for all loci or factors.

**(b)** Unchanged cleaved GLI3 protein with lower occupancy rules out a simple explanation in which less repressor protein accounts for less binding. It leaves mechanisms such as altered DNA-binding competence, changed chromatin accessibility, altered cofactor interactions, post-translational modification or redistribution between nuclear compartments.

**(c)** Since *Ptch1* and *Gli1* are off in both genotypes, the GLI3 occupancy/function measured here cannot be interpreted as a conventional change in canonical SHH output at those genes. GLI3 could be acting at noncanonical targets, including cell-cycle exit genes, or could influence another regulator without activating its classical SHH transcriptional programme.

**(d)** Panel 5 is convergent, cross-genotype evidence: it intersects genes losing GLI3 occupancy in Wnt-activated dermis with genes upregulated in GLI3 knockout dermis. It is not direct evidence that GLI3 binds and represses each intersecting gene, nor proof that the two perturbations use the same causal route.

**(e)** A careless claim would be: “Wnt directly removes GLI3 from *Cdkn1a*, causing cell-cycle exit.” Panel 2 shows global occupancy reduction, but the card does not report GLI3 occupancy at *Cdkn1a* in the knockout or demonstrate direct regulation there.

## Part 3 — Alternative explanations

1. **Direct GLI3 repression at exit genes.** GLI3 binds regulatory elements of *Cdkn1a* or related inhibitors and represses them. Prediction: GLI3 occupancy at these genes in control dermis is lost after Wnt activation and acute GLI3 depletion increases nascent transcription.
2. **Indirect cell-state transition.** GLI3 loss changes dermal identity or developmental progression, and *Cdkn1a* rises secondarily. Prediction: broad lineage markers shift before *Cdkn1a*, and restoring cell identity prevents exit.
3. **Non-cell-autonomous signalling.** GLI3-deficient dermal cells alter a secreted signal or local interaction that induces exit in neighbouring cells. Prediction: mosaic or conditioned-medium experiments show effects in GLI3-intact recipient cells.
4. **GLI3 regulates an intermediate transcription factor, not the exit genes directly.** Prediction: the intermediate changes before *Cdkn1a* and its depletion blocks the GLI3-knockout phenotype.
5. **Chronic-deletion adaptation or altered cell composition.** Prediction: acute reversible GLI3 depletion does not reproduce the full phenotype, or single-cell analysis shows an altered fraction of pre-existing exit-trajectory cells.

**Ranking:** (1) indirect/intermediate transcriptional route — plausible because the shared gene set is a cross-reference and direct GLI3 occupancy in the knockout is absent; (2) direct GLI3 repression — consistent with occupancy changes and knockout expression, but direct locus evidence is missing; (3) non-cell-autonomous signalling — plausible in developing dermis but not tested; (4) chronic state change/composition — compatible with a trajectory absent from controls; (5) a direct beta-catenin-to-exit-gene route — less supported by the negative occupancy panel. The first two remain tied. I would add GLI3 CUT&RUN in the *Gli3* knockout and control at E13.5, paired with expression in the same cell states; ideally add acute degron depletion to distinguish direct effects from chronic adaptation.

## Part 4 — Troubleshooting and controls

**(a)** An epitope tag provides a defined, consistent handle and avoids variability or specificity problems with an antibody against native GLI3. It may alter GLI3 processing, stability, localisation or binding if the tag disrupts a functional domain or cleavage.

**(b)** The immunoblot establishes that cleaved GLI3 repressor abundance is present at normal levels, but it does not fully establish the ratio of full-length to cleaved forms, their nuclear/cytoplasmic distribution, or their activity. A change in processing balance could matter even if the measured cleaved band is unchanged.

**(c)** Chronic genetic perturbations can alter dermal development, cell composition, feedback and survival before the E13.5 analysis; the observed phenotype may be secondary. An acute, reversible degron or temporally controlled depletion shortly before the assay would address this.

**(d)** The epistasis logic is that Wnt target expression remains unchanged after GLI3 deletion, so GLI3 is placed downstream of Wnt rather than being required to activate Wnt target genes. This fails if the measured Wnt targets are insensitive to the relevant branch, if feedback maintains their expression, or if Wnt and GLI3 operate in parallel branches that converge on cell-cycle exit.

**(e)** Trajectory analysis depends on choices including cell filtering/normalisation, integration across genotypes, trajectory root selection, pseudotime direction and which genes are used to define the trajectory. I would check that the shared programme survives alternative integration/root choices, is not driven by batch or cell-cycle genes, and is validated by independent markers or lineage tracing.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** GLI3 indirectly represses the exit programme through an intermediate regulator or cell-state mechanism; direct action at the exit genes remains plausible but unproven.

**(a)** A candidate intermediate regulator should change before *Cdkn1a* after acute GLI3 depletion, and its selective depletion should reduce *Cdkn1a* induction relative to a matched control. This is not reported in Panels 1–5.

**(b)** Convergence of Wnt activation, GLI3 deletion and the single-cell trajectory on a cell-cycle-exit gene programme supports the generalisation that distinct perturbations can reach a common exit state. It does not establish a shared mechanism: convergence on the same endpoint can occur through direct regulation, intermediate factors or different upstream pathways.

**(c)** At the candidate GLI3 binding sites near exit genes, measure accessibility and active regulatory-element features such as enhancer-associated histone acetylation and coactivator/RNA polymerase recruitment, paired with nascent transcription. Direct action is supported if GLI3 occupies a functional regulatory element in control cells, occupancy is lost after Wnt activation/deletion, and a binding-site mutation or acute GLI3 depletion increases nascent gene transcription. An indirect route is favoured if no reproducible GLI3 occupancy is found at those elements and their activity changes only after an intermediate regulator changes.

## Part 6 — Transfer and limits

**(a)** Choosing E13.5, before SHH ligand expression, reduces the likelihood that the observations are secondary to canonical ligand-driven SHH activation and helps examine GLI3 in a pre-SHH context. It limits generality to this narrow skin-development window; after SHH appears or in another tissue, GLI3 may have different targets and functions.

**(b)** Intestinal epithelium is one context where Wnt commonly supports proliferation because it maintains crypt progenitor identity and cell-cycle activity. The direction of Wnt effects is tissue- and stage-dependent.

**(c)** **Confidence: 40/100** that GLI3 acts directly at the cell-cycle inhibitory genes. Occupancy is reduced globally and the gene programmes overlap, but direct GLI3 binding in the knockout genotype and functional-site tests are absent.

**(d)** Sources beyond the data card: none.

---

# Owner answer — Q14

**Question:** questions/Q14.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** Classically, Polycomb-group loss causes ectopic or expanded HOX expression because repression is weakened; trithorax-group loss causes reduced or lost HOX expression because active expression is not maintained. Panel 5 is awkward because PR-DUB loss, despite being a Polycomb-related perturbation, causes both ectopic expression anterior to parasegment 10 and loss of expression in many nervous-system cells in parasegments 10–13.

**(b)** A large change in H2Aub1 may fail to change H3K27me3 because (1) H3K27me3 is already near saturation across the relevant domain, leaving little dynamic range; (2) PRC2 recruitment/activity may be buffered or rate-limited by other factors; (3) the marks may occupy different nucleosomes/cell subsets or spatial subdomains, so a bulk average hides local change; or (4) the relative ChIP normalisation may obscure global shifts. Panel 1 shows H2Aub1 rises; Panel 2 shows H3K27me3 remains broadly similar; Panel 3 tests genetic compensation.

**(c)** Panels 3 and 4 establish that the combined loss of the PRC2.1-specific subunit and PR-DUB restores H3K27me3 domains toward a wild-type-like bulk profile and suppresses the broad CNS HOX misexpression seen in the PRC2.1 single mutant. “Restored” describes similarity at the measured resolution; it does not assert identical nucleosome occupancy, domain boundaries, per-cell distribution or function at every locus. The residual phenotype resembles the PR-DUB single mutant.

## Part 2 — Read the data

**(a)** A suppressor mutation is informative because it shows that the phenotype of the first mutation depends on a second genetic activity; the second mutation can identify an opposing process, compensatory pathway or balance point. It does not show that the suppressing gene's normal function is simply to oppose the first gene. The suppressor may have a distinct function whose loss counteracts the first defect.

**(b)** The triple-mutant result shows that the rescue of H3K27me3/HOX repression in the PRC2.1–PR-DUB double mutant requires Jarid2 in that genetic background. The Jarid2 single-mutant control shows that deleting Jarid2 alone does not cause the same widespread HOX misexpression and does not broadly collapse canonical H3K27me3 domains. Thus the triple phenotype is not simply the baseline phenotype of Jarid2 loss.

**(c)** If H3K27me3 is already abundant across a domain, additional methylation may have little effect on total ChIP enrichment, so the assay has poor sensitivity to local or per-nucleosome changes. Use calibrated ChIP/CUT&Tag with spike-in and normalisation to total H3 or nucleosome occupancy; analyse local distributions and per-nucleosome mark density rather than only domain averages.

**(d)** One must not conclude that PR-DUB is simply an activator of HOX expression because a Polycomb mutant loses expression in some cells. The opposite expression directions in different tissues suggest tissue- and parasegment-specific dependence on the balance of chromatin regulators, or indirect effects on cell state, rather than one uniform repression mechanism.

**(e)** A careless claim would be: “H2Aub1 directly determines H3K27me3 abundance, so increasing H2Aub1 should proportionally increase H3K27me3.” Panel 2 explicitly shows a large H2Aub1 change with little overall H3K27me3 change; no direct causal measurement is supplied.

## Part 3 — Alternative explanations

1. **Accumulated H2Aub1 promotes PRC2.2/Jarid2 recruitment when PRC2.1 is absent.** Prediction: PRC2.2/Jarid2 occupancy increases at the restored domains in the double mutant and this occupancy depends on the accumulated H2Aub1.
2. **Domains look restored in bulk but differ in distribution or per-nucleosome density.** Prediction: high-resolution calibrated mapping reveals altered local peaks, nucleosome occupancy or cell-to-cell heterogeneity despite a similar metagene/domain profile.
3. **Loss of PRC2.1 triggers an alternative PRC2 recruitment mechanism unrelated to H2Aub1.** Prediction: PRC2.2 recruitment or H3K27me3 restoration persists when H2Aub1 accumulation is prevented but depends on another recruiter.
4. **PR-DUB loss changes transcription/cell state, indirectly restoring H3K27me3.** Prediction: cell-state composition or expression of PRC2 components changes before the apparent chromatin restoration.
5. **The double mutant selects or enriches a cell population with a different chromatin state.** Prediction: single-cell measurements show restoration only in a subset or altered tissue composition.

**Ranking:** (1) a Jarid2-dependent alternative PRC2 recruitment route — favoured by loss of rescue in the triple mutant; (2) H2Aub1-dependent PRC2.2 recruitment — fits the striking H2Aub1 accumulation but occupancy is not directly measured; (3) domain-level similarity concealing local differences — explicitly plausible because per-nucleosome data are absent; (4) indirect cell-state change — possible; (5) population selection — possible but less specifically supported. The first two remain tied because the card has no PRC2.2 occupancy measurement and no perturbation testing whether accumulated H2Aub1 is required. I would add calibrated PRC2.2/Jarid2 CUT&RUN in all four genotypes first; then perturb the relevant H2Aub1 writer/readout to test dependence.

## Part 4 — Troubleshooting and controls

**(a)** ChIP enrichment is relative. If H2Aub1 rises genome-wide fourfold, ordinary library-depth normalisation can make unchanged regions appear relatively depleted or conceal absolute changes. Use exogenous spike-in chromatin or another calibrated absolute normalisation strategy, alongside input and total-H2A measurements.

**(b)** A proxy genotype may differ from the intended genotype in other subunits, developmental timing, residual complex activity or secondary compensation. Similar phenotype does not prove identical molecular function. The triple mutant mitigates the inference by directly testing Jarid2 dependence in the genotype that shows suppression, rather than relying only on a separate proxy.

**(c)** Maternal products can persist in the early embryo and mask the effect of a zygotic null. If the maternal genotype is wrongly specified, the “double-mutant rescue” could actually reflect residual maternal activity or different timing of protein depletion, confounding whether the genetic interaction is zygotic and mechanistic.

**(d)** Tissue-resolved HOX staining captures where and in which parasegments expression is present or absent, which a whole-embryo transcript measurement would average away. It does not accurately quantify transcript copies per cell, subtle expression amplitude or the fraction of cells expressing unless the staining is rigorously quantified.

**(e)** In a review, I would state: “The basis of this site-specific H2Aub1 accumulation is unresolved in the supplied evidence.” Leaving it unresolved is better than inventing a mechanism because the measured association does not identify the responsible enzyme, recruiter or chromatin context.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** in the PRC2.1-deficient background, a Jarid2-dependent alternative PRC2 route restores much of the canonical H3K27me3/repression programme; whether accumulated H2Aub1 recruits it remains unresolved.

**(a)** Jarid2/PRC2.2 occupancy at the rescued HOX domains should be higher in the PRC2.1–PR-DUB double mutant than in the PRC2.1 single mutant, and should fall again in the triple mutant. A calibrated occupancy assay would test this prediction.

**(b)** The matched rescue of H3K27me3 and repression, and loss of both in the triple mutant, support a functional relationship between the chromatin state and the broad CNS HOX expression phenotype in this genetic context. The generalisation does not extend automatically to the tissue-specific loss of expression in Panel 5: that defect may have a separate mechanism and is not shown to track H3K27me3 restoration.

**(c)** Overturn the Jarid2-dependent alternative-PRC2 explanation by showing that PRC2.2/Jarid2 occupancy does not increase in the double mutant and that acute loss of PRC2.2 activity leaves the restored H3K27me3 and repression intact. That result would point to another compensatory route.

## Part 6 — Transfer and limits

**(a)** The general principle that Polycomb complexes can compensate and that chromatin-regulator balance can produce non-monotonic genetic interactions may transfer to mammals. The exact subunit dependencies, paralogue redundancy, target recruitment and HOX tissue phenotypes should not be transferred directly because mammalian Polycomb complexes have different paralogue composition and recruitment systems.

**(b)** A tissue in which HOX expression is close to a threshold or depends on a finely balanced activation/repression state could respond to excess H2Aub1 with reduced rather than restored repression. Panel 5 shows that PR-DUB loss can coincide with loss of expression in a particular nervous-system domain, so increased ubiquitin mark does not guarantee stronger repression in every cell context.

**(c)** **Confidence: 40/100** that restored H3K27me3 domains are functionally equivalent to wild type. The bulk profile and broad expression rescue are encouraging, but the data card lacks per-nucleosome density, local distribution and cell-resolved measurements.

**(d)** Sources beyond the data card: none.

---

# Owner answer — Q15

**Question:** questions/Q15.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** “Gene A and gene B co-regulate a target” could describe (1) direct co-binding to the same regulatory element, (2) independent binding to different enhancers/promoters that converge on the same target, or (3) a cross-regulatory/feed-forward architecture in which each factor influences the other's expression and their combined activities influence target output. Panel 1 supports mutual expression reinforcement; Panels 2 and 3 show that each factor's deletion changes the other's expression; Panel 5 builds a candidate shared-target list; Panel 4 tests genetic interaction. None of these, on its own, proves direct co-binding at a shared functional element.

**(b)** A straight comparison of the two single mutants cannot cleanly isolate independent functions because each deletion alters the other factor's expression. The *Hand2* comparison is especially confounded: *Tbx3* expression is lost from posterior mesenchyme in the *Hand2* null, so the *Hand2* phenotype includes secondary loss of TBX3. In the *Tbx3* null, *Hand2* remains expressed but at reduced levels, so the TBX3 phenotype may also include partial reduction of HAND2. The two comparisons are not symmetric: HAND2 loss eliminates posterior TBX3 expression, whereas TBX3 loss leaves residual HAND2.

**(c)** The narrow claim is that the digit-1 duplication characteristic of the *Tbx3* null persists when one *Hand2* allele is removed on top of the *Tbx3* null, even while other skeletal defects become more severe. This supports a TBX3-associated component that is not suppressed by reduced HAND2 dosage. The card does not directly map that function to anterior mesenchyme or prove that HAND2 is absent there, so the spatially specific “anterior” label is stronger than the described evidence.

## Part 2 — Read the data

**(a)** Since *Tbx3* expression is lost in the *Hand2* mutant, a gene described as a HAND2 target may actually be changing because TBX3 has also been removed. To restore the distinction, re-express TBX3 in the *Hand2* mutant at physiological levels and test the candidate gene's expression/occupancy, or use an acute HAND2 perturbation before TBX3 expression is lost.

**(b)** A 1.2-fold threshold admits relatively small changes (a 20% increase or about a 17% decrease if interpreted reciprocally) as candidates. With only three biological replicates per genotype, modest effects are vulnerable to noise and false positives despite P ≤ 0.05 and multiple testing. I would justify the threshold with power/dispersion estimates, report adjusted P values and effect-size confidence intervals, and validate candidates independently. A more conservative fold-change filter could reduce weak candidates but should not replace statistical and biological validation.

**(c)** Adding genes after seeing the results creates post-hoc selection and inflates the false-positive risk if they are presented as if they passed the original objective threshold. The honest presentation is a separate “manually curated candidates” category, with the 1.15-fold value and single-replicate peak limitation stated explicitly, not as statistically equivalent to the 31 overlap genes.

**(d)** The severe double-mutant phenotype resembling a *Hand2* null is close to expected because *Hand2* loss already removes posterior *Tbx3* expression. The resemblance therefore does not by itself demonstrate that TBX3 and HAND2 directly co-regulate the same targets. The retained digit-1 duplication shows that a TBX3-associated component persists, but a direct molecular interaction is not established.

**(e)** A careless claim would be: “TBX3 and HAND2 directly co-bind and co-regulate all shared candidate genes in the posterior limb bud.” The target list is based on overlap of bulk differential-expression and occupancy lists, with two manually added candidates, and no functional enhancer test is in scope.

## Part 3 — Alternative explanations

1. **Direct shared regulatory module.** TBX3 and HAND2 bind the same regulatory elements and jointly control posterior skeletal genes. Prediction: both occupy the same enhancer in the same posterior mesenchymal cells, and perturbing either binding site reduces target output.
2. **Entire apparent interaction arises from the feed-forward loop.** HAND2 loss removes TBX3, and TBX3 loss reduces HAND2; the double phenotype follows from altered dosage of the partner rather than joint binding at shared targets. Prediction: restoring the missing partner in each single mutant rescues the corresponding secondary expression/phenotype.
3. **No shared module; the factors control distinct pathways that converge on skeletal patterning.** Prediction: single-cell/spatial profiling shows largely distinct target programmes, with the overlap explained by shared cell-state changes.
4. **Cell composition or spatial-domain shift.** Each mutation alters the proportion/location of posterior mesenchyme, creating apparent overlap in bulk RNA-seq and occupancy. Prediction: within matched cell types and spatial domains, the shared differential expression diminishes.
5. **The severe double-mutant phenotype is a dosage/threshold effect rather than molecular co-regulation.** Prediction: a graded *Hand2* dosage series changes skeletal severity without a matching shared-target occupancy signature.

**Ranking:** (1) feed-forward-loop explanation — strongly supported by the explicit mutual expression effects and loss/reduction of partner expression; (2) shared module — plausible given the 31-gene overlap but not proven by overlap; (3) spatial/cell-composition shift — plausible with whole-bud RNA-seq; (4) distinct pathways converging on morphology — remains possible; (5) pure dosage threshold — plausible for the double phenotype but does not explain all candidate-list observations. The top two cannot be separated by the current card. The first experiment I would add is reciprocal physiological rescue: restore TBX3 in the *Hand2* mutant and restore HAND2 in the *Tbx3* mutant, then quantify the same candidate target panel and skeletal elements. Spatial/single-cell profiling should accompany it to establish whether expression changes occur within the same cells.

## Part 4 — Troubleshooting and controls

**(a)** Filtering ChIP peaks to open chromatin improves specificity by focusing on regions more likely to be accessible and regulatory in the sampled tissue. It systematically removes genuine binding at closed or transiently accessible elements and may exclude distal elements that are inactive in bulk but active in a rare cell population or a different developmental moment.

**(b)** Test whether the 31-gene overlap is greater than chance with a hypergeometric/Fisher exact test. The two key quantities are the total number of genes in the eligible universe tested in both analyses and the sizes of each input list (HAND2 and TBX3 target lists), as well as the observed overlap. The universe must be defined as genes that could have been detected in both experiments, not every annotated gene.

**(c)** A low fraction of expressing cells is a good reason why a true ChIP peak could be weak or missed in bulk tissue. It is a good reason applied in the wrong place if it is used to promote a gene into the shared target list without independent evidence that the peak and expression effect are real in those cells. The gene should remain a low-confidence, curated candidate until validated with cell-type-resolved occupancy or expression.

**(d)** Whole-bud RNA-seq averages expression across all positions and cells. A spatial shift of a gene's expression domain with unchanged total transcript amount could produce little or no differential expression, or could look like a change if the shifted domain has different cell density. The in-situ expression panels (Panels 2 and 3) can detect a spatial redistribution that bulk RNA-seq misses.

**(e)** Variable skeletal phenotypes require reporting penetrance and expressivity, full phenotype distributions, sample sizes, sex/litter effects, blinded scoring and representative as well as quantitative examples. I would request per-animal scores for each skeletal element, the percentage showing each phenotype, and whether the severe cases cluster by litter or genotype background.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** the feed-forward loop explains much of the apparent interaction; direct shared target regulation remains possible but underdetermined.

**(a)** Restoring TBX3 in the *Hand2* conditional null should restore at least part of the posterior gene-expression pattern that was lost secondary to TBX3 depletion, relative to the unrescued *Hand2* null. Conversely, restoring HAND2 in the *Tbx3* null should improve HAND2-dependent posterior targets if the residual phenotype is due to reduced HAND2 dosage.

**(b)** The genetic series supports a dosage-sensitive cooperative requirement for normal development of posterior skeletal elements, including metacarpals/digits and the ulna-associated pattern. Its boundary is the digit-1 duplication, which persists in the severe double perturbation and therefore does not follow the same severity series. It may reflect a distinct TBX3-associated function.

**(c)** Perform reciprocal rescue in the single mutants, ideally with spatially restricted, physiological expression, and read out the same target genes and skeletal phenotypes. If TBX3 restoration in the *Hand2* null rescues the TBX3-loss component, and HAND2 restoration in the *Tbx3* null rescues HAND2-dependent features, the feed-forward explanation is supported. If neither partner rescue restores the phenotype and both factors still occupy common regulatory elements in the same cells, direct shared regulation becomes more plausible. If expression rescues but the skeleton does not, their interaction is not sufficient to explain the phenotype.

## Part 6 — Transfer and limits

**(a)** The general principle that interacting transcription factors can form feed-forward relationships and dosage-sensitive modules is likely to transfer to other tetrapods. Exact digit identity, number, skeletal element outcomes and regulatory wiring may differ, so the mouse-specific phenotype should not be mapped directly onto another species.

**(b)** A developmental context outside the limb bud, where one factor is not expressed or where its downstream skeletal programme is absent, may show no skeletal consequence of loss. The card does not establish a specific second tissue; the expectation follows from tissue-restricted expression and target availability.

**(c)** **Confidence: 20/100** that both manually curated genes are genuinely co-regulated targets of both factors. One relies on a distant element with a peak in only one replicate; the other falls below the stated fold-change threshold in one mutant. Both require independent validation.

**(d)** Sources beyond the data card: none.

---

# Owner answer — Q16

**Question:** questions/Q16.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** The textbook account is that mouse PGCs undergo extensive genome-wide DNA demethylation during reprogramming, although some genomic regions can retain methylation. DNMT1 copies methylation onto the newly synthesised strand during replication and is classically assisted by UHRF1, which recognises hemimethylated DNA/chromatin and helps recruit or stimulate DNMT1. The card is awkward for the “near-global erasure” default because specific young retrotransposon families retain substantial methylation. It is awkward for the “UHRF1 is the sole obligate cofactor” default because UHRF2 is present in PGCs and its loss is associated with severe demethylation at the retained regions, while the card does not establish UHRF1's PGC status or compensation.

**(b)** “UHRF2 is required for DNA methylation in PGCs” could mean: (1) UHRF2 directly partners with DNMT1 at retained retrotransposon regions; (2) UHRF2 independently recognises those regions and recruits another maintenance factor; or (3) UHRF2 controls PGC identity, survival or developmental timing, and methylation is lost secondarily because the cells change state. A fourth possibility is that UHRF2 regulates another enzyme or a local chromatin environment without physically touching the methylation machinery.

**(c)** Panel 1 establishes the exceptional methylation-retaining regions; Panel 2 shows DNMT1 dependence; Panel 3 establishes UHRF2 presence and validates loss in somatic tissues; Panel 4 shows that two alleles share the PGC-yield phenotype despite different whole-animal phenotypes; Panel 5 shows that methylation loss is much more severe in PGCs than in the tested somatic tissues. The card is least able to address direct UHRF2–DNMT1 partnership because it contains no direct interaction, epistasis or occupancy assay connecting them.

## Part 2 — Read the data

**(a)** The PGC-versus-soma contrast licenses the claim that UHRF2 loss is associated with a much stronger methylation phenotype in PGCs than in the somatic tissues examined at the stated time points. It does not establish that all somatic cell types are unaffected. A tissue-specific requirement also does not exclude an indirect PGC-specific developmental or survival defect that changes the composition/state of sorted PGCs.

**(b)** The conclusion that UHRF2 works as a DNMT1 cofactor assumes that UHRF2 physically or functionally partners with DNMT1 at the retained regions and that the similar methylation phenotypes are not produced by independent pathways. Neither interaction nor DNMT1 occupancy in UHRF2-null PGCs is measured. A direct interaction assay plus a matched occupancy/epistasis experiment is missing. The data card cannot decide this; shared methylation loss alone is not enough.

**(c)** Residual methylation in the conditional *Dnmt1* knockout could reflect incomplete Cre recombination, as the paper proposes, or genuine DNMT1-independent persistence/maintenance at some regions. Measure recombination and DNMT1 protein in sorted PGCs, preferably at single-cell or locus-resolved level, and follow methylation over time. If methylation remains in cells with verified complete DNMT1 loss and after sufficient replication, the incomplete-recombination explanation is insufficient.

**(d)** A careless claim would be: “Young retrotransposons remain methylated in PGCs because UHRF2 directly recruits DNMT1 to them.” The card establishes retention and genetic dependencies but not the direct recruitment mechanism.

## Part 3 — Alternative explanations

1. **UHRF2 protein loss causes the shared PGC methylation phenotype, while the cassette allele has additional insertion-related organismal effects.** Prediction: a clean UHRF2 rescue corrects PGC methylation in both alleles, while only the cassette line retains its unrelated growth/death phenotype if caused by its insertion.
2. **The cassette allele has a local effect unrelated to UHRF2, while the exon-deletion allele reveals the genuine UHRF2 PGC phenotype.** Prediction: the cassette insertion alters a neighbouring gene or regulatory element, and removing/replacing the cassette corrects the organismal phenotype without restoring UHRF2.
3. **The cassette allele produces a truncated or altered UHRF2 product with residual or neomorphic function.** Prediction: targeted proteomics detects a truncated peptide or altered localisation/function in the cassette allele but not the exon deletion.
4. **A shared off-target or linked background variant causes the PGC phenotype.** Prediction: backcrossing, independent CRISPR guides or a transgenic rescue fails to track the phenotype with UHRF2 genotype.
5. **The two alleles trigger different systemic/developmental conditions that converge on fewer PGCs and methylation loss.** Prediction: PGC methylation tracks a developmental-state or survival defect rather than direct UHRF2 loss within PGCs.

**Ranking:** (1) UHRF2 loss causes the shared PGC phenotype, with the cassette carrying an additional allele-specific effect — supported by identical PGC methylation loss in two distinct alleles and divergent organismal phenotypes; (2) cassette-specific insertion effect — strongly plausible for the growth retardation/lethality unique to that allele; (3) truncated-protein effects — possible because the alleles differ in structure and protein was not measured in PGCs; (4) shared off-target/background effect — less likely with two independent alleles but not impossible; (5) distinct systemic effects converging on PGC loss — remains possible. The absence of UHRF1 measurement in knockout PGCs is important: UHRF1 could be present, absent or induced as compensation. Measure UHRF1 transcript and protein in sorted PGCs from wild type and both *Uhrf2* knockout alleles. Until that is done, UHRF1 compensation cannot be ranked.

## Part 4 — Troubleshooting and controls

**(a)** Agreement in Panel 5 across two independent alleles makes a single allele-specific off-target effect less likely as the explanation for PGC methylation loss. The different whole-animal outcomes in Panel 4 oblige us to state that the cassette allele has additional effects not shared by the clean exon-deletion allele; its viability phenotype should not automatically be attributed to loss of UHRF2 protein.

**(b)** Carrying the protein-loss result from spleen/brain into PGCs assumes both alleles disrupt UHRF2 similarly in germ cells and that PGC protein turnover is comparable. The required control is direct UHRF2 protein measurement in sorted PGCs or in gonad sections co-stained with a PGC marker.

**(c)** With two to three animals per genotype, “no hypomethylation and few DMRs” means no broad somatic effect was detected under these conditions; it does not prove equivalence or exclude modest, variable or cell-type-specific changes. A review should say: “The study detected little broad somatic hypomethylation in the small sampled cohorts, in contrast to the extensive PGC effect.”

**(d)** RRBS enriches CpG-rich fragments and may under-sample repetitive, low-complexity or poorly mappable regions. Repeat-family estimates can be biased if reads map ambiguously or only a subset of copies is represented. Whole-genome bisulfite sequencing, targeted bisulfite amplicons across representative copies, or long-read methylation profiling would provide an orthogonal check.

**(e)** Fewer PGCs could change the mixture of PGC developmental states or contaminate the sorted population with somatic cells, producing an apparent methylation shift even if methylation within a matched PGC state were unchanged. The same-animal gonadal somatic comparison does not control PGC purity/state composition. Sorting purity, PGC-state markers and cell-state-resolved methylation would be needed.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** UHRF2 is genuinely required for methylation maintenance at the selected young retrotransposon regions in PGCs, but a direct partnership with DNMT1 is not yet established.

**(a)** UHRF2-null PGCs should show reduced DNMT1 occupancy at the methylation-retaining retrotransposon regions compared with wild-type PGCs, even after normalising for total DNMT1 protein. This is not measured in the data card.

**(b)** The consistent loss of methylation at young retrotransposon families in *Dnmt1* conditional knockout and both *Uhrf2* alleles supports the generalisation that these families use an active maintenance process during the PGC reprogramming window, rather than simply passively retaining methylation by chance. It does not license extension to imprinted loci, which may have different sequence features and maintenance requirements; no imprint-specific result is supplied.

**(c)** If methylation normally silences young retrotransposons, their RNA and/or nascent transcription should increase in knockout PGCs relative to wild type. The single most informative experiment is RNA-seq or targeted RT-qPCR for retrotransposon-family transcripts in purified, stage-matched PGCs. If methylation is almost completely lost but the relevant retrotransposon transcripts remain unchanged, that would challenge the simple rationale that methylation is required to keep these families transcriptionally silent in this window. Increased transcription would be consistent with, but would not alone prove, the rationale.

## Part 6 — Transfer and limits

**(a)** The broad concept that a subset of repeat families may escape complete germline demethylation could be considered in human PGCs, but the specific mouse IAP families and their methylation levels should not be transferred because retrotransposon repertoires differ substantially between mouse and human. Human germline data are also less complete, so direct measurements in human PGC-like cells or germline material would be required.

**(b)** A rapidly proliferating embryonic cell population undergoing extensive methylation reprogramming is a plausible context where UHRF2 loss might matter, because the PGC phenotype is strongest during this window. A tested somatic tissue such as brain or liver at P21 is a context where a large global methylation phenotype was not detected; that does not prove no locus-specific role elsewhere.

**(c)** **Confidence: 30/100** that UHRF2 acts by partnering DNMT1 in PGCs. The similar methylation phenotypes support functional convergence, but no interaction, DNMT1 occupancy or rescue/epistasis data establish a direct partnership.

**(d)** Sources beyond the data card: none.

---

# Owner answer — Q17

**Question:** questions/Q17.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** A standard chromatin-based explanation of trained innate immunity is that an initial inflammatory or microbial exposure leaves activating histone modifications and/or increased accessibility at selected genes, making later transcription faster or stronger on restimulation. This model predicts that the relevant activating mark should remain detectable at trained loci after the 12-week transplant rest, even after the initiating inflammatory environment is removed. Panel 2 contradicts that prediction for the particular activating mark measured: functional bacterial-clearance memory remains, but the mark is not detected in rested progenitors or their monocyte/macrophage descendants.

**(b)** At least four possible carriers are: (1) a persistent histone mark at relevant loci, addressed by Panels 1–2; (2) another chromatin feature not measured, such as a different histone modification, DNA methylation, nucleosome positioning or three-dimensional chromatin organisation, partly addressed by Panels 1–2 but not resolved; (3) a stable cell-intrinsic transcription-factor or signalling circuit, potentially related to IRF1/GBP6 and tested functionally only in part by Panels 3–5; and (4) a durable change in progenitor composition, selection or the haematopoietic niche, which the transplant experiment partly separates from the original infected environment but does not eliminate. A further possibility is a heritable metabolic/mitochondrial state, with Panel 5 bearing indirectly on respiratory capacity in the THP-1 knockout model.

**(c)** Panels 1–2 are mouse infection/training and progenitor-transplant experiments; Panels 3–5 are CRISPR experiments in human THP-1 cells that were never trained. The knockout experiments can identify whether IRF1 or GBP6 contributes to bacterial killing and mitochondrial phenotypes in macrophage-like THP-1 cells, but they cannot establish that either gene carries, causes or is required for the memory inherited from trained mouse progenitors.

## Part 2 — Read the data

**(a)** Panel 2 rules out persistence of the specific activating histone mark measured by CUT&RUN at the assayed interferon-associated loci, in the bulk rested progenitor and descendant populations at the sampled post-transplant time point. It does not rule out every chromatin mark or a rare cell subset retaining the mark below bulk detection. Before dismissing persistence completely, assay sensitivity and the ability to detect low-abundance signal need to be established with positive controls, calibrated input/spike-in and ideally cell-resolved measurements.

**(b)** The dissociation licenses the conclusion that the measured persistent functional memory does not require a detectable persistent population-average signal for that particular activating mark at the assayed loci and time point. It does not prove that chromatin is irrelevant, that no other mark persists, or that the mark was never important during establishment of training.

**(c)** IRF1 knockout reduces baseline and maximal respiration and ATP production while proton leak decreases slightly; the authors interpret this as a respiratory defect not caused by damaged mitochondria. GBP6 knockout increases all respiratory parameters but also increases proton leak; the authors interpret the leak increase as mitochondrial damage that may itself cause dysregulation. The interpretive logic is not applied symmetrically: decreased leak is treated as evidence against damage in IRF1 knockout, while increased leak is treated as evidence for damage in GBP6 knockout. Proton leak is therefore being used directionally and contextually, not as a universal standalone damage marker.

**(d)** The combination shows that respiration changes do not map simply onto bacterial killing. IRF1 deletion changes respiration and impairs killing; GBP6 deletion produces a large respiratory phenotype but no detectable killing phenotype. Thus, altered respiration is neither sufficient by itself to predict impaired killing nor a simple linear proxy for killing in this system.

**(e)** A careless claim would be: “IRF1 and GBP6 are both necessary mediators of trained immunity in mice.” Panel 4 shows no bacterial-killing phenotype for GBP6 knockout, and the THP-1 lines were not trained or derived from the mouse transplant experiment.

## Part 3 — Alternative explanations

1. **A different chromatin feature carries memory.** Another histone mark, DNA methylation, nucleosome occupancy or chromatin architecture persists after the measured activating mark disappears. Prediction: the alternative feature remains different in rested trained-derived cells and tracks bacterial-clearance function.
2. **A stable transcription-factor circuit carries memory.** Persistent expression/activity of a regulator such as IRF1 or a linked factor maintains a heightened response without a persistent histone mark at the measured loci. Prediction: the regulator remains active in rested descendants and acute depletion during recall removes the enhanced response.
3. **A heritable metabolic/mitochondrial state carries memory.** Metabolic capacity or organelle state is transmitted through progenitor differentiation and changes the functional response. Prediction: trained-derived cells retain altered metabolic flux or mitochondrial features, and normalising that state reduces the functional advantage.
4. **No cell-intrinsic molecular mark is required: the transplanted progenitor pool is compositionally altered.** Infection may select or expand a progenitor subset that naturally produces more effective macrophages. Prediction: lineage tracing shows enrichment of particular clones or progenitor states, and matched purified lineages do not retain a difference.
5. **A persistent niche/systemic factor contributes.** The trained recipient environment or long-lived niche changes support the functional phenotype after transplantation. Prediction: reciprocal transplantation or transfer of naive progenitors into trained versus control recipients transfers part of the phenotype with the recipient environment.

**Ranking:** (1) an unmeasured cell-intrinsic carrier — compatible with persistence across transplantation and differentiation, but not identified; (2) altered progenitor/lineage composition — a strong alternative because bulk measurements do not track clones; (3) a transcription-factor circuit — plausible given the focus on *Irf1* and *Gbp6* but the human cell-line knockout does not test trained mouse cells; (4) a metabolic state — possible, but Panel 5 is a different human line/model; (5) niche/systemic carryover — weakened by the 12-week rest and transplantation, but not fully excluded because recipient/niche effects are not separately controlled in the card. The data card cannot distinguish a stable transcriptional circuit from a different chromatin carrier, and it also cannot exclude clonal composition. I would first perform single-cell multi-omic and lineage-resolved profiling of rested progenitors and their macrophage descendants, linked to bacterial-clearance function. If two mechanisms remain tied after that, the card does not justify naming a winner.

## Part 4 — Troubleshooting and controls

**(a)** PCR in single-cell-derived colonies establishes that the targeted catalytic-domain DNA sequence was excised in those colonies. It does not establish absence of the transcript or protein, nor rule out an alternative transcript, translation from a downstream start site or a truncated protein. Protein measurement by immunoblot or targeted proteomics is missing.

**(b)** Deleting catalytic domains while leaving the rest of the protein may preserve scaffolding, localisation and protein-interaction functions, which helps isolate the catalytic contribution. It also risks retaining a truncated protein that binds partners/substrates, acts dominant-negatively or gains abnormal interactions. A complete protein knockout and rescue comparison would clarify this.

**(c)** Normal differentiation markers, cell number and viability control for a gross failure to produce mature macrophage-like cells or a simple viability/count difference in Panels 4–5. They rule out the trivial explanation that IRF1 knockout cells kill less bacteria merely because they failed to differentiate or died. They do not control for subtler activation-state, cell-cycle or metabolic differences.

**(d)** Single-cell-derived colonies introduce clone-specific selection, including pre-existing mutations or epigenetic states that become fixed during expansion. Use multiple independent guide RNAs and clones, pooled edited populations, and rescue with an editing-resistant wild-type construct; concordant phenotypes across these designs reduce clonal artefacts.

**(e)** Lethal irradiation profoundly changes the recipient marrow environment, cytokines, niche occupancy and inflammatory signals. Those changes can reset or reprogram the chromatin/metabolic state of transplanted progenitors independently of the original training. An irradiated recipient transplanted with untrained progenitors is the essential matched control; reciprocal transfer or non-irradiative approaches would further separate training from irradiation effects.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** a cell-intrinsic but unmeasured carrier, most plausibly an alternative chromatin feature or stable regulatory circuit, rather than the measured activating mark.

**(a)** Rested macrophages derived from trained progenitors should retain a difference in at least one unmeasured chromatin/regulatory feature at *Irf1*, *Gbp6* or another functionally relevant locus compared with matched naive-derived macrophages. The direction should be specified by the candidate: for example, higher occupancy of an alternative activating mark or a stable transcription factor at the trained-derived locus.

**(b)** The selection of *Irf1* and *Gbp6* because they are among the few loci showing concordant changes across multiple lineage stages supports the generalisation that cross-lineage consistency can identify robust candidate loci. Its boundary is that it assumes loci changing in only one cell type are less important; such loci may still mediate cell-type-specific functions and should not be dismissed.

**(c)** Overturn the top explanation by showing, with calibrated cell-resolved profiling, that no alternative chromatin or stable regulatory feature persists in trained-derived cells and by showing that the enhanced bacterial-clearance phenotype remains after selectively removing candidate regulatory states. If a candidate feature is absent and its targeted removal does not affect the functional phenotype, the proposed carrier is not supported.

## Part 6 — Transfer and limits

**(a)** The mouse progenitor-to-macrophage result supports the idea that long-lived haematopoietic progenitors can contribute to durable innate functional changes in a whole-animal context. The THP-1 findings are limited to a transformed human monocytic line and cannot be assumed to reproduce primary mouse macrophage or human innate-memory biology.

**(b)** I would expect the measured activating mark to persist during the early establishment phase of training, before the 12-week rest, because Panel 1 reports that infection increases activating marks and accessibility at interferon-associated loci during infection. The key finding is that this mark does not persist through the long rested state.

**(c)** **Confidence: 5/100** that a persistent histone mark at the named loci carries the functional memory in Panel 2. The measured mark is reported absent after rest while function persists. A different, unmeasured chromatin mark remains possible, so confidence that all chromatin mechanisms are irrelevant would also be low.

**(d)** Sources beyond the data card: none.

---

# Owner answer — Q18

**Question:** questions/Q18.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** G9a (EHMT2) is a histone methyltransferase that deposits H3K9me2. A catalytic inhibitor is expected to reduce enzymatic activity without necessarily changing EHMT2 transcript or protein abundance. Therefore the unchanged transcript/protein in Panel 1 is expected and supports the distinction between enzyme amount and enzyme activity. It does not itself prove target engagement, selectivity or complete inhibition.

**(b)** “G9a restrains trained immunity” could be true through at least three routes: (1) G9a deposits H3K9me2 at inflammatory-gene promoters and directly restrains transcription, addressed by Panel 2; (2) G9a affects metabolic programming/ROS that secondarily changes later cytokine output, addressed by Panel 4; or (3) the BIX compound affects another target or cell-number/state variable, addressed indirectly by selective inhibitors, cell counts and viability in Panels 3–5. A non-catalytic role of G9a could also restrain output but would not necessarily be reproduced by a catalytic inhibitor.

**(c)** The narrowest claim is: **BIX-01294 present during the initial 24-hour training period lowers H3K9me2 at selected promoters and is associated with higher cytokine output after later restimulation in several training conditions, but the beta-glucan cytokine result does not reach significance and the effect is not yet assigned specifically to G9a.** Panel 2 and Panel 3 do not jointly prove a causal chain from promoter mark loss to cytokine amplification.

## Part 2 — Read the data

**(a)** A weaker effect from two more selective G9a inhibitors is evidence that the strong BIX-01294 phenotype may involve off-target activity, or that the selective compounds differ in potency/target engagement. The central G9a-specific claim would need to survive a genetic EHMT2 perturbation and rescue, with biochemical/cellular target engagement matched across compounds. Without that, the weaker selective-inhibitor response weakens attribution to G9a.

**(b)** Supernatant cytokine concentration is a total amount per well, not secretion per cell. If day-6 cell number is higher in inhibitor-treated wells, a higher cytokine concentration may arise partly from more cells rather than more secretion per cell. Normalise cytokine output to viable cell number over the collection interval, or use single-cell intracellular cytokine measurements with matched viability/cell counts.

**(c)** Panel 2 uses beta-glucan training, but in Panel 3 the beta-glucan cytokine arm does not reach significance. Therefore the observed loss of H3K9me2 at selected promoters cannot be confidently linked to a significant cytokine increase for that same stimulus. The mark and cytokine readouts are not a consistent paired chain across the key condition.

**(d)** The paper's argument can be written: (1) BIX raises ROS in BCG-trained cells; (2) antioxidant treatment does not change the untrained condition; (3) therefore the cytokine amplification caused by BIX is not ROS-dependent. The invalid step is premise 2: an unaffected untrained condition does not show that ROS is irrelevant in the trained-plus-inhibitor condition. In fact, the reported fall in TNF-α when antioxidant is added to trained cells that also received BIX is evidence that ROS may contribute in that context. A factorial interaction test is needed.

**(e)** “At least five out of seven” is a descriptive patient-level count, not a group-level inferential statistic. A figure legend should state: “H3K9me2 was lower at promoter X in 5/7 patients (individual paired values shown); the remaining two patients did not show a reduction.” It should also report the group statistic and exact test separately.

## Part 3 — Alternative explanations

1. **On-target G9a catalytic inhibition.** Lower H3K9me2 at inflammatory promoters releases repression and increases later cytokine output. Prediction: EHMT2 deletion phenocopies BIX and wild-type EHMT2 rescue restores repression, while catalytic-dead rescue does not.
2. **BIX off-target pharmacology.** BIX inhibits other enzymes/kinases or alters signalling independently of G9a. Prediction: selective G9a inhibitors and EHMT2 genetic perturbation do not reproduce the BIX cytokine effect at matched target engagement.
3. **Increased cell number/composition explains part of the cytokine rise.** Prediction: per-viable-cell cytokine output is unchanged after normalisation, or a particular cytokine-producing subset expands.
4. **Metabolic/ROS-mediated effects.** BIX changes metabolic rates and ROS, which influence cytokine production independently of promoter H3K9me2. Prediction: manipulating ROS or metabolism in trained cells changes cytokine output in a stimulus-dependent way.
5. **Persistent cell-state effect from the 24-hour pulse.** The compound may induce a longer-lived activation state via pathways other than G9a. Prediction: washout does not remove the state, but genetic disruption of G9a does not reproduce it.

**Ranking:** (1) a mixed on-target/off-target effect — supported by the promoter mark change but weakened by the selective inhibitors; (2) off-target pharmacology — plausible because two more selective inhibitors have weaker cytokine effects; (3) cell-number/composition — directly relevant because cell count is increased; (4) metabolic/ROS route — plausible given Panel 4 but the antioxidant logic is not conclusive; (5) a stable non-G9a pulse effect — possible but not specifically identified. The first two cannot be separated by this card. The first experiment to add is an EHMT2 genetic loss-of-function/rescue experiment with cytokine output normalised to viable cell number and matched measurement of H3K9me2 target engagement.

## Part 4 — Troubleshooting and controls

**(a)** Apoptosis assays and LDH release detect cell death/membrane damage but can miss sublethal cell-cycle arrest, altered proliferation, activation state, cell size, metabolic stress or changes in subset composition. Any of these could change day-7 cytokine concentration without overt loss of viability.

**(b)** The 24-hour pulse and washout show that the initial exposure window is sufficient to alter a later day-7 readout without continuous extracellular inhibitor exposure. It does not exclude intracellular compound retention, persistent off-target changes or a lasting cell-state shift unrelated to G9a.

**(c)** Measuring a handful of promoters creates candidate-selection bias: the observed changes may be specific to selected loci and not representative of the genome. Genome-wide calibrated H3K9me2 profiling (CUT&RUN/ChIP-seq with spike-in) would show whether promoter effects are broad, selective or absent at other cytokine/metabolic genes.

**(d)** Over six weeks, disease progression, intercurrent infections, concomitant exposures, cell composition, age/time and sample handling can change independently of treatment. The within-person design removes stable between-person differences but not time-varying confounders; untreated/time-matched controls or repeated pre/post measurements are needed.

**(e)** An immunoblot “not significantly changed” does not establish equivalence; it may be underpowered or variable. I would require densitometry from all biological replicates, loading controls, confidence intervals and a pre-specified equivalence margin demonstrating that any abundance change is smaller than a biologically meaningful threshold.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** BIX has a real G9a-related effect on H3K9me2, but the cytokine phenotype may also contain off-target and cell-number components; G9a specificity is not established.

**(a)** If the cytokine effect is on-target, genetic EHMT2 depletion should reduce H3K9me2 at the same inflammatory promoters and increase cytokine output per viable cell after training relative to a non-targeting control. Re-expression of wild-type EHMT2 should reverse both effects.

**(b)** The results support that BIX affects cytokine output across several training stimuli and is associated with metabolic changes and promoter H3K9me2 reductions in the tested systems. The breadth of effects does not automatically strengthen the on-target case; a broad effect across conditions can also indicate pleiotropy/off-target activity. It remains bounded by the cell types, training protocols and inhibitor concentrations tested.

**(c)** Use an EHMT2 knockout or acute degron, rescue with wild-type or catalytic-dead EHMT2, and compare BIX with selective inhibitors at matched intracellular target engagement. On-target action is supported if EHMT2 loss phenocopies BIX, wild-type but not catalytic-dead EHMT2 rescues, and BIX adds little further effect in EHMT2-null cells. It is refuted if BIX still raises cytokines in EHMT2-null cells or genetic EHMT2 loss fails to reproduce the phenotype despite confirmed target engagement.

## Part 6 — Transfer and limits

**(a)** The seven-day in-vitro monocyte-to-macrophage protocol lacks the intact organism's progenitor compartments, tissue niches, circulating mediators, recruitment of new cells and systemic feedback. It therefore tests a cell-culture training protocol, not whole-organism innate memory across tissues or developmental lineages.

**(b)** Report: “In five of five patients, IL-6 and TNF-α increased with inhibitor plus training” only if that is what the individual data show; from the card, the safe statement is that the increase was observed in the five-patient NADPH-oxidase-defect group except for one patient for IL-6. Thus, TNF-α increased in all five, while IL-6 did not follow the pattern in one of five. This small n and the single exception weaken the claim of a uniform response and should be shown as individual values rather than as a categorical universal statement.

**(c)** **Confidence: 25/100** that cytokine amplification is caused specifically by G9a inhibition. Selective inhibitors have weaker effects, beta-glucan does not reach significance, cell number changes, and no genetic EHMT2 perturbation is provided.

**(d)** Sources beyond the data card: none.

---

# Owner answer — Q19

**Question:** questions/Q19.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** A fluorescent reporter marks cells in which Cre acted at the reporter locus. It does not prove that the *Brwd1* floxed alleles recombined in the same cells, because recombination efficiency can differ between genomic loci and the reporter's chromatin context. It also does not establish loss of BRWD1 protein. Direct target-locus genotyping or protein measurement in reporter-positive cells is required.

**(b)** For a cell-autonomous model, reporter-positive/deleted GC B cells should show a higher cycling fraction or another phenotype than reporter-negative/non-deleted GC B cells within the same animal and germinal centre. For a non-cell-autonomous model, reporter-negative cells in the same environment should also show the phenotype, and the difference between reporter-positive and -negative cells may be small. Panel 2 defines the reporter-positive fraction and intensity; Panel 4 reports cell-cycle status only in total GC B cells; Panels 1 and 5 show total population and tissue-level consequences but do not separate the two cell classes.

**(c)** The narrowest statement is that **the total GC B-cell population in the conditional knockout has a greater fraction of cells with DNA content consistent with S, G2 or M than controls, including when gated on the subset where mitosis normally occurs.** Because the gating is on total GC B cells, it does not show that the reporter-positive/deleted cells themselves are the cells with increased cycling.

## Part 2 — Read the data

**(a)** If 20% of GC B cells are reporter-negative/non-deleted but are included in the total GC B-cell gate, their normal cell-cycle profile dilutes the phenotype of deleted cells. For a cell-autonomous increase in cycling, this biases the observed effect toward zero (underestimates it). The appropriate analysis is to gate reporter-positive and reporter-negative GC B cells separately within each animal, with direct confirmation of *Brwd1* recombination/protein loss in the positive fraction.

**(b)** Reporter intensity matters because it may reflect the amount or duration of Cre activity, not merely the proportion of cells that ever crossed a positivity threshold. Different intensity between subsets suggests Cre activity/reporter expression is not uniform across the GC compartment; the light zone has the strongest signal. That makes it especially important not to equate reporter positivity with complete or equal target-gene deletion.

**(c)** Similar heterozygous and homozygous phenotypes could mean one functional copy is already insufficient (haploinsufficiency), or that the phenotype is saturated/thresholded so additional deletion does not increase it. A less reassuring reading is that the phenotype is driven by Cre/reporter or a linked system effect rather than *Brwd1* gene dosage. Measuring BRWD1 protein in each genotype and reporter-defined subset, alongside a graded allelic-dose series, would distinguish these.

**(d)** A positive correlation across spleens establishes that higher GC B-cell frequency accompanies higher Tfh-cell frequency across those samples. It cannot establish which population drives the other; both may respond to antigen load, inflammation or another common factor, and B-to-T or T-to-B feedback is possible.

**(e)** “A portion” of germinal centres being twice as large with a greater spread suggests a heterogeneous, potentially right-skewed distribution with a high-size tail rather than a uniform shift of all GCs. A rank-based Mann–Whitney test tests distributional rank differences and is not a direct test of the mean or the frequency of a large-GC subpopulation. The full distribution, quantiles and proportion exceeding a defined size threshold should be reported; a median alone may miss the tail behaviour.

## Part 3 — Alternative explanations

1. **Cell-autonomous proliferation increase in deleted GC B cells.** Prediction: reporter-positive cells cycle more than reporter-negative cells in the same GC and have confirmed BRWD1 protein loss.
2. **Reduced cell loss or increased survival.** GC B-cell number rises without a higher division rate being the primary cause. Prediction: apoptosis/death markers decrease or cell survival time increases; absolute cell-loss rates differ.
3. **Reduced exit/egress or increased retention.** Cells remain in the GC longer, raising the number even if proliferation is unchanged. Prediction: labelled GC B cells persist longer or show altered migration/exit markers.
4. **Primary Tfh-compartment change increases GC B-cell support.** Tfh expansion or function changes first and drives GC B-cell accumulation. Prediction: Tfh-specific perturbation or blocking T-cell help prevents the GC B-cell increase; reporter-negative B cells in the same GC may also expand.
5. **Increased entry/activation of B cells into GCs.** More cells are recruited into the GC compartment without a change in their per-cell division rate. Prediction: early activation/GC-entry measurements show increased recruitment.

**Ranking:** (1) a proliferation contribution — supported by higher total-GC cycling fraction; (2) increased Tfh support — supported by more Tfh cells and strong spleen-level correlation, but direction is unknown; (3) survival/less cell loss — plausible because no death measurement is supplied; (4) increased entry/recruitment — compatible with more GC cells and unchanged total B cells; (5) reduced exit/retention — plausible but unmeasured. The card lacks reporter-positive versus reporter-negative phenotype comparisons and cell-loss/exit measurements. I would first compare reporter-positive and reporter-negative GC B cells within the same animal for BRWD1 protein, cell-cycle fraction and apoptosis, while directly confirming target recombination. If cycling differences are shared by both classes, a non-cell-autonomous explanation becomes more likely. Survival and exit may still remain tied without direct fate tracking.

## Part 4 — Troubleshooting and controls

**(a)** Cre-only controls exclude an effect of the Cre knock-in itself on GC B-cell frequency. They do not exclude toxicity from Cre-mediated recombination at floxed sites, reporter insertion effects, incomplete/unequal *Brwd1* recombination or off-target Cre activity.

**(b)** Compare reporter-positive and reporter-negative GC B cells in the same spleen and same GC environment. This controls for systemic antigen exposure, cytokines, animal-to-animal variation and much of the local niche that cannot be matched perfectly between separate mice. Its limitation is that reporter status is only a proxy for *Brwd1* deletion and the two populations may not be exchangeable: Cre activity may correlate with subset identity or cell state.

**(c)** A higher fraction with greater than 2n DNA can reflect more cells entering S phase, but also prolonged S-phase duration, G2/M arrest or endoreduplication/polyploidy. A pulse-chase or mitotic marker plus DNA-content trajectory is needed to distinguish faster cycling from accumulation in a phase.

**(d)** Unchanged total B-cell number argues against a global expansion or loss of the B-cell compartment at the endpoint. Because Cre becomes active around day 4 after immunisation, it does not rule out differences before day 4, altered B-cell activation/GC entry, or redistribution from non-GC to GC states after Cre activation.

**(e)** Counting germinal centres in two-dimensional sections is subject to size/sectioning bias: larger structures are more likely to intersect a section, and one structure can appear in multiple sections. Use a stereological disector/optical fractionator or systematic uniform random sampling across serial sections to estimate total numbers without size bias.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** a cell-autonomous contribution to increased GC B-cell proliferation, with Tfh support and survival/retention as competing explanations.

**(a)** Within the same spleen, reporter-positive GC B cells should have a greater fraction in S/G2/M than reporter-negative GC B cells, after confirming *Brwd1* protein loss in the positive fraction. This comparison is not in Panels 1–5.

**(b)** The same direction of GC B-cell increase in immunised spleen and unimmunised Peyer's patches supports a role for BRWD1 in restraining GC B-cell abundance across two lymphoid contexts, not only the immunisation-induced spleen response. The boundary is that the two contexts differ in antigen exposure and tissue architecture; the result does not establish identical mechanisms or all B-cell populations.

**(c)** The cleanest experiment is a mosaic/competitive setting in which deleted reporter-positive and intact reporter-negative B cells coexist in the same animal and can be compared directly for proliferation, survival and GC retention. If only deleted cells show increased cycling or accumulation, that supports cell autonomy. If both classes change similarly, the effect is likely non-cell-autonomous or driven by the shared environment. The comparison must include direct BRWD1 protein/recombination validation.

## Part 6 — Transfer and limits

**(a)** Cre activation after GC formation allows the experiment to examine BRWD1 function during GC expansion/maintenance rather than initial B-cell development or the earliest GC initiation step. It means the data cannot establish BRWD1's role before day 4 or in the earliest establishment of the GC.

**(b)** In a setting where germinal-centre proliferation is already limited by absent antigen/T-cell help or a distinct developmental programme, deleting BRWD1 may not increase the response because the relevant proliferative machinery is not engaged. This is a mechanistic expectation, not an observation in the card.

**(c)** **Confidence: 35/100** that the increased cycling fraction is a cell-autonomous consequence of BRWD1 loss. The total-GC gate includes about 20% reporter-negative cells, and reporter status is not direct evidence of target-gene deletion in each cell.

**(d)** Sources beyond the data card: none.

---

# Owner answer — Q20

**Question:** questions/Q20.md  
**Question file SHA-256 at draw:** not supplied in the answer template  
**Status:** AI-ASSISTED DRAFT — NOT AN OWNER-AUTHORED ANSWER  
**Date started:** 2026-12-29  
**Date finished:** 2026-12-29  
**Sources used beyond the data card:** none.  
**Attestation:** I cannot truthfully certify the “do not use an AI model” statement. The question/data-card file was read; no reference answer was consulted.

## Part 1 — Define and scope

**(a)** A commercial pathway-analysis tool's “predicted upstream regulator” is an inference from a curated knowledge base linking regulators to target genes. It uses the input gene list and, where supplied, the directions/magnitudes of expression changes, then asks whether the observed pattern resembles known target-gene responses to a regulator. The output is a hypothesis about a regulator that could explain the pattern; it is not a measurement of regulator activity, direct binding or causal necessity. Panel 3 can nominate IL-4 for follow-up, but on its own it carries hypothesis-generating rather than causal evidential weight.

**(b)** Classically, IL-4 is associated with Th2 differentiation and function; Th2 cells are a major CD4 source of IL-4, and IL-4 can reinforce Th2 polarisation. The observation that sits against this expectation is Panel 4: the Th2 fraction within the shrinking CD4 compartment falls with chronic stimulation, and serum Th2 cytokines are lower in xenograft mice receiving chronically stimulated cells.

**(c)** Narrow claim: **during chronic stimulation of this CD19-CAR/CD28 T-cell product, IL-4 is nominated by pathway analysis and intracellular IL-4 production rises significantly in CD8+ cells, but not significantly in CD4+ cells, while the Th2 fraction and serum Th2 cytokines decline.** The data support an association between IL-4 production in the CD8 compartment and the chronic-stimulation state; they do not establish IL-4 as a driver of exhaustion.

## Part 2 — Read the data

**(a)** Transcript abundance and motif accessibility measure different things. *FOS*/*FOSL2* mRNA can fall while chromatin accessibility at AP-1 motifs rises, because accessible motifs do not prove that the corresponding TF proteins are abundant or bound; other AP-1 family members may bind, or the motif may be accessible without occupancy. RNA-seq reports transcript abundance; ATAC/motif analysis reports DNA accessibility and sequence-motif enrichment.

**(b)** Selecting IL-4 because it is the novel fifth candidate, while four other predicted regulators already have published links to exhaustion, introduces novelty/selection bias. The candidate list itself contains several plausible regulators; pursuing the novel one does not mean the other four are false or that IL-4 is the strongest causal explanation. It can inflate the apparent importance of the selected candidate.

**(c)** “Indeterminate” means the pathway tool could not confidently assign an enrichment direction. It therefore does not support a clean distinction between exhaustion and T-helper differentiation/polarisation. The absence of a directional result is not evidence that helper-cell programmes are irrelevant.

**(d)** Serum cytokines in xenograft mice could come from the mouse host's own immune/stromal cells or from the tumour/other host tissues responding to the transferred human cells. A species-specific assay for human versus mouse cytokines, plus mice receiving no human cells or baseline unstimulated human cells, would distinguish sources.

**(e)** A significant rise in CD8 and a non-significant rise in CD4 do not prove that the effect differs statistically between the subsets. The correct test is a direct CD4-versus-CD8 interaction or comparison of the change between subsets, ideally in a paired/mixed model accounting for the shared biological replicate.

## Part 3 — Alternative explanations

1. **IL-4 is a consequence/marker of chronic stimulation rather than a cause of exhaustion.** Prediction: blocking IL-4/IL-4R does not change acquisition of exhaustion-associated markers or function, while IL-4 follows the exhausted state.
2. **IL-4 acts paracrinely on CD8 cells.** CD8 cells produce IL-4 and respond to it, possibly changing their state. Prediction: CD8 cells express functional IL-4 receptor and show an IL-4-dependent signalling response; receptor blockade alters their phenotype.
3. **The association is a pathway-analysis/candidate-list artefact.** IL-4 is selected because it is the only novel member of a list built from differential genes and accessibility, while other regulators or shared target overlaps drive the ranking. Prediction: independent datasets or alternative gene-set construction do not nominate IL-4, or the direction of IL-4 target genes is inconsistent.
4. **IL-4 production reflects altered subset composition/activation rather than exhaustion.** Prediction: after matching CD8 differentiation/activation states, the IL-4 difference becomes small or maps to a distinct subpopulation.
5. **IL-4 originates from a minor cell population and is not the mediator of the bulk programme.** Prediction: single-cell intracellular cytokine/RNA profiling localises IL-4 to a small activated CD8 subset with limited influence on the broader exhaustion programme.

**Ranking:** (1) IL-4 as a consequence/marker — fits the contradictory Th2/CD4 observations and lack of perturbation; (2) CD8-derived paracrine IL-4 — biologically plausible because CD8 production rises, but receptor expression is unmeasured; (3) pathway-analysis selection artefact — plausible because the novel candidate was selected from several predictions; (4) composition/activation shift — plausible given the shrinking CD4 pool; (5) minor-subset production — possible but not measured. The first two cannot be distinguished. The first added measurement should be surface and functional IL-4 receptor expression on CD8 and CD4 subsets, paired with a direct IL-4 signalling readout (for example, downstream phosphorylation) after controlled stimulation. A perturbation of IL-4/IL-4R is then required to test causality.

## Part 4 — Troubleshooting and controls

**(a)** If removal of one predicted regulator has no effect, two explanations remain: (1) the regulator is not required and the software prediction is not causally relevant; or (2) other predicted regulators compensate or act redundantly. Distinguish them by measuring the remaining regulators and testing combinations/epistasis, while confirming that the intended regulator was efficiently removed.

**(b)** A biological replicate most likely represents an independently generated CAR-T product from a different donor or independent manufacturing run, while the two technical replicates are repeated measurements of the same product. Three biological replicates support reproducibility across three independent products/samples, but do not support broad claims across all donors, CAR designs or patient populations.

**(c)** A four-hour antigen-specific stimulation at a fixed 1:5 effector-to-target ratio is a snapshot. It may miss cumulative secretion, cytokine dynamics, exhaustion-associated loss of responsiveness over repeated days, changes at other target ratios, and differences between baseline and chronic stimulation kinetics.

**(d)** A fraction can fall within a population that is itself shrinking because the denominator changes; for example, Th2 cells can be lost faster than other CD4 cells, or total CD4 cells can decline while Th2 absolute numbers remain stable. Report absolute cell counts per unit input/product as well as fractions, ideally with counting beads and viability.

**(e)** Over seven days, cells may undergo normal activation-induced differentiation, expansion, senescence or culture adaptation independent of exhaustion. A time-matched control maintained without chronic antigen stimulation is needed to separate culture-time effects from repeated-antigen effects.

## Part 5 — Hypothesis and decisive experiment

**Top explanation:** IL-4 is presently better supported as a correlate/consequence of chronic stimulation than as an established cause of exhaustion.

**(a)** Selectively neutralising IL-4 or removing IL-4R from CD8 cells should not materially prevent the exhaustion-associated transcriptional/accessibility phenotype if IL-4 is only a consequence. If IL-4 is a driver, receptor blockade should reduce a defined downstream response or alter the exhaustion trajectory relative to isotype/control-treated cells.

**(b)** Recovery of known exhaustion-associated genes and accessibility features supports that the chronic-stimulation model reproduces several established aspects of an exhaustion-like state. It does not validate the novel IL-4 causal claim, because those features and the IL-4 nomination arise from the same dataset and known-feature concordance does not establish the causal role of a newly selected candidate.

**(c)** To establish direct action on CD8 cells, use purified CD8 cells with IL-4R intact versus IL-4R genetically deleted or specifically blocked, then add controlled recombinant IL-4 or co-culture with IL-4-producing CD8 cells. Measure immediate IL-4R signalling and later exhaustion-associated transcription/function. A receptor-dependent response in CD8 cells supports direct action; no response despite verified receptor blockade and adequate positive controls argues against it. A response only in mixed cultures would suggest an indirect intermediary.

## Part 6 — Transfer and limits

**(a)** The finding may transfer in principle that chronic stimulation can alter cytokine production by CD8 cells, but the exact pattern may differ with another costimulatory domain because CD28 and other domains engage distinct signalling, metabolism and differentiation programmes. One cannot generalise the IL-4/CD8 relationship to all CAR designs without matched comparisons.

**(b)** A short-term activation or ex-vivo expansion setting with adequate IL-4 receptor expression and a cytokine environment that supports survival/differentiation could show IL-4 improving T-cell expansion or persistence rather than marking dysfunction. The outcome depends on timing, dose, receptor expression and cell state; the card does not test this setting.

**(c)** **Confidence: 15/100** that IL-4 is a cause rather than a marker of exhaustion in this model. It is nominated computationally, its classical CD4/Th2 pattern moves in the opposite direction, and there is no cytokine/receptor perturbation in the supplied panels.

**(d)** Sources beyond the data card: none.

---
