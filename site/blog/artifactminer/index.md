<!-- The model was never the problem · Shlok Shah -->
<!-- Canonical: https://shahshlok.com/blog/artifactminer/ -->
<!-- Summary: I wanted tiny AI models to write résumés from your code, offline, on a normal laptop. It didn’t work until I stopped trying better models and started giving them better inputs. -->

# The model was never the problem

May 6, 2026

I wanted tiny AI models to write résumés from your code, offline, on a normal laptop. It didn’t work until I stopped trying better models and started giving them better inputs.

**TL;DR**

For our capstone I built the part of ArtifactMiner that writes a résumé from your Git history using small AI models running on your own laptop. Swapping in better models didn’t fix the bad output. Doing the fact-finding in plain code, and only letting the model write the sentences, did.

Most CS students have years of projects sitting in Git and almost no
memory of what they did in them. Ask for a résumé and you get “worked
on a web app”. ArtifactMiner was our honours capstone at UBC Okanagan
(a team of six), and the idea was simple: point it at your
repositories, let it work out what you personally wrote, and have it
write the résumé from that.

My job was to make it run locally. People’s code can be private, and
I didn’t want anyone’s code leaving their laptop just to get a résumé
out of it. That meant small models, the kind that fit on a student
laptop (tiny next to the models behind ChatGPT or Claude).

## It almost didn’t work

In January I asked a 1.2 billion parameter model for structured
output about a repository, and it couldn’t reliably give
me valid JSON. My log that week says local generation was “looking
increasingly unlikely”.

Even when it worked, the résumés were bad. We were feeding raw code to
the model and getting back generic, often wrong, sometimes made-up
bullet points. My first instinct was that the model was too small, so
I tried a bunch of others. It barely helped.

## So I stopped sending code

The problem wasn’t the model, it was what we were handing it. A pile
of source files is a lot to ask a small model to make sense of.

So I wrote code to find the facts first: what the README says, what
the commits show, which files you touched, what the tests and config
look like. That ended up as 13 small extractors, almost all plain code
with no AI involved. The model then gets a short, numbered list of
facts and has to point to them when it writes.

[Diagram] Before: raw code went straight into a 1.2 billion parameter model and came out as a generic, often wrong résumé; bigger models barely helped. After: 13 plain-code extractors turn your repositories into numbered facts. The facts go to two small models: Qwen 3B handles the code side (what did you build?) and passes its findings to LFM 1.2B, which handles the writing side (how should it read?). Out comes a résumé where every bullet cites a fact, polished with your feedback. Example: facts E1 FastAPI endpoints, E2 pytest tests and E3 GitHub Actions become one bullet that cites all three.

Before and after. The code finds the facts, the models only write. (The example facts are illustrative.)

I also split the work up so each model had one job: one reads the
facts, another writes the draft and then polishes it after you’ve
given feedback. And where the output had to have a fixed shape, I
stopped asking nicely and used grammar-constrained decoding, which
makes it impossible for the model to produce anything that breaks the
format.

The rule I ended up with: the code finds the facts, the model writes
the sentences. Anything that has to be right never gets left to the
model.

## The unglamorous part

Getting a model to run reliably on someone else’s laptop was its own
fight. Ollama kept about 1.5 GB of memory busy even when idle and gave
us no clean way to unload a model. So I ended up running llama.cpp’s
server myself, managed by the app: it starts when you need it, gets
reused, restarts to switch models, and shuts down when you’re done.
Nobody will ever notice it, which is the point.

I built the first version over the February reading break. The team
liked it enough to make it the core of the app, and I led bringing it
in through March. I also built a cloud mode, where an agent explores
your repositories with tools, for people who don’t mind their code
leaving the laptop.

## What I’d still be careful about

Pointing to a fact isn’t the same as being faithful to it. A bullet
can cite “tests written with pytest” and still oversell what those
tests do. The setup made invented claims rarer and much easier to
trace, not impossible.

This was the project where I first saw how much of a model’s
reliability lives outside the model. It’s a big part of why my
research now asks the same question from the other side: what actually
produced a model’s answer, as opposed to what it says.

The technical details

- **Runtime.** Ollama first (about 1.5 GB idle, 5 to 15 second cold starts, no programmatic unload), then llama-cpp-python (per-platform C++ builds), then `llama-server` as a managed subprocess behind the OpenAI SDK, with health checks, process reuse, model-switch restarts and crash detection.
- **Models.** Qwen2.5-Coder-3B-Instruct for fact extraction, Liquid AI’s LFM2.5-1.2B-Instruct for drafting and polishing, both as quantised GGUF files.
- **Extractors.** README, commits (regex classifier with a model fallback for ambiguous ones), directory structure, code constructs, project type, Git statistics, test ratio, commit quality, cross-module breadth, enriched constructs, import graph, config fingerprint, and an optional model-based reasoning pass.
- **Output control.** GBNF grammars for structure, plus JSON Schema. Facts carry IDs that the generated bullets cite.
- **Cloud mode.** Pi Agent SDK with GitHub Copilot models (picked because Copilot has a generous free tier for students, so everyone could use it), exploring the repositories with tools and producing a structured developer profile.

If you want the full picture, the
[architecture notes](https://github.com/COSC-499-W2025/capstone-project-team-1/blob/experimental-llamacpp-v3/docs/resume-v3-architecture.md)
walk through the pipeline stage by stage, and
[the pipeline PR](https://github.com/COSC-499-W2025/capstone-project-team-1/pull/383)
has setup instructions if you want to run it.

[← All writing](https://shahshlok.com/blog/)

## Contact

- [hi@shahshlok.com](mailto:hi@shahshlok.com)
- [Google Scholar](https://scholar.google.ca/citations?user=i655dpoAAAAJ)
- [GitHub](https://github.com/shahshlok)
- [LinkedIn](https://www.linkedin.com/in/shloktejasshah/)
- [ORCID](https://orcid.org/0009-0000-8404-3216)
