"""TS (Trial Summary) for CDISCPILOT01.

The tumor domains are synthetic additions to the CDISC Pilot population, so TS describes
the source study (same STUDYID, arms and drug as DM and EX). Values are adapted from the
PHUSE TestDataFactory TS (as in P1), updated to SDTMIG 3.4 and CT 2026-09-25.
PCLAS is not submitted: xanomeline has no established pharmacologic class.
SNOMED and UNII codes have no TSVCDVER: the dictionary release is not checked here.

Run from project root: python python/trial_summary.py
"""
from pathlib import Path

import pandas as pd
import pyreadstat

OUT = Path("data/derived/sdtm/ts.xpt")
CT_VER = "2026-09-25"

# TSPARMCD, TSPARM, TSVAL, CDISC code
CDISC = [
    ("ADAPT", "Adaptive Design", "N", "C49487"),
    ("ADDON", "Added on to Existing Treatments", "N", "C49487"),
    ("DOSFRQ", "Dosing Frequency", "QD", "C25473"),
    ("DOSU", "Dose Units", "mg", "C28253"),
    ("EXTTIND", "Extension Trial Indicator", "N", "C49487"),
    ("HLTSUBJI", "Healthy Subject Indicator", "N", "C49487"),
    ("INTMODEL", "Intervention Model", "PARALLEL", "C82639"),
    ("INTTYPE", "Intervention Type", "DRUG", "C1909"),
    ("ONGOSIND", "Ongoing Study Indicator", "N", "C49487"),
    ("PDPSTIND", "Pediatric Postmarket Study Indicator", "N", "C49487"),
    ("PDSTIND", "Pediatric Study Indicator", "N", "C49487"),
    ("PIPIND", "Pediatric Investigation Plan Indicator", "N", "C49487"),
    ("RANDOM", "Trial is Randomized", "Y", "C49488"),
    ("RDIND", "Rare Disease Indicator", "N", "C49487"),
    ("ROUTE", "Route of Administration", "TRANSDERMAL", "C38305"),
    ("SEXPOP", "Sex of Participants", "BOTH", "C49636"),
    ("STYPE", "Study Type", "INTERVENTIONAL", "C98388"),
    ("TBLIND", "Trial Blinding Schema", "DOUBLE BLIND", "C15228"),
    ("TCNTRL", "Control Type", "PLACEBO", "C49648"),
    ("TINDTP", "Trial Intent Type", "TREATMENT", "C49656"),
    ("TPHASE", "Trial Phase Classification", "PHASE II TRIAL", "C15601"),
    ("TTYPE", "Trial Type", "SAFETY", "C49667"),
    ("TTYPE", "Trial Type", "EFFICACY", "C49666"),
    ("TTYPE", "Trial Type", "PHARMACOKINETIC", "C49663"),
]

