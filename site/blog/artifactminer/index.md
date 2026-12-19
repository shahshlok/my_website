<!-- The model was never the problem · Shlok Shah -->
<!-- Canonical: https://shahshlok.com/blog/artifactminer/ -->
<!-- Summary: For my capstone I tried to make a 1.2B model write résumés from Git repositories, offline, on a student laptop. Better models didn’t help. Better inputs did. -->

# The model was never the problem

May 6, 2026

For my capstone I tried to make a 1.2B model write résumés from Git repositories, offline, on a student laptop. Better models didn’t help. Better inputs did.

## What we built

ArtifactMiner reads your Git repositories, figures out what you
personally wrote, and turns that into a résumé. It was our honours
capstone at UBC Okanagan, built by a team of six.

My part: make it run **offline, on a normal student laptop**,
so nobody’s private code has to leave their machine. That meant small
models (1 to 3 billion parameters).

## What went wrong first

- **Small models are bad at structure.** My first test with a 1.2B model couldn’t reliably produce JSON. My log that week says local generation was “looking increasingly unlikely”.
- **Ollama was heavy.** About 1.5 GB of RAM used while idle, 5 to 15 second cold starts, and no clean way to unload a model from code.
- **Feeding in raw code gave bad résumés.** Generic, often wrong, sometimes made up. Trying bigger models barely helped.

## How I fixed it

- **Stopped sending code.** 13 extractors (mostly plain code, no model) pull out the facts first: README, commits, file structure, imports, tests, config. The model gets a short list of facts instead of a pile of files.
- **One model per job.** Qwen2.5-Coder-3B reads the facts. LFM2.5-1.2B writes the draft. You give feedback, and it polishes.
- **Forced the format.** Grammar-constrained decoding, so the model literally can’t output broken structure. Asking nicely had already failed.
- **Swapped the runtime.** llama.cpp’s `llama-server`, run and managed by the app: starts on demand, reuses itself, restarts to switch models, shuts down when done.

## The interesting bit

The model was never the problem. The input was. Once the code did the
fact-finding and the model only did the writing, a 1.2B model was good
enough. Anything that has to be right never gets left to the model.

I built the first version over the February reading break. The team
liked it enough to make it the core of the app, and I led porting it in
through March. I also built a cloud mode (Pi Agent SDK and GitHub
Copilot) for people who don’t mind their code leaving the laptop.

## Caveats

- Making the model cite a fact doesn’t make the sentence faithful to it. Made-up claims got rarer and easier to trace, not impossible.

## More

- [How the pipeline works](https://github.com/COSC-499-W2025/capstone-project-team-1/blob/experimental-llamacpp-v3/docs/resume-v3-architecture.md) (architecture notes)
- [The pipeline PR](https://github.com/COSC-499-W2025/capstone-project-team-1/pull/383), with setup instructions
- [The team repository](https://github.com/COSC-499-W2025/capstone-project-team-1)

[← All writing](https://shahshlok.com/blog/)

## Contact

- [hi@shahshlok.com](mailto:hi@shahshlok.com)
- [Google Scholar](https://scholar.google.ca/citations?user=i655dpoAAAAJ)
- [GitHub](https://github.com/shahshlok)
- [LinkedIn](https://www.linkedin.com/in/shloktejasshah/)
- [ORCID](https://orcid.org/0009-0000-8404-3216)
