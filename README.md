<p align="center">
  <img src="assets/banner.png" alt="Zero to AI Engineer: a free AI engineering video series by DevWithData" width="100%">
</p>

# Zero to AI Engineer

**A free, step-by-step video series that takes you from your first line of Python to building and shipping AI systems.** It covers Python, LLM fundamentals, prompt engineering, RAG, AI agents, evaluation, production and system design, with the interview questions that go with each topic.

This repo is the companion to the videos. For every part you get the notes, the code from the slides, a follow-along lab, the pause-and-think questions and a click-through lesson page.

**Watch the series:** [youtube.com/@dev_with_data](https://www.youtube.com/@dev_with_data)

## See a lesson in 20 seconds

<p align="center">
  <img src="assets/lesson-demo.gif" alt="A Zero to AI Engineer lesson: story diagram, real diagram, code, a pause-and-think question, a follow-along lab and homework" width="88%">
</p>

These are real frames from Part 1. In the video, the narrator explains one step, the slide moves to the next step, and you follow along.

## Why this series exists

Most AI tutorials show you what to type. Real projects and interviews ask something harder: why does it work, and where does it break?

This series is built for that second question.

- **Fundamentals first.** You learn how names bind to objects before you learn agents. Each chapter stands on the one before it.
- **Every idea, taught three ways.** First as an everyday story, then as a diagram with the real names, then as code you can run.
- **The traps are part of the lesson.** Each idea comes with the mistake people make and the question an interviewer asks next.
- **Short lessons.** Every part is under 20 minutes and covers four to six ideas, so one part a day is realistic.
- **Free to follow.** The videos, the code and the notes are free. You do not need a paid API key. See [FREE_TOOLS.md](FREE_TOOLS.md).

## How every idea is taught

<p align="center">
  <img src="assets/lesson-flow.png" alt="Six steps for every concept: the story, the real thing, the code, pause and think, say it, the lab" width="100%">
</p>

| Step | What happens | Why it is there |
|---|---|---|
| The story | An everyday picture: a kitchen, a post office, name tags on boxes | A picture you can remember |
| The real thing | The same diagram with the real technical names | The picture becomes the concept |
| The code | A short example, explained line by line | You see it work |
| Pause and think | A trap question with three options | You commit to an answer before the reveal |
| Say it | The answer in three lines | You have the words ready for an interview |
| The lab | You type along and compare your output | Your hands learn it too |

Each part ends with a one-line recap of every idea and a short homework checklist.

## What is in this repo

```text
zero-to-ai-engineer/
├── README.md            you are here
├── SETUP.md             Python setup, API keys, and the same call on OpenAI or Gemini
├── requirements.txt     packages for the files that need more than Python
├── tools/               check_examples.py: runs every example that needs only Python
├── FREE_TOOLS.md        free websites to try the ideas without an API key
├── 00-roadmap/          the study map: chapters in order, outcomes, company-tagged questions
├── 01-python/           one folder per chapter
│   ├── README.md        the chapter's parts
│   └── part-01-.../     one folder per video
│       ├── README.md    notes, takeaways, questions with answers, homework
│       ├── code/        every code slide as a file you can run, plus the lab
│       └── lesson.html  the whole lesson as a click-through page
└── ...
```

Most code files were run when their folder was built, and `tools/check_examples.py` runs every one that needs only Python. If a file needs a package, a key or your own input files, a note at the top says so.

## The road map

<p align="center">
  <img src="assets/roadmap.png" alt="AI engineer road map: Python, LLM fundamentals, prompting, machine learning, RAG, agents, fine-tuning, evaluation, security, production, AI system design, cloud, system design, data structures and behavioral interviews" width="100%">
</p>

**Start here:** watch the roadmap video, then open the [roadmap and interactive mind map](00-roadmap/). It shows every chapter's topics, what you can do after it, and real interview questions tagged by the company that asked them.

The series is published chapter by chapter, starting with Python. A chapter's folder appears here when its videos go live.

<!--CHAPTERS-->
| # | Chapter | Planned parts | In this repo |
|---|---|---|---|
| 01 | [Python](01-python/) | 26 | 26 parts |
| 02 | [LLM Fundamentals](02-llm-fundamentals/) | 18 | 18 parts |
| 03 | [Prompting and Context Engineering](03-prompting/) | 10 | 10 parts |
| 04 | [Machine Learning and Deep Learning](04-ml-and-deep-learning/) | 28 | 28 parts |
| 05 | [RAG and Vector Search](05-rag/) | 26 | 26 parts |
| 06 | [Agents and Tools](06-agents/) | 26 | 26 parts |
| 07 | [Fine-tuning and Model Choice](07-fine-tuning-and-model-choice/) | 10 | 10 parts |
| 08 | [Evaluation](08-evaluation/) | 11 | 11 parts |
| 09 | [Security and Guardrails](09-security-and-guardrails/) | 11 | 11 parts |
| 10 | [Production and LLMOps](10-production/) | 38 | 10 parts |
| 11 | AI System Design | 17 | coming |
| 12 | System Design and CS Fundamentals | 50 | coming |
| 13 | Data Structures and Algorithms | 36 | coming |
| 14 | Behavioral Interviews | 29 | coming |
| 15 | Microsoft AI Stack | 15 | coming |
| 16 | Cloud for AI Engineers | 14 | coming |
| 17 | Shipping on Azure | 16 | coming |
<!--/CHAPTERS-->

## Start here

1. Watch a part on [YouTube](https://www.youtube.com/@dev_with_data).
2. Open that part's folder in this repo and read the notes.
3. Run the files in `code/`, then type the lab yourself.
4. Answer the pause-and-think questions before you open the answers.
5. Do the homework checklist before the next part.

```bash
git clone https://github.com/shashikantdev3/zero-to-ai-engineer.git
cd zero-to-ai-engineer/01-python
```

You need Python 3.12 or newer. Setup steps are in [SETUP.md](SETUP.md).

## Check that the examples run

```bash
python tools/check_examples.py            # every file that needs only Python
python tools/check_examples.py 05-rag     # one chapter
```

It runs each file in the `code/` folders that needs only Python itself, and lists the packages the others need. On 22 December 2026: 633 files ran, 0 failed, 71 are fragments of a slide or stop on purpose, and 336 need a package. GitHub runs the same check on every push. A fragment says so in a `# Note:` line at its top, and a file that uses a name it never defines, without such a note, counts as failed. 56 of the package files were also run once with fastapi, pydantic, pytest and sqlglot installed.

To run the rest, install the packages: `pip install -r requirements.txt` covers the core chapters, and [requirements-extra.txt](requirements-extra.txt) lists the heavier ones. Each file names what it needs in a `# Needs:` line.

## Corrections

Some videos have a mistake or are out of date. The video stays as it was recorded, the code here is corrected, and the part's README says what changed and why under "Changes after the video".

## Your first project

When you have done the RAG chapter, build a finished project from the start: the [policy bot](https://devwithdata.com/projects/policy-bot). It answers from policy pages with a quote that code has checked, says "not in the policy" when nothing fits, and is scored on 40 questions written apart from the code. You can run it in your browser, then build it in eight steps. Its code is in the [42-day challenge repo](https://github.com/shashikantdev3/ai-engineer-42-days-challenge/tree/main/projects/p2-policy-bot-rag).

## No API key? No problem

Labs never call a paid API, so you can type every one of them for free. For the lessons on tokens, temperature and prompts, [FREE_TOOLS.md](FREE_TOOLS.md) lists free websites where you can try the same ideas in your browser.

When a lesson does call a model, the code uses the Anthropic SDK and reads the key from an environment variable. [SETUP.md](SETUP.md) shows the same call for OpenAI and Gemini.

## Who this is for

- Students and freshers who want a clear path into AI engineering.
- Developers, testers, analysts and support engineers moving into AI roles.
- Anyone preparing for AI engineer interviews who wants the reasons, not just the answers.

You need basic computer skills and patience. You do not need a maths degree or earlier AI experience.

## Questions

**Is it really free?** Yes. The videos, this repo and the lesson pages are free.

**How long does it take?** Each part is under 20 minutes. At one part a day, the Python chapter takes about 25 days.

**Do I have to start with Python?** If you already write Python daily, skim Chapter 1 for the traps and start at Chapter 2.

## Follow along

- Subscribe on YouTube: [youtube.com/@dev_with_data](https://www.youtube.com/@dev_with_data)
- Star this repo so you can find it again, and watch it to see new chapters arrive.
- Found a mistake? Open an issue with the part number and the file name.

Made by **DevWithData**.
