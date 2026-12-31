"""Check your answers for a case.

    python check.py              list the cases
    python check.py case-01      answer the questions one at a time
    python check.py case-01 4    answer only question 4

Needs Python 3.8 or newer and nothing else. It only reads files in this folder.
"""
import json
import sys
from pathlib import Path

CASES = Path(__file__).resolve().parent / "cases"
TRIES = 3


def clean(text):
    """Make small typing differences not matter."""
    text = " ".join(str(text).strip().lower().split())
    text = text.replace("[.]", ".").replace(",", "")
    return text.strip(" .:)\"'`")


def is_right(answer, accept):
    return clean(answer) in {clean(a) for a in accept}


def load(name):
    path = CASES / name / "answers.json"
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def list_cases():
    print("Cases:\n")
    for path in sorted(CASES.glob("*/answers.json")):
        case = json.loads(path.read_text(encoding="utf-8"))
        print(f"  {path.parent.name}  {case['title']} ({case['level']}, {case['minutes']} minutes)")
    print("\nStart one with: python check.py case-01")


def ask(question, number, total, read=input):
    """Ask one question. True if the answer was right within the tries."""
    print(f"\nQuestion {number} of {total}")
    print(question["ask"])
    for left in range(TRIES - 1, -1, -1):
        answer = read("> ")
        if clean(answer) == "skip":
            break
        if is_right(answer, question["accept"]):
            print("Right. " + question["why"])
            return True
        if left:
            print(f"Not yet. Hint: {question['hint']}")
    print(f"The answer is: {question['accept'][0]}")
    print(question["why"])
    return False


def main(args):
    if not args:
        list_cases()
        return 0
    case = load(args[0]) if "/" not in args[0] and "\\" not in args[0] and ".." not in args[0] else None
    if case is None:
        print(f"There's no case called {args[0]}. Run python check.py to see the list.")
        return 1
    questions = case["questions"]
    picked = list(range(1, len(questions) + 1))
    if len(args) > 1:
        if not args[1].isdigit() or int(args[1]) not in picked:
            print(f"Pick a question from 1 to {len(questions)}.")
            return 1
        picked = [int(args[1])]
    print(case["title"])
    print("Type your answer and press Enter. Type skip to see the answer.")
    score = 0
    try:
        for number in picked:
            score += ask(questions[number - 1], number, len(questions))
    except (KeyboardInterrupt, EOFError):
        print("\nStopped. Pick up again with one question, like: python check.py", args[0], number)
        return 0
    print(f"\nYou got {score} of {len(picked)}.")
    if len(picked) == len(questions):
        print(f"Now write it up with report-template.md, then compare with cases/{args[0]}/walkthrough.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