# TSPARMCD, TSPARM, TSVAL, TSVALCD, TSVCDREF
OTHER = [
    ("ACTSUB", "Actual Number of Subjects", "254", "", ""),
    ("AGEMIN", "Planned Minimum Age of Subjects", "P50Y", "", ""),
    ("DCUTDESC", "Data Cutoff Description", "Interim Analysis Data Cutoff Date", "", ""),
    ("DCUTDTC", "Data Cutoff Date", "2015-03-31", "", ""),
    ("DOSE", "Dose per Administration", "54", "", ""),
    ("DOSE", "Dose per Administration", "81", "", ""),
    ("FCNTRY", "Planned Country of Investigational Sites", "USA", "USA", "ISO 3166"),
    ("INDIC", "Trial Disease/Condition Indication", "Alzheimer's disease", "26929004", "SNOMED"),
    ("LENGTH", "Trial Length", "P26W", "", ""),
    ("NARMS", "Planned Number of Arms", "3", "", ""),
    ("NCOHORT", "Number of Groups/Cohorts", "3", "", ""),
    ("OBJPRIM", "Trial Primary Objective",
     "To determine if there is a statistically significant relationship between the change "
     "in both ADAS-Cog and CIBIC+ scores, and drug dose (0, 50 cm2 [54 mg], and 75 cm2 [81 mg])", "", ""),
    ("OBJPRIM", "Trial Primary Objective", "To document the safety profile of the xanomeline TTS.", "", ""),
    ("OBJSEC", "Trial Secondary Objective",
     "To assess the dose-dependent improvement in behavior. Improved scores on the Revised "
     "Neuropsychiatric Inventory (NPI-X) will indicate improvement in these areas.", "", ""),
    ("OBJSEC", "Trial Secondary Objective",
     "To assess the dose-dependent improvements in activities of daily living. Improved scores on "
     "the Disability Assessment for Dementia (DAD) will indicate improvement in these areas.", "", ""),
    ("OBJSEC", "Trial Secondary Objective",
     "To assess the dose-dependent improvements in an extended assessment of cognition that "
     "integrates attention/concentration tasks. The ADAS-Cog (14) will be used for this assessment.", "", ""),
    ("OBJSEC", "Trial Secondary Objective",
     "To assess the treatment response as a function of Apo E genotype.", "", ""),
    ("OUTMSPRI", "Primary Outcome Measure",
     "Evaluate the efficacy and safety of transdermal xanomeline, 50cm2 and 75cm2, and placebo in "
     "subjects with mild to moderate Alzheimer's disease.", "", ""),
    ("PLANSUB", "Planned Number of Subjects", "300", "", ""),
    ("REGID", "Registry Identifier", "NCT00987090", "NCT00987090", "ClinicalTrials.gov"),
    ("TDIGRP", "Diagnosis Group", "Alzheimer's disease", "26929004", "SNOMED"),
    ("SDTIGVER", "SDTM IG Version", "3.4", "", ""),
    ("SDTMVER", "SDTM Version", "2.0", "", ""),
    ("SENDTC", "Study End Date", "2015-03-05", "", ""),
    ("SPONSOR", "Clinical Study Sponsor", "CDISC", "", ""),
    ("SSTDTC", "Study Start Date", "2012-07-06", "", ""),
    ("STOPRULE", "Study Stop Rules",
     "Last patient completed last visit or sponsor decided to discontinue study", "", ""),
    ("THERAREA", "Therapeutic Area", "NEUROLOGY", "", ""),
    ("TITLE", "Trial Title",
     "Safety and Efficacy of the Xanomeline Transdermal Therapeutic System (TTS) in Patients "
     "with Mild to Moderate Alzheimer's Disease", "", ""),
    ("TRT", "Investigational Therapy or Treatment", "Xanomeline", "9ORI6L73CJ", "UNII"),
]

LABELS = {
    "STUDYID": "Study Identifier", "DOMAIN": "Domain Abbreviation", "TSSEQ": "Sequence Number",
    "TSPARMCD": "Trial Summary Parameter Short Name", "TSPARM": "Trial Summary Parameter",
    "TSVAL": "Parameter Value", "TSVALNF": "Parameter Value Null Flavor", "TSVALCD": "Parameter Value Code",
    "TSVCDREF": "Name of the Reference Terminology", "TSVCDVER": "Version of the Reference Terminology",
}


def build():
    rows = [(p, n, v, c, "CDISC CT", CT_VER) for p, n, v, c in CDISC]
    rows += [(p, n, v, c, r, "") for p, n, v, c, r in OTHER]
    ts = pd.DataFrame(rows, columns=["TSPARMCD", "TSPARM", "TSVAL", "TSVALCD", "TSVCDREF", "TSVCDVER"])
    ts = ts.sort_values("TSPARMCD", kind="stable").reset_index(drop=True)
    ts.insert(0, "STUDYID", "CDISCPILOT01")
    ts.insert(1, "DOMAIN", "TS")
    ts.insert(2, "TSSEQ", ts.groupby("TSPARMCD").cumcount() + 1.0)
    ts.insert(6, "TSVALNF", "")
    agemax = {"STUDYID": "CDISCPILOT01", "DOMAIN": "TS", "TSSEQ": 1.0, "TSPARMCD": "AGEMAX",
              "TSPARM": "Planned Maximum Age of Subjects", "TSVALNF": "PINF"}
    ts = pd.concat([ts, pd.DataFrame([agemax])], ignore_index=True).fillna("")
    ts = ts.sort_values("TSPARMCD", kind="stable").reset_index(drop=True)
    return ts


def main():
    ts = build()
    assert not ts.duplicated(["TSPARMCD", "TSSEQ"]).any()
    assert (ts.TSVAL.str.len() <= 200).all()
    assert list(ts.columns) == list(LABELS)
    pyreadstat.write_xport(ts, OUT, table_name="TS", file_label="Trial Summary",
                           column_labels=list(LABELS.values()), file_format_version=5)
    print(f"ts: {len(ts)} records")


if __name__ == "__main__":
    main()
