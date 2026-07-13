# Introduction to Responsible AI

**Course:** Generative AI in Finance  
**Topic:** From ethical principles to engineering practice  
**Unit Number:** 15

---

# Where We Are

In the previous session, we asked: _"Should we build this at all?"_

We talked about six things to care about — **fairness, privacy, transparency, human oversight, accountability, and safety.**

Say we've thought about all six and decided to go ahead.

Now a new question shows up — _"How do we actually build it the right way?"_

**Solution: Responsible AI.**

---

# A Story First — Google AI Overviews

In **May 2024**, Google launched **AI Overviews** — a small summary at the top of every Google search.

For a few days, things got weird:

- _"How do I make cheese stick to my pizza?"_ → _"Add about 1/8 cup of non-toxic glue to your sauce."_
- _"How many rocks should I eat?"_ → _"At least one small rock per day."_
- Running with scissors was good exercise.
- Cats had been to the moon.

The screenshots went everywhere.

[Source: BBC](https://www.bbc.com/news/articles/cd11gzejgz4o)

## So What Went Wrong?

Nothing broke. The model wasn't faulty.

Nobody at Google was being unethical either.

The team simply didn't ask one question before launch:

> **"What could go wrong here?"**

**Responsible AI starts with asking that question.**

---

# What Is Responsible AI?

> **Responsible AI is an approach to designing and deploying AI systems that are safe, transparent, ethical, and aligned with human values. Its goal is to prevent harm, mitigate bias, and ensure human oversight across the entire AI lifecycle.**

In short, it turns the values we talked about in the previous session into real engineering practice — things we can test, document, and ship.

---

# How Is It Different From AI Ethics?

Think of a hospital:

- A **doctor's promise** says _"do no harm."_ That's the **value**.
- The **hospital's rules** — wash hands, check the patient's name, mark the surgery spot — that's the **practice**.

The promise without the rules is just a poster on the wall.

The rules without the promise feel pointless.

We need both.

That's how **AI Ethics** and **Responsible AI** work together.

## AI Ethics vs Responsible AI

|              | **AI Ethics**                  | **Responsible AI**                                 |
| ------------ | ------------------------------ | -------------------------------------------------- |
| **Asks**     | _Should we build this?_        | _How do we build it the right way?_                |
| **Made of**  | Values, principles             | Checks, tests, documents                           |
| **Lives in** | Boardrooms, papers, the news   | Code reviews, model records, pre-launch checklists |
| **Sample**   | The Belmont Report, UNESCO AI  | Microsoft Responsible AI Standard, NIST AI RMF     |

> **Ethics is the why. Responsible AI is the how.**

---

# Core Principles of Responsible AI

We already know the six names from the previous session. Here's what each one **looks like in practice** — what we actually do as a team.

| Value _(last session)_   | What we do about it _(this session)_                                                                              |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------- |
| **Fairness**             | We check if the AI treats everyone equally — same rules for men, women, every region, every age. Before launch, and every month.  |
| **Transparency**         | We tell the user _"AI is talking to you"_ and we show where the answer came from.                                  |
| **Accountability**       | Every AI version has a clear owner — who built it, who approved it, how to switch it off.                          |
| **Privacy & Security**   | We hide personal details (names, phone numbers, card numbers) before sending data to the AI. The rest is locked.   |
| **Human Oversight**      | Big actions — sending money, blocking an account, denying a loan — wait for a human to approve.                    |
| **Reliability & Safety** | If the AI isn't sure, it stops and asks. It doesn't guess.                                                         |

---

# Three Checkpoints Before Launch

Every team sets up three things _before_ shipping AI.

## 1. Oversight and Testing

Modern AI products use many models — sometimes hundreds. We test them often and keep a human watching critical decisions.

_Think of it like cricket DRS — the AI suggests, the umpire decides._

_Source: [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)._

## 2. Clean and Accurate Data

The model is only as good as what it learns from. Training data should be:

- Good quality
- Diverse
- Free of obvious bias
- A fair picture of the people the AI will serve

_Garbage in, garbage out._

_Source: [Google's People + AI Guidebook](https://pair.withgoogle.com/guidebook/)._

## 3. Ethical Design

Be clear about what the AI is for. The goal must match:

- The team's values
- The law
- What society expects

If we can't say out loud what the AI is for, pause.

_Source: [Microsoft Responsible AI Standard v2](https://www.microsoft.com/en-us/ai/responsible-ai)._

---

# How to Use AI Responsibly

This section is for **you** — the person using AI day to day. Six habits that make AI safer for everyone.

## 1. Start With a Decision Framework

Before using AI for any task, ask three questions:

- **Is this an appropriate use?** Research is okay; submitting AI work as our own isn't.
- **What could go wrong?** Could it give biased advice? Leak sensitive data?
- **Who checks the output?** We should always verify AI responses.

**In practice:** When using AI for analysis or recommendations, cross-check with trusted sources — textbooks, professors, or official documents in the field.

## 2. Understand What the AI Knows (and Doesn't Know)

AI learns from data that may be:

- **Outdated** — ChatGPT's training data has a cutoff date.
- **Biased** — it can reflect stereotypes or unfair ideas from the data.
- **Incomplete** — it may not know our specific situation.

**Remember:** Don't trust AI for real-time information, current regulations, or personalised advice without checking.

## 3. Protect Your Data and Others' Privacy

**Never paste into AI:**

- Confidential company or organisational information
- Personal data (yours or others')
- Proprietary code, strategies, or research
- Client information or sensitive datasets

**Real example — Samsung (2023).** Samsung engineers pasted confidential code into ChatGPT to debug it. The data went to third-party servers. Samsung banned ChatGPT internally within weeks.

[Source: Bloomberg](https://www.bloomberg.com/news/articles/2023-05-02/samsung-bans-chatgpt-and-other-generative-ai-use-by-staff-after-leak)

**Action:** Check the AI tool's privacy settings. Most allow us to opt out of using our conversations for training.

## 4. Always Verify AI Outputs

AI can sound confident even when it's completely wrong. Treat every output as a draft that needs fact-checking.

**Verification checklist:**

- Does this make logical sense?
- Can I find the same information from a trusted source?
- Are there any obvious errors or contradictions?
- Would a professional in this field agree?

**In practice:** When AI provides analysis, calculations, or recommendations, verify the work and check against established principles in the field.

## 5. Document Your AI Use

Keep track of:

- Which AI tool we used
- What we asked it to do
- How we used its output
- What we changed or verified

**In practice:** Many industries now require documentation of AI-assisted decisions. We should start building this habit early.

## 6. Know When to Keep Humans in Charge

Some decisions should never be fully automated:

- **Important recommendations** → A human reviews them.
- **Decisions affecting people** → A human evaluates the AI's input before acting.

---

# Frameworks and Resources

We don't need to invent our own rulebook. Several good ones already exist.

- **[Google Cloud — Responsible AI](https://cloud.google.com/responsible-ai)** — principles plus developer guides.
- **[Microsoft AI Principles](https://www.microsoft.com/en-us/ai/responsible-ai)** — six principles and a full standard document.
- **[AWS Responsible AI](https://aws.amazon.com/ai/responsible-ai/)** — eight principles for engineering teams.
- **[IBM — Pillars of Trust](https://www.ibm.com/think/topics/responsible-ai)** — five pillars for trustworthy AI.
- **[NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)** — US government framework. Four steps: _Govern, Map, Measure, Manage._
- **[ISO/IEC 42001](https://www.iso.org/standard/81230.html)** — international standard for AI management systems. Companies can be certified against it.
- **[Responsible AI Institute](https://www.responsible.ai/)** — independent group that verifies how responsible an AI system actually is.

We pick one. They all point to the same set of practices.

---

# A Quote to Remember

> _"Most of all, A.I. must be designed to assist humanity. As we build more autonomous machines, we need to respect human autonomy."_
>
> — **Satya Nadella**, CEO of Microsoft
>
> [Source: Slate — "The Partnership of the Future"](https://slate.com/technology/2016/06/microsoft-ceo-satya-nadella-humans-and-a-i-can-work-together-to-solve-societys-challenges.html)

---

# Quiz Time!

_(Quiz questions to be added.)_

---

# Key Takeaways

- **Ethics is the why. Responsible AI is the how.** The same six values from last session — fairness, privacy, transparency, oversight, accountability, safety — now become checks and tests built into the product.
- **Responsible AI starts with one question:** _"What could go wrong here?"_ The Google AI Overviews story is what happens when nobody asks it.
- **Three checkpoints before launch** — oversight & testing, clean data, ethical design.
- **Six habits for using AI responsibly** — decision framework, knowing the limits, protecting data, verifying outputs, documenting use, keeping humans in charge.
- **Major frameworks all converge** — Microsoft, Google, AWS, IBM, NIST, ISO 42001 all point to the same set of practices.

---

# References

## Official Responsible AI Frameworks

- [Microsoft Responsible AI](https://www.microsoft.com/en-us/ai/responsible-ai)
- [Google Cloud — Responsible AI](https://cloud.google.com/responsible-ai)
- [Google's People + AI Guidebook](https://pair.withgoogle.com/guidebook/)
- [AWS Responsible AI](https://aws.amazon.com/ai/responsible-ai/)
- [IBM — What is Responsible AI?](https://www.ibm.com/think/topics/responsible-ai)
- [NIST AI Risk Management Framework 1.0](https://www.nist.gov/itl/ai-risk-management-framework)
- [ISO/IEC 42001 — AI Management System](https://www.iso.org/standard/81230.html)
- [Responsible AI Institute](https://www.responsible.ai/)

## Cases & Quotes

- [Google AI Overviews — BBC](https://www.bbc.com/news/articles/cd11gzejgz4o)
- [Samsung bans ChatGPT after leak — Bloomberg (May 2023)](https://www.bloomberg.com/news/articles/2023-05-02/samsung-bans-chatgpt-and-other-generative-ai-use-by-staff-after-leak)
- [Satya Nadella, "The Partnership of the Future" — Slate](https://slate.com/technology/2016/06/microsoft-ceo-satya-nadella-humans-and-a-i-can-work-together-to-solve-societys-challenges.html)
