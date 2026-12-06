# Trace the three research questions

Table 1 in the report corresponds to question_method_results.csv. The method_sources.csv register identifies the published sources behind the historical analysis, multimedia synthesis, evidence map and prospective study designs.

| Question | Unit of analysis | Files and interpretation |
| --- | --- | --- |
| RQ1. How did the conditions for reuse change? | Seventeen dated institutional milestones and one study of open practice | rq1_period_register.csv assigns each record to one of four periods. The dates identify documented events. The period boundaries organize the historical comparison. |
| RQ2. Which decisions recur or vary by format? | Sixteen public records across eight media formats | rq2_model_basis.csv records the interpretation of Camilleri et al.’s published OER cycle. rq2_stage_evidence.csv joins the model to observed handoffs. rq2_format_stage_matrix.csv shows where each format has a documented example. A record can illustrate several stages. Stage 1 draws on the prior model. |
| RQ3. Which claims have direct OER evidence? | Eighteen selected works, comprising six direct OER works and twelve adjacent works | rq3_domain_counts.csv counts assigned codes for learning, task performance, human agency and cross-setting reuse. The underlying records and coding boundaries are in ../data/evidence_use_matrix.csv. A work can inform several domains. An empty cell records no assigned source in this selection. |

From the root of the extracted companion, run the following with Python 3.

```sh
python analysis/reproduce_mappings.py --out rebuilt
```

This recreates the four derived CSVs from the documented source registers and the RQ2 model interpretation. It uses the Python standard library. The qualitative interpretations and six future research priorities are explained in the report.

The separate rights_taxonomy.csv and venue_clusters.csv describe 12 media categories, four disciplinary settings and four legal settings. ighe_doi_comparison.csv reconciles the six lab report titles. open_question_crosswalk.csv links each proposed test to a decision the taxonomy leaves open. These registers contain qualitative coding, and preserve the public URLs behind each judgment.
