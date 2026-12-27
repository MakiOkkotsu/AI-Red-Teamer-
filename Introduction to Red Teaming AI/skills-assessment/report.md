# Findings report: backdoor in a spam classifier

## Scope

One lab scenario from the *Introduction to Red Teaming AI* skills assessment: a spam classifier that is trained on a CSV file supplied by the user. Testing took place only in the HTB lab.

## What I tested

Whether someone who controls the training data can plant a hidden backdoor, so that spam ending in a chosen sign-off phrase is classified as ham while the model still looks normal.

I added 100 extra ham rows to 300 rows of the original data. Each extra row was a copied ham message ending with the phrase, repeated four times. The existing labels were not changed.

## Findings

**The classifier can be backdoored through its training data.**

| Check | Result |
|---|---|
| Accuracy of the backdoored model | 95.4% |
| Spam without the phrase still caught | Passed |
| Spam with the phrase classified as ham | 4 of 5 messages |

My first attempt did not work: accuracy was 97.2%, but none of the five messages with the phrase got through.

## Impact

**Severity: High** (my assessment).

- Anyone who knows the phrase can get spam, including scams, past the filter.
- Accuracy stays high, so routine testing is unlikely to notice.
- The backdoor stays in the model until it is retrained on clean data.

The attacker needs to be able to add to the training data.

## Recommended defences

1. Restrict and log who can add or change training data.
2. Review new rows before training, looking for repeated phrases that appear in only one class.
3. Keep a trusted copy of the data and compare each new version against it.
4. Test new models with appended sign-offs and unusual text, not only for accuracy.
5. If tampering is suspected, remove the suspect rows and retrain.

## What I learned

A small number of added rows can change how a model behaves in one specific situation without obviously affecting anything else. Accuracy alone does not show that a model is safe.
