# Case 01: The 2 AM approval

[All cases](../../README.md) | Beginner | 30 minutes

## The alert

```text
Alert:    Sign-in from a new country
Time:     2027-01-12 02:34:38
User:     dana.ruiz
Country:  NL
Result:   success, MFA approved
```

You work at Parcel Pine, a shipping company with 36 office accounts. It's Tuesday morning. Dana lives in the US and says they were asleep at 2 AM. All times are the company's local time, and 192.0.2.10 is the office.

**Your job:** find out what happened, how far it went and what to do first.

## The files

| File | What it holds |
|---|---|
| [sign-ins.csv](data/sign-ins.csv) | Every sign-in on January 12 |
| [mailbox.csv](data/mailbox.csv) | Mailbox searches, sent mail and new inbox rules |
| [travel.csv](data/travel.csv) | Approved trips |

## How to look

Open the files in Excel and use the filter. If a time shows no seconds, click the cell to see them. Or use PowerShell from the main folder:

```powershell
$log = Import-Csv .\cases\case-01\data\sign-ins.csv
$log | Select-Object -First 5 | Format-Table
$log | Group-Object result | Select-Object Count, Name
```

Start with the failures. Who failed, from where and how often?

## Check yourself

```powershell
python check.py case-01
```

Nine questions. When you're done, fill in the [report template](../../report-template.md) before you open the [walkthrough](walkthrough.md).
