# Case 03: The midnight upload

[All cases](../../README.md) | Intermediate | 30 minutes

## The alert

```text
Alert:    More than 10 GB sent outside in one night
Time:     2027-01-16 02:20:00
Limit:    10 GB per computer
```

It's Saturday, you're on call and your phone just rang. All times are the company's local time.

**Your job:** decide if this is theft or normal work and prove it. Then look around before you close the ticket.

## The files

| File | What it holds |
|---|---|
| [outbound.csv](data/outbound.csv) | Data sent by each computer from Friday afternoon to Saturday morning |
| [changes.csv](data/changes.csv) | Planned work, with the computer, account, destination, time window and status |
| [approved-destinations.csv](data/approved-destinations.csv) | Sites the company uses to move files |

## How to look

Totals tell you more than single rows here.

```powershell
$o = Import-Csv .\cases\case-03\data\outbound.csv
$o | Group-Object host | ForEach-Object {
  $sum = ($_.Group | Measure-Object bytes_out -Sum).Sum
  "$($_.Name)  $sum"
}
```

## Check yourself

```powershell
python check.py case-03
```

Nine questions. When you're done, fill in the [report template](../../report-template.md) before you open the [walkthrough](walkthrough.md).
