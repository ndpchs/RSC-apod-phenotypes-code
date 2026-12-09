from config_locations_etc import *
from decimal import Decimal


def read_snomed_usage_files():
    counts = {}
    for filename in (NON_MEDS_USAGE, MEDS_USAGE):
        for line in open(filename).readlines()[1:]:
            f = line.split()
            if filename == NON_MEDS_USAGE:  # files have slightly different formats
                usage, snomed_concept_id, fsn = line.split("\t")
            else:
                usage, snomed_concept_id = line.split()
            counts[snomed_concept_id.strip()] = int(usage.strip())
    return counts


def calculate_codelist_code_usage(codelists=None, counts=None):
    usage_pc_by_codelist_dict = {}
    total_counts_by_codelist_dict = {}
    for codelist_id, codelist in codelists.items():
        total_count = 0
        for expansion_item in codelist.expansion:
            concept_id = expansion_item["concept_id"]
            count = counts.get(concept_id, 0)
            # print(concept_id, count)
            total_count += count
        # usage_pc_by_codelist_dict[codelist_id] = {}
        for expansion_item in codelist.expansion:
            concept_id = expansion_item["concept_id"]
            count = counts.get(concept_id, 0)
            
            # EMIS concepts have no usage data, set to -1 (will display as N/A)
            if expansion_item.get("active_status") == "NULL":
                expansion_item["usage_pc"] = -1
            else:
                if total_count != 0:
                    usage_pc = (100.0 * count) / total_count
                else:
                    print(f"Total counts = 0 for codelist {codelist_id}")
                    usage_pc = 0
                expansion_item["usage_pc"] = Decimal(str(usage_pc)).quantize(
                    Decimal("0.01")
                )
            # usage_pc_by_codelist_dict[codelist_id][concept_id] = Decimal(
            #     str(usage_pc)
            # ).quantize(Decimal("0.01"))
    return usage_pc_by_codelist_dict
