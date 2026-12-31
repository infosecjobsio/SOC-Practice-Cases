# Walkthrough for case 01

[Back to the case](README.md)

**Spoilers below.** Try the case first.

## What happened

| Time | What the attacker did | Where you see it | ATT&CK |
|---|---|---|---|
| 02:11:06 | Started guessing one password on each of 33 accounts | sign-ins.csv | T1110.003 Password Spraying |
| 02:21:54 | Got Dana's password right, and MFA stopped them | sign-ins.csv | T1078 Valid Accounts |
| 02:29:58 | Sent MFA prompts again and again. Dana denied five | sign-ins.csv | T1621 MFA Request Generation |
| 02:34:38 | The next prompt was approved | sign-ins.csv | T1621 |
| 02:38:50 | Searched the mailbox for wire, invoice and payment | mailbox.csv | T1114 Email Collection |
| 02:40:41 | Made a rule that hides mail about invoices | mailbox.csv | T1564.008 Email Hiding Rules |
| 02:44:19 | Told a customer that the bank details had changed | mailbox.csv | T1657 Financial Theft |

## How to find it

```powershell
$log = Import-Csv .\cases\case-01\data\sign-ins.csv
$log | Where-Object reason -eq "wrong password" | Group-Object ip | Sort-Object Count -Descending | Select-Object Count, Name
$bad = $log | Where-Object ip -eq "203.0.113.77"
($bad.user | Sort-Object -Unique).Count
$bad | Where-Object reason -ne "wrong password" | Format-Table
Import-Csv .\cases\case-01\data\mailbox.csv | Where-Object ip -eq "203.0.113.77" | Format-List
```

Dana says they were asleep, but the log shows five denials and an approval. Ask about it and don't accuse. A half-asleep tap is easy to forget.

## What isn't part of it

- **ed.novak** failed six times at 8 AM from the same address used all day, and the help desk reset the password.
- **sam.ito** signed in from Canada, and travel.csv shows an approved trip.
- **tara.singh** has a rule about invoices too. It was made at 10:31 from the office and moves mail to a folder called Accounts Payable without marking it read.

## What to do

1. End Dana's sessions and reset the password.
2. Remove the MFA method and set it up again with Dana.
3. Phone the customer on a number you already had, because the email about bank details is false.
4. Delete the inbox rule, after you've saved a copy of it.
5. Block 203.0.113.77, and check the other 32 accounts for a later success from anywhere odd.

**So it doesn't happen again:** turn on number matching for MFA, so a sleepy tap on Approve isn't enough.

## Put it on your resume

> **SOC practice case: account takeover.** Investigated a simulated password spray against 33 accounts using sign-in and mailbox logs. Built the timeline from first guess to a fraudulent email, separated two false leads and wrote the containment steps.

**If they ask about it:** say how you told one guess on many accounts from many guesses on one, and why you'd end the sessions before anything else.
