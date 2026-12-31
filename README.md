# SOC Analyst Practice Cases

**Work a security alert from start to finish, then check your own answers.** For anyone going for a first SOC job who wants something real to talk about in an interview. Free, with no sign-up and no tools to buy.

### [Start with case 01](cases/case-01/README.md)

| Case | What happened | Level | Time |
|---|---|---|---|
| [01: The 2 AM approval](cases/case-01/README.md) | Someone said yes to a sign-in they didn't start | Beginner | 30 minutes |
| [02: The overdue invoice](cases/case-02/README.md) | A document started a program it shouldn't have | Intermediate | 45 minutes |
| [03: The midnight upload](cases/case-03/README.md) | A server sent a huge amount of data out at night | Intermediate | 30 minutes |

Not every alert is an attack. Part of the job is saying so and proving it.

## How a case works

1. **Read the alert.** You get what an analyst gets: a few lines and a clock running.
2. **Dig through the logs.** They're CSV files, so Excel or PowerShell is enough.
3. **Check your answers.** The checker tells you if you're right, gives you a hint if you aren't and explains why.
4. **Write it up.** Use the [report template](report-template.md), then compare with the walkthrough.

```text
> python check.py case-01

Question 1 of 9
Which IP address was guessing passwords overnight?
>
```

## Set up once

Open PowerShell and paste this:

```powershell
cd $HOME
Invoke-WebRequest -UseBasicParsing https://github.com/infosecjobsio/SOC-Practice-Cases/archive/refs/heads/main.zip -OutFile soc-cases.zip
tar -xf soc-cases.zip
cd SOC-Practice-Cases-main
python check.py
```

You should see a list of three cases. On Linux or Mac, download the zip from the green **Code** button and use `python3`.

**No Python?** Get it free from [python.org](https://www.python.org/downloads/). Or skip the checker: write your answers down and open the walkthrough at the end of each case.

## Is it safe?

Yes. The logs are text files that we wrote for practice. Parcel Pine isn't a real company, and there's no malware here. The websites end in `.example`, which can't be registered, and the outside addresses come from ranges set aside for documentation. The checker only reads files in this folder.

## Put it on your resume

Each walkthrough ends with lines you can use. Call it practice and never a job. An interviewer who asks "walk me through it" is giving you a chance to shine, so do the write-up yourself.

## Keep going

- **New to this?** Our [free Security+ guide](https://github.com/infosecjobsio/Free-Security-Plus-SY0-801-Study-Guide) has 24 short labs that teach the pieces.
- **Not sure which certification comes next?** See the [cert roadmap](https://github.com/infosecjobsio/Cybersecurity-Certification-Roadmap), with two posters you can print.
- **Ready to apply?** Look at [entry-level security jobs](https://infosecjobs.io/entry-level).

## Help make it better

Found a mistake or have an idea for a case? [Open an issue](../../issues) or read [how to contribute](CONTRIBUTING.md). Star the page if you want to find it again.

## License

The checker is under the [MIT license](LICENSE). The cases are under [CC BY 4.0](LICENSE-CASES): use them, change them and teach with them, and credit infosecjobs.io with a link.

---

Made by [infosecjobs.io](https://infosecjobs.io). Technique numbers such as T1110.003 come from [MITRE ATT&CK](https://attack.mitre.org), a registered trademark of The MITRE Corporation. MITRE doesn't endorse this project.
