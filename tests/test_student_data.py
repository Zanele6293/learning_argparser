import unittest
from student_data import *
import sys 
from io import StringIO

class TestStudent(unittest.TestCase):
    def test_correct_command(self):
        parser= parsing_args()
        "Creates temporary ifo about "
        args = parser.parse_args(["student","--name","zanele","--id","0430876543234","--gmail","zanele@wethinkcode.com"])
        self.assertEqual(args.command, "student")
        self.assertEqual(args.name, "zanele")
        self.assertEqual(args.id, "0430876543234")
        self.assertEqual(args.gmail,"zanele@wethinkcode.com")

    def test_incorrect_id(self):
        parser= parsing_args()
        "Creates temporary ifo about "
        args = parser.parse_args(["student","--name","zanele","--id","04308765432343456","--gmail","zanele@wethinkcode.com"])
        self.assertEqual(args.command, "student")
        self.assertEqual(args.name, "zanele")
        self.assertEqual(args.id, ValueError)
        self.assertEqual(args.gmail,"zanele@wethinkcode.com")

        args = parser.parse_args(["student","--name","zanele","--id","043087654o32y","--gmail","zanele@wethinkcode.com"])
        self.assertEqual(args.command, "student")
        self.assertEqual(args.name, "zanele")
        self.assertEqual(args.id, ValueError)
        self.assertEqual(args.gmail,"zanele@wethinkcode.com")

    def test_incorrect_command(self):
        parser = parsing_args()
        args = parser.parse_args(["students","--name","zanele","--id","0430876543234","--gmail","zanele@wethinkcode.com"])
        self.assertEqual(args.command, ValueError)
        self.assertEqual(args.name, "zanele")
        self.assertEqual(args.id, "0430876543234")
        self.assertEqual(args.gmail,"zanele@wethinkcode.com")

        args = parser.parse_args(["school","--name","zanele","--id","0430876543234","--gmail","zanele@wethinkcode.com"])
        self.assertEqual(args.command, ValueError)
        self.assertEqual(args.name, "zanele")
        self.assertEqual(args.id, "0430876543234")
        self.assertEqual(args.gmail,"zanele@wethinkcode.com")

    def test_correct_output(self):
        sys.argv =["student","--name","zanele","--id","0430876543234","--gmail","zanele@wethinkcode.com"] 
        capture = StringIO()
        sys.stdout=capture
        main()
        sys.stdout = sys.__stdout__
        self.assertIn("Wecome back Wethinkcode student",capture.getvalue())


    def test_correct_output(self):
        sys.argv =["student","--name","Slindile","--id","0430876543234","--gmail","zanele23@gmail.com"] 
        capture = StringIO()
        sys.stdout=capture
        main()
        sys.stdout = sys.__stdout__
        self.assertIn("Hello Slindile",capture.getvalue())
