import argparse

parser = argparse.ArgumentParser(
    description="Student Information"
)

parser.add_argument("--name", required=True)
parser.add_argument("--roll", required=True)

args = parser.parse_args()

print("Student Name:", args.name)
print("Roll Number:", args.roll)