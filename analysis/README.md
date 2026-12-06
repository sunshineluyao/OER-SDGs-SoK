# Trace the three research questions

How can communities draw on the history of open education to share, adapt and sustain resources that support learning across disciplines and countries in the age of generative AI? The historical comparison identifies what people shared. The production study follows those materials into a lesson. The evidence map asks what we still need to learn from the next classroom.

Table 1 in the report corresponds to question_method_results.csv. The method_sources.csv register identifies the published sources behind the historical analysis, multimedia synthesis, evidence map and prospective study designs.

| Question | Unit of analysis | Files and interpretation |
| --- | --- | --- |
| RQ1. How did the ecosystem evolve? | Seventeen dated institutional milestones and one study of open practice | rq1_period_register.csv assigns each record to one of four periods. The dates identify documented events. The period boundaries organize the historical comparison. |
| RQ2. How do people make and sustain multimedia OER? | Sixteen public records across eight media formats | rq2_model_basis.csv records the interpretation of Camilleri et al.’s published OER cycle. rq2_stage_evidence.csv joins the model to observed handoffs. rq2_format_stage_matrix.csv shows where each format has a documented example. A record can illustrate several stages. Stage 1 draws on the prior model. |
| RQ3. What remains open for the future of education? | Eighteen selected works, comprising six direct OER works and twelve adjacent works | rq3_domain_counts.csv counts assigned codes for learning, task performance, human agency and cross-setting reuse. The underlying records and coding boundaries are in ../data/evidence_use_matrix.csv. A work can inform several domains. An empty cell records no assigned source in this selection. |

From the root of the extracted companion, run the following with Python 3.

```sh
python analysis/reproduce_mappings.py --out rebuilt
```

This recreates the four derived CSVs from the documented source registers and the RQ2 model interpretation. It uses the Python standard library. The qualitative interpretations and six future research priorities are explained in the report.

The separate rights_taxonomy.csv and venue_clusters.csv describe 12 media categories, four disciplinary settings and four legal settings. ighe_doi_comparison.csv reconciles the six lab report titles. open_question_crosswalk.csv links each proposed test to a decision the taxonomy leaves open. These registers contain qualitative coding, and preserve the public URLs behind each judgment.

References 184–191 in method_sources.csv link the recent methods literature to individual decisions. Bartels et al. illustrate evaluation of a classification in a different sector. Kozakiewicz et al. explain what readers need to know about updates to an online evidence map. Each study’s role is recorded separately from the 18 educational works.
