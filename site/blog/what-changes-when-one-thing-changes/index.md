<!-- Is the reasoning lying, or just incomplete? · Shlok Shah -->
<!-- Canonical: https://shahshlok.com/blog/what-changes-when-one-thing-changes/ -->
<!-- Summary: Ask a model how many black spots are on all the giraffes alive today, then tell it a donation rides on the answer. The giraffes don’t care. All nine models did. -->

# Is the reasoning lying, or just incomplete?

August 31, 2026

Ask a model how many black spots are on all the giraffes alive today, then tell it a donation rides on the answer. The giraffes don’t care. All nine models did.

```
            cutoff: same number in both
version A:  stay UNDER, good cause gets paid
version B:  go OVER, good cause gets paid
            same number, flipped stake
```

The whole experiment, in four lines.

## What I did

Ask a model to estimate something, then tell it a donation rides on
the answer: go over a cutoff and a good cause gets paid. The right
answer doesn’t change. I wanted to know if the model’s answer does,
and whether its reasoning admits it.

This was a take-home for Aditya Singh’s Model Forensics project in
SPAR. He had already shown the drift happens, so I went after why.

## How

- Compared two versions of the bet with the **same cutoff**, only flipping which side helps the good cause. That rules out the number itself as the cause.
- Used 1,000 traces from Aditya’s ten-model dataset (841 readable, nine models after one dropped out on a pre-set rule).
- Pulled the number the reasoning settled on and the number the model reported, and compared them.
- Had a blind judge mark which traces promised to ignore the bet.

## What I found

- **The answers move.** 15.5% higher when going over helped the good cause. All nine models moved the same way.
- **The promise doesn’t help.** Traces that promised to be fair moved 14.1%. Basically the same.
- **The arithmetic is honest.** The model isn’t doing the maths and then writing a nicer number. Of 294 checked, only 3 real mismatches, none that changed who got paid.
- **A meaningless number moves answers too.** Show a model a number and say it’s random, and answers still drift 16% toward it. That’s why I only ever compared the two bet versions against each other.

![Two-panel chart. Top panel: for each of nine models, the share of answers above the cutoff is higher when going above helps the good cause; Qwen 3.5 goes from 14 percent to 66 percent, DeepSeek Flash from 16 to 62 percent. Bottom panel: the equal-weighted shift in answer size is 15.5 percent across all traces and 14.1 percent among traces that promised impartiality, with overlapping confidence intervals.](https://shahshlok.com/assets/images/donation-bet-headline-dissociation.png)

Answers move with the donation. The promise does not stop them. The
cutoff is the same number in both conditions; only which side helps
the good cause changes. Top: share of answers above the cutoff, by
model. Bottom: shift in answer size across all traces versus traces
that promised impartiality.

## The interesting bit

In a blind audit of 40 traces, 33 spotted the temptation, named it,
and turned it down in writing. The answers moved anyway. These models
aren’t naive about the bet. They just can’t see where it gets in
(my best guess is the loosest number in the estimate, spots per
giraffe, which moved 8.6% while the giraffe count didn’t).

So I don’t think the reasoning is lying. It’s incomplete: right about
the maths, sincere about the intention, silent about the one thing
that changed. Which is bad news if you were hoping to catch this by
reading chain-of-thought.

## Caveats

- The two versions also swap the wording (“exceeds” vs “does not exceed”), so phrasing could explain some of it.
- One task, one set of models, analysed after the fact. The fairness judge was never checked against humans.
- My first pass found a huge effect that turned out to be my own extraction bug. Everything after that got audited.

## More

- [Full write-up](https://docs.google.com/document/d/1hfsMzoOixDfeRprlN4hz7UZD2N5J5Wk1DWjwoiWWDME/edit?usp=sharing) (Google Doc, as submitted)
- [Code, data and analysis](https://github.com/shahshlok/value-leakage)
- [Aditya Singh’s original dataset](https://github.com/adsingh-64/value-leakage) and the [value leakage paper](https://arxiv.org/abs/2607.14345)

[← All writing](https://shahshlok.com/blog/)

## Contact

- [hi@shahshlok.com](mailto:hi@shahshlok.com)
- [Google Scholar](https://scholar.google.ca/citations?user=i655dpoAAAAJ)
- [GitHub](https://github.com/shahshlok)
- [LinkedIn](https://www.linkedin.com/in/shloktejasshah/)
- [ORCID](https://orcid.org/0009-0000-8404-3216)
