import contextlib
from html.parser import HTMLParser
import importlib
import io
import os
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from jinja2 import Environment, FileSystemLoader


ROOT = Path(__file__).resolve().parents[1]


class TagControlsParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.controls = []
        self.current = None
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "div":
            if self.current is not None:
                self.depth += 1
            elif "title" in attrs and "border" in attrs.get("class", "").split():
                self.current = {"title": attrs["title"], "tooltip": attrs.get("data-bs-toggle")}
                self.depth = 1
        elif self.current is not None:
            if tag == "input" and "tag-checkbox" in attrs.get("class", "").split():
                self.current["input"] = attrs
            elif tag == "label":
                self.current["label"] = attrs

    def handle_endtag(self, tag):
        if tag == "div" and self.current is not None:
            self.depth -= 1
            if self.depth == 0:
                self.controls.append(self.current)
                self.current = None


class PhenotypeTagTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.env = patch.dict(os.environ, {
            "ROOT_DIR": "/tmp",
            "AUTHORING": "/tmp",
            "OUTPUT_STAGING_ROOT_DIR": "/tmp",
            "DATA_FOR_POWER_BI_DIR": "/tmp",
            "DATA_EXTRACTION_FILES_DIR": "/tmp",
        })
        cls.env.start()
        sys.path.insert(0, str(ROOT / "src"))
        cls.addClassCleanup(sys.path.remove, str(ROOT / "src"))
        cls.addClassCleanup(cls.env.stop)
        cls.config = importlib.import_module("config_locations_etc")
        cls.phenotype = importlib.import_module("phenotype")

    def test_phenotype_validation_uses_dictionary_keys(self):
        tags = list(self.config.PHENOTYPE_TAGS_DICT)
        description = ["# Example\n", "## Tags\n", ", ".join(tags)]
        phenotype = self.phenotype.Phenotype("RSC-PH1", description)
        self.assertEqual(phenotype.tags, tags)

        with contextlib.redirect_stdout(io.StringIO()) as output:
            with self.assertRaises(SystemExit):
                self.phenotype.Phenotype("RSC-PH1", ["# Example\n", "## Tags\n", "unknown-tag"])
        self.assertIn("Unknown tag 'unknown-tag'", output.getvalue())

    def test_both_indexes_render_tag_controls_with_escaped_tooltips(self):
        tags = dict(self.config.PHENOTYPE_TAGS_DICT)
        first_tag = next(iter(tags))
        tags[first_tag] = 'Description with "quotes" & <markup>'
        environment = Environment(loader=FileSystemLoader(ROOT / "src" / "templates"))
        for template in ("phenotypes_index.html", "codelists_index.html"):
            with self.subTest(template=template):
                html = environment.get_template(template).render(
                    phenotype_tags=tags,
                    build_info={"timestamp": "", "authoring": "", "renderer": ""},
                    p_ids_sorted=[],
                    c_ids_sorted=[],
                )
                parser = TagControlsParser()
                parser.feed(html)
                self.assertEqual(len(parser.controls), len(tags))
                for (tag, description), control in zip(tags.items(), parser.controls):
                    self.assertEqual(control["title"], description)
                    self.assertEqual(control["tooltip"], "tooltip")
                    self.assertEqual(control["input"]["value"], tag)
                    self.assertEqual(control["input"]["id"], f"tag-{tag}")
                    self.assertEqual(control["label"]["for"], f"tag-{tag}")


if __name__ == "__main__":
    unittest.main()
