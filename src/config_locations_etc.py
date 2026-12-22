import os

ROOT_DIR=os.environ["ROOT_DIR"]+"/"

#FROM_ORCHID_DIR = ROOT_DIR + "files_from_orchid/files_from_orchid_10sep26/files_from_orchid_10sep26/"
FROM_ORCHID_DIR = ROOT_DIR + "files_from_orchid/codelists_18nov2027/codelists_18nov2027/"
CODELIST_EXPANSIONS_NON_MEDS = FROM_ORCHID_DIR + "flat_lists_non_meds.tsv"
CODELIST_EXPANSIONS_MEDS = FROM_ORCHID_DIR + "flat_lists_meds.tsv"
CODELIST_DEFINITIONS_NON_MEDS = FROM_ORCHID_DIR + "logical_defns_non_meds.tsv"
CODELIST_DEFINITIONS_MEDS = FROM_ORCHID_DIR + "logical_defns_meds.tsv"
CODELIST_DEFINITIONS_LAST_UPDATED_DATES = FROM_ORCHID_DIR + "logical_defns_last_updated_dates.tsv"

# RSC_IMAGE_FILENAME = "rsc_image.png"
# RSC_IMAGE_FILENAME = "white_background_RSC_image.png"
RSC_IMAGE_FILENAME = "repository_logo.png"
SHARED_CSS_FILENAME = "shared.css"

# NB if update dates, make sure update help info
CODE_USAGE_DIR = ROOT_DIR + "open_source_code_usage/"
MEDS_USAGE = CODE_USAGE_DIR + "EPD_SNOMED_202608_counts.txt"
MEDS_USAGE_HISTORIC = CODE_USAGE_DIR + "EPD_SNOMED_202011_and_202608_counts.txt"
NON_MEDS_USAGE = CODE_USAGE_DIR + "SNOMED_code_usage_processed_2025-26.txt"
NON_MEDS_USAGE_HISTORIC = CODE_USAGE_DIR + "SNOMED_code_usage_processed_2011-26.txt"


AUTHORING=os.environ["AUTHORING"]+"/"
PHENOTYPE_LIST = AUTHORING + "/phenotypes_to_publish.txt"
SNOMED_RELEASE_IDENTIFIER_FILE = AUTHORING + "/snomed_release_identifier.txt"
PHENOTYPE_DESCRIPTIONS_DIR = AUTHORING + "phenotypes/"
CODELIST_DESCRIPTIONS_DIR = AUTHORING + "codelists/"
DOCS_DIR = AUTHORING + "docs/"

OUTPUT_STAGING_ROOT_DIR = os.environ["OUTPUT_STAGING_ROOT_DIR"]+"/"
PHENOTYPES_OUTPUT_INDEX = OUTPUT_STAGING_ROOT_DIR + "phenotypes_index.html"
PHENOTYPES_OUTPUT_DESCRIPTIONS_DIR = OUTPUT_STAGING_ROOT_DIR + "phenotypes/"
CODELISTS_OUTPUT_INDEX = OUTPUT_STAGING_ROOT_DIR + "codelists_index.html"
CODELISTS_OUTPUT_DESCRIPTIONS_DIR = OUTPUT_STAGING_ROOT_DIR + "codelists/"
DOCS_OUTPUT_DIR = OUTPUT_STAGING_ROOT_DIR + "docs/"
DOCS_OUTPUT_INDEX = DOCS_OUTPUT_DIR + "index.html"
CODELISTS_OUTPUT_FOR_DOWNLOAD_DIR = OUTPUT_STAGING_ROOT_DIR + "codelists_for_download/"

DATA_FOR_POWER_BI_DIR = os.environ["DATA_FOR_POWER_BI_DIR"]+"/"
DATA_EXTRACTION_FILES_DIR = os.environ["DATA_EXTRACTION_FILES_DIR"]+"/"

#CODELIST_TAGS = ["ARI","acute","chronic","dem","meds"]
#PHENOTYPE_TAGS = ["ARI", "acute", "chronic", "demog", "disease", "meas", "meds", "vacc", "VPD"]
PHENOTYPE_TAGS_DICT = {
    "ARI":"Acute respiratory infections", 
    "acute":"Acute dieases",
    "chronic": "Chronic dieases",
    "demog":"Demographic and other factors, including BMI, smoking status etc",
    "disease":"Both acute and chronic diseases",
    "meas":"Phenotypes associated with recording measurements",
    "meds":"Phenotypes associated with medications", 
    "vacc":"Phenotypes associated with vaccines and vaccinations", 
    "VPD": "Vaccine preventable diseases",
}