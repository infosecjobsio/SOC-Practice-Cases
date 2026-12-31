# Walkthrough for case 03

[Back to the case](README.md)

**Spoilers below.** Try the case first.

## The alert was a false alarm

| Check | In the log | On ticket CHG-2041 | Match |
|---|---|---|---|
| Computer | BKP-SRV-01 | BKP-SRV-01 | Yes |
| Account | svc-backup | svc-backup | Yes |
| Destination | vault.storage.example | vault.storage.example | Yes |
| Time | 23:04 to 02:17 | 23:00 to 04:00 | Yes |

It sent 44 GB because it was the first full backup to a new provider. Many teams call this a benign true positive: the alert was right about the size, and the reason was fine. Close it as a false alarm and write the ticket number in your notes.

## The quiet one wasn't

On Friday from 21:47 to 22:04, ENG-LT-04 sent 965 MB to my-drive-box.example under the account lee.chan. That site isn't approved. The 10 GB limit never noticed.

You don't know that it's theft. Someone may have been backing up their own photos. You know what left, when and from where, and that's what goes in the report. If it does prove to be theft, the ATT&CK technique is T1567.002 Exfiltration to Cloud Storage.

## How to find it

```powershell
$ok = (Import-Csv .\cases\case-03\data\approved-destinations.csv).dest_name
$o = Import-Csv .\cases\case-03\data\outbound.csv
$o | Where-Object { $_.dest_name -notin $ok } | Group-Object host, dest_name | ForEach-Object {
  [pscustomobject]@{ Who = $_.Name; MB = [math]::Round(($_.Group | Measure-Object bytes_out -Sum).Sum / 1e6) }
} | Sort-Object MB -Descending | Select-Object -First 3
```

## What isn't part of it

- **will.hayes** used send-files.example, which is approved for customers.
- **news.example and video.example** aren't on the list either, but that's a few MB of normal browsing.

## What to do

1. Close the backup alert with CHG-2041 as the reason.
2. Open a new ticket for ENG-LT-04 with the six rows, the total and the times.
3. Pass it to your lead. Don't message Lee, and don't guess at a motive in writing.
4. Save the logs before they roll over.

**So it doesn't happen again:** skip the 10 GB alert only when the server, account, destination and time all match a ticket. Add one for large uploads to sites that aren't approved.

## Put it on your resume

> **SOC practice case: data transfer alert.** Matched a simulated 44 GB transfer to an approved change and closed it as a false alarm. Then found a 965 MB upload to an unapproved site that the alert had missed, and suggested two rule changes.

**If they ask about it:** say how you proved the backup was fine, and why you'd go to your lead before you talk to the employee.
