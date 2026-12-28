# Semantic design recovered from project records

This is a design record, not an executable replacement for the missing final YAML.

## Entity grain
| Source | Intended grain | Identifier |
| --- | --- | --- |
| APPLICATIONS | One application to one requisition | APPLICATION_ID |
| CANDIDATES | One candidate profile | CANDIDATE_ID |
| REQUISITIONS_CLEAN | One requisition | REQ_ID |
| OFFERS_CLEAN | One offer | OFFER_ID; verify uniqueness before declaring a key |
| STAGE_HISTORY | One recorded stage episode | No unique key established |

A candidate may submit multiple applications. CANDIDATE_ID must not be declared unique in APPLICATIONS merely because a particular demo dataset happens to have one application per candidate. APPLICATION_ID in OFFERS_CLEAN is a link to the application; it is not automatically the offer's unique identifier. There is no AUTHOR_ID field in the supplied schema.

## Join paths
- APPLICATIONS.CANDIDATE_ID → CANDIDATES.CANDIDATE_ID
- APPLICATIONS.REQ_ID → REQUISITIONS_CLEAN.REQ_ID
- OFFERS_CLEAN.APPLICATION_ID → APPLICATIONS.APPLICATION_ID
- STAGE_HISTORY.APPLICATION_ID → APPLICATIONS.APPLICATION_ID

Multiple stage episodes and potentially multiple offers can multiply rows after joins. Aggregate each metric at its appropriate grain; do not count joined detail rows as applications.

## Business definitions
- Application count: distinct APPLICATION_ID from APPLICATIONS.
- Applicant count: distinct CANDIDATE_ID represented in APPLICATIONS; differs conceptually from total profiles.
- Candidate count: distinct CANDIDATE_ID from CANDIDATES.
- Offer count: distinct OFFER_ID.
- Accepted offer count: distinct OFFER_ID where ACCEPTED is true.
- Offer acceptance rate: accepted offers / offers with a recorded non-null ACCEPTED decision × 100. This is a decided-offer denominator; pending offers must be distinguished. Historical total 33/46 is consistent with 71.739130%, but original null distribution must be rechecked.
- Hired application count: applications whose recorded STATUS is Hired. Offer acceptance is not equivalent to a completed hire.
- Requisition count: distinct REQ_ID; filled requisitions have STATUS Filled.
- Stage application count: distinct applications with a historical stage record.
- Stage record count: stage episodes, including repeat visits if recorded.

CURRENT_STAGE and application STATUS represent the latest recorded state; STAGE_HISTORY represents past episodes. Requisition STATUS is a separate business attribute. TARGET_DAYS_TO_FILL is a target, not actual duration. Date filtering must specify which date anchors the analysis.

## Model review takeaways
Automatically generated descriptions and keys require business review. A syntactically valid semantic view does not establish analytical correctness. "Best recruiter" is ambiguous: ask which metric and time scope before ranking. Historical tests showed the model did not reliably ask for this clarification.
