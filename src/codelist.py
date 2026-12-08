import re, sys

from read_and_parse import (
    parse_description_for_title,
    parse_description_for_brief_description,
    parse_description_for_section,
)

from config_locations_etc import *


class Codelist:
    __slots__ = [
        "id",
        "id_for_sorting",
        "raw_description",
        "title",
        "phenotypes_used_in",
        "brief_description",
        "notes",
        "tags",
        "logical_definition",
        "logical_definition_version",
        "expansion",
        "description_fullpath",
        "logical_definition_fullpath",
        "expansion_fullpath",
    ]

    def __init__(self, codelist_id=None, codelist_raw_description=None):
        self.id = codelist_id
        self.id_for_sorting = int(re.sub(r"RSC-C", "", self.id))
        self.raw_description = codelist_raw_description
        self.title = ""
        self.brief_description = ""
        self.tags=[]
        self.phenotypes_used_in = []
        self.expansion = []
        self.logical_definition = {
            "includes_plus_descs": [],
            "includes_just_concept": [],
            "excludes_plus_descs": [],
            "excludes_just_concept": [],
            "meds": {("All", "A", "NULL"): [], ("All", "S", "NULL"): []},
        }
        self.logical_definition_version = None
        self.description_fullpath = (
            CODELISTS_OUTPUT_DESCRIPTIONS_DIR + f"{self.id}.html"
        )

        self.title = parse_description_for_title(description=codelist_raw_description)

        self.brief_description = parse_description_for_brief_description(
            description=codelist_raw_description
        )

        self.notes = parse_description_for_section(
            description=codelist_raw_description, header_text="Notes"
        ).strip()

        if self.notes:
            print(f"NOTES:{self.id}:{self.notes}")


        # tag_data = parse_description_for_section(
        #     description=codelist_raw_description, header_text="Tags"
        # )
        # tag_data = re.sub(r",", " ", tag_data)

        # self.tags = tag_data.split()

        # for tag in self.tags:
        #     if tag not in CODELIST_TAGS:
        #         print(f"Unknown tag '{tag}' in codelist {self.id}")
        #         sys.exit()
        # if self.tags:
        #     print(f"TAGS:{self.id}:{self.tags}")

    def __repr__(self):
        repr_strings = []
        repr_strings.append(f"Codelist")
        repr_strings.append(f"=========")
        for x in ["id", "title", "brief_description", "phenotypes_used_in"]:
            repr_strings.append(f"{x}: {self.__getattribute__(x)}")
        return "\n" + "\n".join(repr_strings) + "\n"
