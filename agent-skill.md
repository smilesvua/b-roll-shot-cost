# Calculate shot costs with a local agent

The [b-roll-shot-cost skill](skills/b-roll-shot-cost/SKILL.md) runs the same offline Python calculation as the [CSV example](README.md). The script uses Python 3.6 or later and the standard library. It sends no telemetry.

## Try the sample

Copy the whole [b-roll-shot-cost folder](skills/b-roll-shot-cost/) into the skills directory your agent uses. Keep `SKILL.md`, `scripts/` and `assets/` together. Use an agent that can run Python locally. Check how your agent handles files before sharing any billing data.

> Use b-roll-shot-cost to calculate the cost per usable shot in the bundled synthetic CSV.

The example has five notifications for four charges. Two distinct shots pass review. USD 0.20 divided by two gives **USD 0.10 per usable shot**.

## Check a batch

Provide a local CSV with [these four columns](README.md#check-your-own-run). Use anonymous labels. Give each paid retry a new charge label and reuse the shot label. Leave out prompts, secrets and personal details.

> Use b-roll-shot-cost on the CSV I supplied. Report the charges, spend, shots covered and cost per usable shot.

If no shots pass, the unit cost is undefined. If repeated notifications disagree about a charge, reconcile them against the invoice.

## Optional browser check

To check the arithmetic, open the [Bragi calculator](https://calc.bragi.design/?utm_source=agent-skill&utm_medium=referral&utm_campaign=api-waitlist&utm_content=batch-costs) and type the two totals yourself. For the sample, enter `0.20` for spend and `2` for usable shots. The skill never opens this link or uploads your CSV.

The link identifies this guide as the referral source. If you opt in, the calculator can count a page view and the first valid edit. These counts measure calculator activity. They cannot tell us whether you installed or ran the skill.
