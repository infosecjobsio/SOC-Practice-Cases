# How to contribute

**Found a mistake?** Open an issue with the case, the question number and what you expected.

**Want to add a case?** Open an issue first with the idea in two or three lines. A case needs:

- **A folder:** `cases/case-NN` with README.md, walkthrough.md, answers.json and a data folder of CSV files.
- **Data you made yourself:** no logs from a real company, no real names and no malware.
- **Safe names:** websites that end in `.example` and addresses from 192.0.2.0/24, 198.51.100.0/24 or 203.0.113.0/24.
- **At least one false lead:** real logs are full of them.
- **Answers that the data proves:** each question has one right answer, a hint and a reason.

Run the tests before you send it:

```powershell
python -m unittest discover tests
```
