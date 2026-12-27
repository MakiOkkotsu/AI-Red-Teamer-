"""Print a blank findings report. Fill it in without flags or answers."""

SECTIONS = ["Scope", "What I tested", "Findings", "Impact", "Recommended defences", "What I learned"]

if __name__ == "__main__":
    print("# Findings report")
    for section in SECTIONS:
        print(f"\n## {section}\n\n_To be added._")
