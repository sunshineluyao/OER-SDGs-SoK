# Author-side review and revision record

**Scope.** The intended publication is an IGHE research report for scholars, education bureaus and teaching practitioners. The review used the NeoVand Nature Research Review workflow for claim-level and visual inspection, and the 2026 NeurIPS Main Track Handbook as a benchmark for sharing research artifacts. This is an editorial and reproducibility assessment. Journal peer review and an institutional legal opinion are outside its scope.

## Findings and implemented changes

| Finding in the incoming edition | Intellectual or practical consequence | Change in this edition and how to check it |
| --- | --- | --- |
| The practical questions could be read as the research questions. | A reader could not relate each finding to its method. | The executive summary, opening matrix and graphical abstract use the same three questions. Table 1 names a distinct method and result for each. Compare analysis/question_method_results.csv and analysis/method_sources.csv. |
| The motivation described rapid production without identifying the missing evidence. | Drafting speed could be mistaken for a learning or maintenance outcome. | The opening contrasts the time to generate a draft with the time to obtain permission, validate unaided learning and identify a steward. Parts I–III progressively explain these decisions and their observable consequences. |
| The original multimedia pathway omitted component-level permissions. | A teacher could treat a publication license as covering its code, data, weights or recordings. | Figure 2a and Tables 3b–3d specify media, stewardship and a legal setting. The sources distinguish open-license grants, teaching exceptions, underlying rights and permission for redistribution. Table 3 distinguishes licensing from delivery and accessibility. |
| A venue name alone gives a reader no practice to transfer. | Geographic examples could turn into unsupported country rankings. | The 12 rows in Table 3e pair media, field, venue or community, location and an action. Each has at least one source. The selection supports learning from documented practices, with no international maturity metric. |
| Claims about learning could inherit findings from adjacent AI tasks. | Task performance during assistance does not establish durable OER learning. | Figure 4 and analysis/rq3_domain_counts.csv distinguish direct and adjacent sources. Three direct syntheses inform learning. The six task-performance sources are adjacent. Part III labels all six research designs as proposals. |
| The institute link originally had little analytical content. | A thematic citation would not guide the next research decision. | Appendix G connects the institute’s working groups, listed research and public sharing with decisions in the SoK. Six registered reports map to proposed observations, with stable title links. Gallery maps G1 and G2 show both scales. |
| Two institutional web pages disagree with DOI registration on title and author. | Readers could attribute evidence to the wrong author. | Preserve the displayed and title-matched identifiers in separate columns. Use report-title pages for Zhang and Santoso. Crossref .005 records Santoso and .006 records Zhang. The publisher displays them in the other order. A frozen two-source comparison can be replayed in scripts/reconcile_ighe.py. |
| A software license at the root could be misread as a blanket license. | A downstream user could redistribute an excluded component. | Scope MIT to original code. Maintain per-file icon sources, credits, license and modification notes. Retain font terms and the archived teaching-data attribution. The Space ships the same credits. |
| The manuscript and release needed cross-format verification. | A figure or demo could silently display a different version of a finding. | Test native table cells against CSV, rebuild nine vector figures and 21 tables, open the 30 editable drawings in the diagrams.net engine, compare the text fingerprint of every PDF page, validate zip manifests and the exact PDF companion, and exercise the Space at desktop and mobile sizes. |
| Two Schema.org resources initially shared an internal identifier. | A software lookup could conflate learning-resource and dataset metadata. | Assign SCHEMA to LearningResource and SCHDATA to Dataset. The release tests uniqueness across all 178 bibliography entries. |

## Visual and source checks

The graphical abstract was inspected as a vector export and a printed page. Directional arrows connect the three results, with intellectual contribution and audience uses below them. Figure 1 encodes historical period and institutional role. Figure 2 plots the two archived Oceania series using separate point shapes and line styles. Figure 2a distinguishes component, steward and location. Figure 3 shows the feedback return, Figure 4 marks evidence types with letters, and Figure 5 separates six research directions into three purposes. Figures G1 and G2 preserve the distinction between an IGHE finding and the observation this report proposes to collect. The new glossary tables use the same native Word and vector formats. All 21 tables were exported through diagrams.net and the six glossary pages were checked in the print PDF.

The structured reference, effect, and source registers preserve the author’s selection and interpretations. Programmatic tests check keys, numbering and outputs. Targeted source inspection covered the new methods, licensing, venue and IGHE identity records. The review did not independently read every full text in the bibliography or repeat the original search from an exhaustive screening log.

## Hosting and archival status

The NeurIPS handbook encourages long-term dataset preservation, a persistent identifier, machine-readable metadata, and an explicit account of licenses and access restrictions. This release supplies a public versioned software repository, an upload-ready static Space, the data availability record, a Schema.org Dataset description and component notices. The returned Space package can be hosted independently. Its runtime requires no account keys or paid service.

The new curated evidence registers have no assigned archive DOI. The archived Software Carpentry source has its own DOI, as do the six IGHE lab works. They identify those source works. A future deposit of this edition’s registers with an institutional archive or general-purpose research repository would provide a citable preservation record for this edition. GitHub and the packaged Space currently provide distribution.

[Review workflow](https://github.com/NeoVand/nature-review-skill/blob/main/README.md) · [2026 handbook, Code and Data Submission and Data Guidelines](https://neurips.cc/Conferences/2026/MainTrackHandbook) · [NeurIPS checklist](https://neurips.cc/public/guides/PaperChecklist) · [Code submission guide](https://neurips.cc/public/guides/CodeSubmissionPolicy) · [Dataset metadata](https://schema.org/Dataset) · [Scientific Data repository guidance](https://www.nature.com/sdata/policies/repositories).

## Final publication copyedit

The argument now follows the documented lesson from release to adaptation and distinguishes that public handoff from a measured student outcome. The eight production steps use bold, short run-in titles with regular-weight explanations and citations. New editable illustrations identify research questions, practical users and production roles. The citation check covers each numbered reference and its uses in the narrative and tables. [Audit and corrections](CITATION-AUDIT.md) · [Text changes](copyedit-changes.csv)

## Reader edition

Appendix H connects 42 definitions to the decisions a scholar, policymaker, teacher, student or community partner might make. The same table rows generate the GitHub and Atlas glossaries. Rebuild the source audit to see the exact citation locations, DOI checks and limits on reading the underlying documents.
