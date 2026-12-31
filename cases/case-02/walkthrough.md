# Walkthrough for case 02

[Back to the case](README.md)

**Spoilers below.** Try the case first.

## What happened

| Time | What happened on FIN-LT-07 | Where you see it | ATT&CK |
|---|---|---|---|
| 10:31 | A false invoice arrived from parcel-pine.example | mail.csv | T1566.001 Spearphishing Attachment |
| 10:42:08 | Priya opened Invoice_88213.docm | processes.csv | T1204.002 Malicious File |
| 10:42:27 | Word started a hidden, encoded PowerShell command | processes.csv | T1059.001 PowerShell |
| 10:42:29 | PowerShell downloaded a script from cdn-sync.example | network.csv | T1105 Ingress Tool Transfer |
| 10:42:41 | A scheduled task was made to start it every 5 minutes | processes.csv | T1053.005 Scheduled Task |
| 10:43:02 | The script began checking in every 5 minutes and kept going all day | network.csv | T1071.001 Web Protocols |
| 12:18:09 | It sent 7,340,032 bytes out | network.csv | T1041 Exfiltration Over C2 Channel |

## How to find it

```powershell
$p = Import-Csv .\cases\case-02\data\processes.csv
$p | Where-Object { $_.parent -eq "WINWORD.EXE" } | Format-List
$p | Where-Object { $_.command_line -like "*88213*" } | Format-Table time, host, user
$p | Where-Object { $_.process -eq "schtasks.exe" } | Format-List time, host, parent, command_line
$n = Import-Csv .\cases\case-02\data\network.csv
$n | Where-Object dest_name -eq "cdn-sync.example" | Sort-Object { [int]$_.bytes_out } -Descending | Select-Object -First 3 | Format-Table
```

## What isn't part of it

- **PowerShell at 9 AM on all six laptops** is the company's device agent. Same script, same minute, everywhere.
- **The Browser Update task** on SAL-LT-02 was made by the browser's own updater.
- **HR-LT-03** opened the same document, but Word started nothing else there. Most likely the macro was blocked, but these logs can't prove it. Say that in your report and have the computer checked.

## What to do

1. Isolate FIN-LT-07 from the network and leave it on.
2. Remove the email from all inboxes. Tara got it too and hasn't opened it.
3. Block cdn-sync.example and parcel-pine.example.
4. Reset Priya's password and end the sessions, because the script ran as Priya.
5. Find out which files were on that laptop. Until you know, treat the 7 MB as stolen.
6. Rebuild the laptop. Deleting one script doesn't prove it's clean.

**So it doesn't happen again:** block macros in files from the internet and stop Office from starting other programs.

## Put it on your resume

> **SOC practice case: malicious document.** Traced a simulated phishing attachment through process, network and mail logs. Decoded the PowerShell command, found the scheduled task and the 5 minute check-ins, and scoped which of five recipients were affected.

**If they ask about it:** say why Word starting PowerShell is odd, and why you'd isolate the laptop and not turn it off.
