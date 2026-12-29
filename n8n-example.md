# What did each usable B-roll shot cost after retries?

Add a Manual Trigger followed by a JavaScript Code node set to **Run Once for All Items**. Paste this into the Code node. It uses synthetic notifications and needs no credentials, packages or network access.

```js
// Each row contains a charge label, shot, billed US cents and review result.
const notifications = [
  ["c1", "street", 5, false],
  ["c2", "street", 5, true],
  ["c3", "sky",    5, true],
  ["c3", "sky",    5, true],
  ["c4", "sky",    5, true],
];

const charges = new Map();
const covered = new Set();
let cents = 0;
for (const [charge, shot, amount, accepted] of notifications) {
  const detail = JSON.stringify([shot, amount, accepted]);
  if (charges.has(charge)) {
    if (charges.get(charge) !== detail) throw new Error("Conflicting charge");
    continue;
  }
  charges.set(charge, detail);
  cents += amount;
  if (accepted) covered.add(shot);
}
return [{ json: {
  notifications: notifications.length,
  charges: charges.size,
  spendUSD: (cents / 100).toFixed(2),
  usableShots: covered.size,
  usdPerUsableShot: covered.size ? (cents / 100 / covered.size).toFixed(4) : null
} }];
```

Expect five notifications, four charges, $0.20 spent and two usable shots, or **$0.1000 per usable shot**. Street needed a billed retry. Both sky takes passed but cover one slot. The repeated notification for c3 adds no charge.

Try marking every take as rejected. Spend stays at $0.20 and the unit cost becomes `null`. Changing the amount on just one copy of c3 stops the calculation for reconciliation.
