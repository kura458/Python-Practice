
import unittest
from medical_validator import find_invalid_records, validate


class TestMedicalValidator(unittest.TestCase):

    def test_valid_patient(self):
        invalid = find_invalid_records(
            "P1001", 34, "Female", "Hypertension",
            ["Lisinopril"], "V2301"
        )
        self.assertEqual(invalid, [])

    def test_invalid_patient_id(self):
        invalid = find_invalid_records(
            "INVALID", 34, "Female", "Hypertension",
            ["Lisinopril"], "V2301"
        )
        self.assertIn("patient_id", invalid)

    def test_invalid_age(self):
        invalid = find_invalid_records(
            "P1001", 15, "Female", "Hypertension",
            ["Lisinopril"], "V2301"
        )
        self.assertIn("age", invalid)

    def test_invalid_gender(self):
        invalid = find_invalid_records(
            "P1001", 34, "Other", "Hypertension",
            ["Lisinopril"], "V2301"
        )
        self.assertIn("gender", invalid)

    def test_invalid_diagnosis(self):
        invalid = find_invalid_records(
            "P1001", 34, "Female", 123,
            ["Lisinopril"], "V2301"
        )
        self.assertIn("diagnosis", invalid)

    def test_invalid_medications(self):
        invalid = find_invalid_records(
            "P1001", 34, "Female", "Hypertension",
            [123], "V2301"
        )
        self.assertIn("medications", invalid)

    def test_invalid_visit_id(self):
        invalid = find_invalid_records(
            "P1001", 34, "Female", "Hypertension",
            ["Lisinopril"], "INVALID"
        )
        self.assertIn("last_visit_id", invalid)

    def test_validate_list(self):
        self.assertTrue(validate([{
            "patient_id": "P1001",
            "age": 34,
            "gender": "Female",
            "diagnosis": "Hypertension",
            "medications": ["Lisinopril"],
            "last_visit_id": "V2301",
        }]))

    def test_validate_wrong_input(self):
        self.assertFalse(validate("not a list"))

    def test_validate_invalid_record(self):
        self.assertFalse(validate([{
            "patient_id": "INVALID",
            "age": 34,
            "gender": "Female",
            "diagnosis": "Hypertension",
            "medications": ["Lisinopril"],
            "last_visit_id": "V2301",
        }]))

    def test_validate_missing_key(self):
        self.assertFalse(validate([{
            "patient_id": "P1001",
            "age": 34,
        }]))

    def test_validate_non_dictionary(self):
        self.assertFalse(validate(["not a dictionary"]))


if __name__ == "__main__":
    unittest.main()
