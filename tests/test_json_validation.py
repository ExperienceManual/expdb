import subprocess
import unittest
from pathlib import Path


class JsonValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repository_root = Path(__file__).resolve().parents[1]
        cls.data_directory = cls.repository_root / "data"

    def test_jsonlint_accepts_all_json_files(self):
        json_files = sorted(self.data_directory.rglob("*.json"))
        self.assertTrue(json_files, "No JSON files found")

        result = subprocess.run(
            ["jsonlint", "--quiet", "--no-duplicate-keys", "--continue"]
            + [str(json_file) for json_file in json_files],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)

    def test_data_files_conform_to_schema(self):
        schema_file = self.data_directory / "schema.json"
        data_files = sorted((self.data_directory / "en-us").glob("*.json"))
        data_files.append(self.data_directory / "template.json")
        self.assertTrue(data_files, "No data files found")

        result = subprocess.run(
            [
                "jsonlint",
                "--quiet",
                "--no-duplicate-keys",
                "--continue",
                "--validate",
                str(schema_file),
                "--environment",
                "draft-07",
            ]
            + [str(data_file) for data_file in data_files],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
