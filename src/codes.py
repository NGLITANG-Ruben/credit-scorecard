"""Human-readable labels for the categorical codes (from codetable.txt)."""

def numbered(labels, start=1):
    return dict(enumerate(labels, start))

LABELS = {
    "status": numbered(["no checking account", "< 0 DM", "0 to < 200 DM",
                        ">= 200 DM or salary for 1+ year"]),
    "credit_history": numbered(["past payment delays", "critical account / other credits",
                                "no credits or all repaid", "existing credits repaid so far",
                                "all credits at this bank repaid"], start=0),
    "purpose": numbered(["others", "new car", "used car", "furniture/equipment",
                         "radio/TV", "domestic appliances", "repairs", "education",
                         "vacation", "retraining", "business"], start=0),
    "savings": numbered(["unknown or none", "< 100 DM", "100 to < 500 DM",
                         "500 to < 1000 DM", ">= 1000 DM"]),
    "employment_duration": numbered(["unemployed", "< 1 year", "1 to < 4 years",
                                     "4 to < 7 years", ">= 7 years"]),
    "installment_rate": numbered([">= 35%", "25 to < 35%", "20 to < 25%", "< 20%"]),
    "other_debtors": numbered(["none", "co-applicant", "guarantor"]),
    "present_residence": numbered(["< 1 year", "1 to < 4 years", "4 to < 7 years",
                                   ">= 7 years"]),
    "property": numbered(["unknown or none", "car or other",
                          "savings agreement / life insurance", "real estate"]),
    "other_installment_plans": numbered(["bank", "stores", "none"]),
    "housing": numbered(["for free", "rent", "own"]),
    "number_credits": numbered(["1", "2-3", "4-5", "6 or more"]),
    "job": numbered(["unemployed / unskilled non-resident", "unskilled resident",
                     "skilled employee", "manager / self-employed / highly qualified"]),
    "people_liable": numbered(["3 or more", "0 to 2"]),
    "telephone": numbered(["no", "yes"]),
}