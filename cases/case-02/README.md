# Case 02: The overdue invoice

[All cases](../../README.md) | Intermediate | 45 minutes

## The alert

```text
Alert:    Office program started PowerShell
Time:     2027-01-14 10:42:27
Parent:   WINWORD.EXE
Process:  powershell.exe
```

The host name is missing because the alert was set up badly. That happens. All times are the company's local time.

**Your job:** find the computer, work out what ran, see who else got the same email and decide what to do first.

## The files

| File | What it holds |
|---|---|
| [processes.csv](data/processes.csv) | Programs that started on six laptops, with the program that started each one |
| [network.csv](data/network.csv) | Connections from those laptops |
| [mail.csv](data/mail.csv) | Mail that arrived that day |

## How to look

Every process has a parent, which is the program that started it. Follow the parents and you get the story.

```powershell
$p = Import-Csv .\cases\case-02\data\processes.csv
$p | Group-Object process | Sort-Object Count | Select-Object Count, Name
```

One command is encoded. This turns it back into text and **doesn't run it**:

```powershell
$text = "paste only the text after -EncodedCommand"
[Text.Encoding]::Unicode.GetString([Convert]::FromBase64String($text))
```

## Check yourself

```powershell
python check.py case-02
```

Nine questions. When you're done, fill in the [report template](../../report-template.md) before you open the [walkthrough](walkthrough.md).
