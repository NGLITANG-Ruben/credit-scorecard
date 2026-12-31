# Data dictionary

## Business problem
A bank receives credit applications. Using the information known at application time,
we estimate the probability that the applicant will default, then support a decision:
accept, review or reject.

## Variables
| Variable | Meaning | Type |
|---|---|---|
| status | Status of the checking account | categorical |
| duration | Credit duration in months | numeric |
| credit_history | Repayment history of previous or concurrent credits | categorical |
| purpose | Purpose of the credit | categorical |
| amount | Credit amount (transformed values, originally DM) | numeric |
| savings | Applicant's savings | categorical |
| employment_duration | Time with current employer | ordinal |
| installment_rate | Installments as a share of disposable income | ordinal |
| personal_status_sex | Combined sex and marital status | categorical |
| other_debtors | Co-debtor or guarantor | categorical |
| present_residence | Years at current residence | ordinal |
| property | Most valuable property | ordinal |
| age | Age in years | numeric |
| other_installment_plans | Installment plans with other providers | categorical |
| housing | Type of housing | categorical |
| number_credits | Number of credits at this bank | ordinal |
| job | Job quality level | ordinal |
| people_liable | Number of financial dependents | binary |
| telephone | Landline registered in applicant's name | binary |
| foreign_worker | Foreign worker | binary |
| bad | Target: 1 = default, 0 = good | binary |

## Limitations
- Old data (1973 to 1975), from southern Germany.
- Only 1,000 applications.
- Bad credits are heavily oversampled.
- Excluded from the model: personal_status_sex and foreign_worker (sensitive).

## Source
South German Credit (UPDATE), UCI Machine Learning Repository, CC BY 4.0.
https://doi.org/10.24432/C5QG88