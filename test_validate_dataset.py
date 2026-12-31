import tempfile
import unittest
from pathlib import Path
from validate_dataset import validate

HEADER = "PassengerId,Survived,Pclass,Sex,Age,SibSp,Parch,Fare,Embarked\n"

class DatasetValidationTests(unittest.TestCase):
    def check(self, body, header=HEADER):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "t.csv"
            path.write_text(header + body, encoding="utf-8")
            return validate(path)
    def test_permitted_missing(self):
        self.assertEqual(self.check("1,1,2,female,,0,0,,\n"),
                         (1,{},{"Age":1,"Fare":1,"Embarked":1}))
    def test_duplicate_and_invalid_values(self):
        n, issues, missing = self.check("1,1,2,female,20,0,0,10,S\n"
                                        "1,2,4,x,NaN,-1,0,-1,X\n")
        self.assertEqual(n,2)
        self.assertEqual(issues,{"duplicate_passenger_id":1,"invalid_Survived":1,
            "invalid_Pclass":1,"invalid_Sex":1,"invalid_Age":1,"invalid_Fare":1,
            "invalid_SibSp":1,"invalid_Embarked":1})
    def test_schema_and_width(self):
        self.assertEqual(self.check("1,1\n")[1],{"malformed_row":1})
        with self.assertRaises(ValueError):
            self.check("", "Age,Fare\n")
