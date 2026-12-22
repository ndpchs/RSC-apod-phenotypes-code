import re, sys

from read_and_parse import (
    parse_description_for_title,
    parse_description_for_section,
    parse_description_for_brief_description,
    parse_description_for_flavour,
    parse_text_for_codelist_usage,
    parse_phenotype_description_for_phenotypes_referenced,
    parse_phenotype_description_for_is_template_status,
)

from config_locations_etc import *

class Phenotype:
    __slots__ = [
        "id",
        "id_for_sorting",
        "raw_description",
        "title",
        "brief_description",
        "tags",
        "codelists_mentioned",
        "phenotypes_mentioned", # this is ones that are not templates that uses
        "templates_used",
        "is_template",
        "description_fullpath",
        "flavour",
    ]

    def __init__(self, phenotype_id=None, phenotype_raw_description=None):
        self.id = phenotype_id
        self.id_for_sorting = int(re.sub(r'RSC-PH','',self.id))

        self.raw_description = phenotype_raw_description

        self.title = parse_description_for_title(
            description=phenotype_raw_description
        )

        self.brief_description = parse_description_for_brief_description(
            description=phenotype_raw_description
        )

        self.flavour = parse_description_for_flavour(
            description=phenotype_raw_description
        )

        # self.is_template = parse_phenotype_description_for_is_template_status(
        #     phenotype_description=phenotype_raw_description
        # )
        self.is_template = self.title.strip()[-3:]=='[T]'

        self.codelists_mentioned = parse_text_for_codelist_usage(
            text=phenotype_raw_description
        )

        self.phenotypes_mentioned, self.templates_used = parse_phenotype_description_for_phenotypes_referenced(
            phenotype_description=phenotype_raw_description
        )

        tag_data = parse_description_for_section(
            description=phenotype_raw_description, header_text="Tags"
        )
        tag_data = re.sub(r",", " ", tag_data)

        self.tags = tag_data.split()

        for tag in self.tags:
            if tag not in PHENOTYPE_TAGS_DICT:
                print(f"Unknown tag '{tag}' in phenotype {self.id}")
                sys.exit()
        # if self.tags:
        #     print(f"TAGS:{self.id}:{self.tags}")

        self.description_fullpath=PHENOTYPES_OUTPUT_DESCRIPTIONS_DIR + f"{self.id}.html"

    def __to_dict__(self):
        return {
            x: self.__getattribute__(x)
            for x in [
                "id",
                "title",
                "brief_description",
                "codelists_mentioned",
                "is_template",
            ]
        }

    def __repr__(self):
        repr_strings = []
        repr_strings.append(f"Phenotype")
        repr_strings.append(f"=========")
        for x in [
            "id",
            "title",
            "brief_description",
            "codelists_mentioned",
            "is_template",
        ]:
            repr_strings.append(f"{x}: {self.__getattribute__(x)}")
        return "\n" + "\n".join(repr_strings) + "\n"
