<!-- Shlok Shah -->
<!-- Canonical: https://shahshlok.com/ -->
<!-- Summary: Shlok Shah runs experiments to find out what actually drives an AI model's answers. Two first-author papers (SIGCSE Virtual 2026, ICL 2026) and a value-leakage study. Based in Toronto. -->

# Shlok Shah

I run experiments to find out what actually drives an AI model’s
answers. Usually that means changing one detail, holding everything
else still, and watching what moves (often the thing that
shouldn’t).

![Shlok Shah smiling, wearing a sweater, in a snowy forest](https://shahshlok.com/assets/images/shlok-shah-headshot.jpg)

![Shlok climbing into a small plane on the ramp at sunset, under an orange sky](https://shahshlok.com/assets/images/sunset-plane.jpg)

## Some things about me

- I grew up in Ahmedabad, studied in Kelowna, and moved to Toronto in December 2026.
- I fly small planes, paraglide and kiteboard, so a lot of my weekends are negotiations with the wind.
- I speak English, Gujarati and Hindi (and enough Lua to write a Neovim plugin).

## Research

1. SIGCSE 2026

   ### [Do LLM Student Models Track the Student or the Situation?](https://doi.org/10.1145/3795867.3830982)

   First author, with Abdallah Mohamed ·
   [PDF](https://shahshlok.com/assets/papers/identity-perturbation-sigcse-2026.pdf) ·
   [code](https://github.com/shahshlok/llm-student-identity-perturbation)

   Without a student’s process history, the model’s predictions for two
   matched students agreed 0.92 of the time. What those students actually
   did next agreed 0.40. It was mostly predicting a generic student.
2. ICL 2026

   ### [Towards Belief Attribution with Instructor-Facing LLMs](https://shahshlok.com/assets/papers/belief-attribution-icl-2026.pdf)

   First author, with Abdallah Mohamed ·
   [code](https://github.com/shahshlok/belief-attribution-tracer)

   Can a model tell why a student got their code wrong, not just that
   it’s wrong? I built 1,200 Java programs with 18 known misconceptions
   planted in them (so the right answer was always known) and asked
   models to name the one behind each. The best setup caught 87% of them
   at 85% specificity. Most of its mistakes were bugs it made up in
   programs that worked fine.
3. Aug 2026

   ### [Is the reasoning lying, or just incomplete?](https://shahshlok.com/blog/what-changes-when-one-thing-changes/)

   Independent ·
   [code](https://github.com/shahshlok/value-leakage)

   Ask a model how many black spots are on all the giraffes alive today,
   then tell it a donation rides on the answer. The giraffes don’t care.
   All nine models did. (15.5% toward the good cause on average, and
   nearly as much in the traces that promised to be fair.)

## Some things I’ve found

- Asked to predict one particular student, a model mostly predicts a generic one. ([SIGCSE paper](https://doi.org/10.1145/3795867.3830982))
- Promising to be impartial didn’t make a model any more impartial. ([Donation Bet](https://shahshlok.com/blog/what-changes-when-one-thing-changes/))
- When a model diagnoses student code, its worst habit is inventing bugs in programs that work. ([ICL paper](https://shahshlok.com/assets/papers/belief-attribution-icl-2026.pdf))

## Logbook

Kept the way I keep my flying log: what, where, and anything worth a remark.

| DATE | With | REMARKS |
| --- | --- | --- |
| 2026-08 | Independent | [Donation Bet value-leakage study](https://shahshlok.com/blog/what-changes-when-one-thing-changes/): 1,000 reasoning traces across ten models, 294 reasoning and answer pairs read by hand. |
| 2026-07 | BlueDot Impact | Technical AI Safety course. |
| 2026-06 | ICL, SIGCSE | Two first-author papers accepted in the same week (more or less). |
| 2026-05 | UBC Okanagan | Honours BSc in Computer Science, done. |
| 2025–26 | ArtifactMiner | Honours capstone. Small local models explaining a codebase offline in under 8 GB of RAM. The model does the writing, the code does anything that has to be right. |
| 2025-07 | [vim-coach.nvim](https://github.com/shahshlok/vim-coach.nvim) | A Neovim plugin that explains when to use each Vim command. About 120 stars. |
| 2025-06 | DXFactor | GenAI intern. Built the team’s eval harness: 24 synthetic personas, five scenarios, an LLM judge over 300+ multi-turn runs (about 80% less manual QA). |
| 2022-09 | UBC Okanagan | Started Computer Science, in Kelowna. |
| 2021-01 | Cessna 172 | FAA private pilot licence, January to April 2021. Before my driver’s licence (I’m told that’s the wrong order). |
| 2020-10 | Paraglider | Learned to paraglide. |

## Contact

- [hi@shahshlok.com](mailto:hi@shahshlok.com)
- [Google Scholar](https://scholar.google.ca/citations?user=i655dpoAAAAJ)
- [GitHub](https://github.com/shahshlok)
- [LinkedIn](https://www.linkedin.com/in/shloktejasshah/)
- [ORCID](https://orcid.org/0009-0000-8404-3216)
