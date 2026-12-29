# Cost per usable AI video shot

An API bill counts attempts. An editor needs distinct shots. This small Python example calculates what each usable B-roll shot cost, including paid retries and rejected takes.

To run the same calculation with a local agent, see the [Agent Skills guide](agent-skill.md).

## Run the example

Use Python 3.6 or later from the folder containing [shot_cost.py](shot_cost.py) and [shots.csv](shots.csv). The script runs offline with the standard library.

```sh
python3 shot_cost.py shots.csv
```

```text
Charges 4 | Spend $0.20 | Shots covered 2
$0.1000 per usable shot
```

The synthetic CSV contains five notifications for four charges.

| Shot | Billed attempts | Usable shots | Spend |
| --- | ---: | ---: | ---: |
| Street | 2 | 1 | $0.10 |
| Sky | 2 | 1 | $0.10 |

The first street take failed review, so the retry adds to spend. Both sky takes passed, but they fill one slot in the edit. The repeated notification for charge `c3` adds nothing to the bill.

**$0.20 ÷ 2 = $0.10 per usable shot.** Each attempt cost $0.05 in this example. Actual prices depend on your provider.

## Check your own run

Export billed attempts from a video API or automation workflow. Keep the four column names below and use a local copy of the CSV. Leave out prompts, credentials and personal information.

| Column | Value |
| --- | --- |
| `charge_id` | A unique label for each charge. Reuse it only for duplicate notifications. |
| `shot_id` | The same shot label across all its takes. |
| `usd` | The amount billed in US dollars, such as `0.05`. |
| `usable` | `1` if the take met the brief by your deadline, otherwise `0`. |

Check timed-out attempts against the bill. The script counts an identical repeat once and rejects conflicting rows for one charge. If no shots pass, it reports the spend and leaves the unit cost undefined. Compare the number covered with the original shot list to find out how much work remains.

For n8n, follow the [step-by-step example](n8n-example.md) or import [the workflow](n8n-workflow.json) and choose **Execute workflow**. Both use the same synthetic data.

If you already have both totals, enter them in the [Bragi B-roll cost calculator](https://calc.bragi.design/?utm_source=github&utm_medium=referral&utm_campaign=api-waitlist&utm_content=batch-costs). For this sample, enter `0.20` for spend and `2` for distinct usable shots.

Bragi prepared this AI-assisted example while researching automated video workflows.
