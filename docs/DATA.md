# What the data represent

This systematization of knowledge uses a purposive documentary corpus. The input records support comparisons of historical development, production handoffs, permission decisions and cited evidence. Each reference has a stable key, URL, source locator, year and interpretation limit. The historical evidence concerns 1999–2025 and the bounded documentary updates are dated in data/search_notes.json.

| Input | Unit and coverage | How to interpret it |
| --- | --- | --- |
| milestone_register.csv | 17 events, supplemented by one 2017 empirical study in the period analysis | Four analytical periods organize documented changes. They do not measure causal effects or national adoption. |
| public_case_register.csv | 16 records across eight production formats | Several records may illustrate one stage, and one record may illustrate several stages. |
| evidence_use_matrix.csv | 6 direct OER and 12 adjacent sources | A blank cell means no assigned evidence in the selected set. Outcomes, designs and contexts differ across studies. |
| rights-taxonomy.json and venue-clusters.json | 12 media categories, four disciplines, four settings and 12 venue examples | Each row is a documented decision or transferable practice. Inspect the specific asset and its terms for a real release. |
| queried/ | Six local report records plus the corresponding Crossref metadata | Registry and publisher fields are separately retained. Cached source data include only factual fields. |
| reported_effect_estimates.csv | Estimates as reported in identified prior studies | Consult each source for its population, design and unit. The SoK does not pool these estimates. |
| gapminder_gdp_oceania.csv | Two country rows × 12 years in the archived teaching extract | Only this public teaching extract is used in the worked plotting example. |

| glossary.csv | 42 terms, their definitions, uses and source keys | Six categories appear in Appendix H and the public Atlas. |
| source-route-observations.json | Cited and evidence addresses, response observations, DOI metadata and claim checks | A working address and an identified publication answer different questions from a reading of the source passage. |

### Collection and access

The original discovery used purposive seeds, citation tracing and targeted verification. The retained query log is partial. Replaying the complete historical discovery and screening process is therefore unavailable. The included code exactly replays the frozen analyses and provides fresh retrieval of the DOI, publisher and teaching-data sources. No private course artifact, student data or third-party journal or IGHE report full text is included.

Use `python scripts/query_sources.py` to print each source key and URL. Add `--key MDL` to retrieve one record from the frozen catalog. `--refresh build/live-YYYY-MM-DD` rechecks the six publisher landing pages, the live Crossref prefix and the pinned Gapminder file. Retain the old inputs, compare both snapshots and inspect any changed source before updating an interpretation.

The root code license, scholarly publication terms, source links and individual asset notices are described in THIRD_PARTY.md. The open-data component is a documented research register. The Git release supplies a revision identifier. An independent archive DOI for these registers has not been assigned.

### Checking citation sources today

To request the evidence URL recorded for one item, run `python scripts/refresh_citations.py --key CU25 --out build/live-citation.json`. The `--all` option requests all 194 records with four parallel requests. The output records response status, final URL, available title, date and a checksum of the complete response or a labeled four-megabyte prefix. Inspect the cited passage before revising an interpretation. An HTTP response alone does not establish that a claim is supported.

### City examples in the Atlas

The map joins eight documented institutions to seven media rows in the venue register. Five additional media rows have international examples. The two videotutorial institutions share a media row. The city is a locator for the participating institution. Each broad disciplinary assignment identifies the practice illustrated in this edition. GeoNames city coordinates are rounded to two decimals. Run `python scripts/check_map.py` to check the entries offline, or add `--refresh` to compare the frozen coordinates with the current GeoNames city file. The Natural Earth fallback outline has a pinned source and file hash. [Map records](../data/atlas-locations.json) · [Outline receipt](../data/map-basemap.json) · [Attribution](../space/CREDITS.md)
