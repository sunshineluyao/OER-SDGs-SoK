# Citation audit · 6 December 2026

The report uses 191 numbered references. The register traces 767 linked citation numbers in the narrative and native tables to their bibliography entries. A group such as [1, 2] counts as two occurrences. Figure captions set in Word are included. Links to materials and licenses in the credit notices are documented in the separate, component-level rights register.

[Download the citation register](citation-audit.csv) · [View the publication edits](copyedit-changes.csv) · [Inspect component credits](../data/asset_credits.csv)

## Reading an entry

- **Location.** The report number, source key and section or table identify where the work is cited.
- **Evidence.** The locator identifies the relevant episode, policy, method, dataset or study. The interpretation column records what the item can support in this synthesis.
- **Identity.** The last columns give the observed title, verification route and a source URL. The records distinguish registry metadata, direct page or file retrieval, an indexed passage and an institutional catalogue. These routes answer different questions. A registry can identify a work even when its full text is unavailable.
- **Access.** For 164 records, the checked page, file or API returned a usable record directly. The other 27 specify the alternative route used, such as an indexed issuing-body page, the conference paper or a repository record. The register describes what could be inspected on the review date. Site availability and license notices can change.

## Corrections and unresolved source differences

The report now uses page or catalogue titles for UNESCO-UNEVOC, the MIT OpenCourseWare launch, Kawachi’s TIPS framework, the OpenD/I event rules and the Remotion subtitle documentation. The Zenodo integration guide and Europeana rights statements have current source links. For ACM author license choice, the citation now points to the publisher’s *Author Rights and Process* section, p. 9 of its open-access brochure. That policy still requires an adopter to check the notice on the individual paper.

Four citation clusters in the production chapter were tightened. The lesson-design example now cites the plotting activity and MacDonald’s review of asynchronous learning. The assembly step cites the archived edition and underlying data. The pilot step cites PhET’s design process and Davies on feedback literacy. The maintenance step cites the public correction, OpenStax’s preface and Zenodo’s archiving guidance.

Two IGHE title pages disagree with Crossref on the assignment of DOI suffixes .005 and .006. The publication cites both works by title and links each title page. For the Software Carpentry case, Innovations for Poverty Action’s credit establishes the adaptation. The source edition used to draw Figure 2 is independently identified by its archive. Cukurova’s article appeared online in 2024 and in the journal’s March 2025 issue. The report uses the issue year. [IGHE comparison](../analysis/ighe_doi_comparison.csv)

The executive summary cites Aghion and Howitt for their theory of creative destruction, ACM for Berners-Lee’s contribution, and CERN for its release of Web software. The closing classroom example draws separately on Confucius and Dewey. Readers of the two-page summary can follow its citation numbers directly to the original sources.

## Rebuild the check

Run `python scripts/check_citations.py` from the repository root. The script reads the editable manuscript, compares every numbered marker and link target, checks the URLs in the bibliography, then combines the results with the saved source observations. It writes `build/citation-audit.csv`. The main reproduction command compares this rebuilt file with the published register. To inspect an item independently, open its evidence URL and consult the indicated passage or record.
