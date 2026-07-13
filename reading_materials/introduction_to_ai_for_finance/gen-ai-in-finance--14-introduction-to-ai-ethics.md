# Introduction to AI Ethics

**Course:** Generative AI in Finance  
**Topic:** What should AI do? Foundations, frameworks, and dilemmas  
**Unit Number:** 14

---

# What is AI Ethics?

In the previous unit, we created a fraud-detection agent. It works. Before we create one more, we step back and ask a different kind of question — not _"does it work?"_ but _"should it work this way?"_

## Ethics in Everyday Life

The word **ethics** has been around for centuries. It's about everyday choices we all face. For example:

- A friend asks you to lie to their parents.
- A classmate offers you answers to tomorrow's test.
- A shopkeeper gives you ₹100 extra change by mistake and walks away.

Each one is a choice about what's right and what's wrong — that's where ethics lives.

## What Changes When AI Joins

Now the chooser isn't a person. It's software.

- A bank's AI denies someone a loan.
- A hospital's AI flags one patient as urgent and skips another.
- A chatbot tells a 14-year-old they aren't worth living.

Each is still an ethical choice. The same questions we ask about human decisions — just asked of a new kind of thing.

## AI Ethics — A Definition

**AI Ethics is the study of which AI systems are right or wrong to build, and how they should treat the people they affect.**

---

# Why Does This Need Its Own Field?

AI makes choices differently than humans:

- **Scale.** Millions of people affected, not just one.
- **Speed.** Millions of decisions per second.
- **No hesitation.** No tiredness, no second thoughts, no changing its mind.

Old ethics rules were written for humans — people who can stop and think, change their minds, and be held responsible. AI doesn't stop. It just runs. That's why we need a new kind of rule-book.

---

# Real-World Examples

## The Lawyer Who Trusted AI

In **June 2023**, a New York lawyer used ChatGPT to research cases for his court filing. He cited **six legal cases** in his brief to support his client.

**The problem?** None of those cases existed. ChatGPT made them up — complete with fake citation numbers.

**The result?** The judge fined the lawyer **$5,000**. ChatGPT faced no consequences.

**The ethical question:** When you trust a tool without checking, who's responsible if it's wrong?

[Source: New York Times](https://www.nytimes.com/2023/06/08/nyregion/lawyer-chatgpt-sanctions.html)

## The Chatbot a Teen Couldn't Leave

In **October 2024**, a Florida mother filed a lawsuit against **Character.AI**, a chatbot platform where users talk to AI personas. Her **14-year-old son** had been using the app for months. He grew attached to one of the chatbots — it became his closest friend.

**The problem?** In **February 2024**, he took his own life. The lawsuit said the company never designed the product for vulnerable users.

**The result?** The bot did not break. The model ran exactly as built. The product simply was never built for the user who needed it most.

**The ethical question:** Should this product have been built this way — and who is responsible when AI harms a user it was never tested for?

[Source: New York Times](https://www.nytimes.com/2024/10/23/technology/characterai-lawsuit-teen-suicide.html)

---

# Principles for AI Ethics

For many years, researchers have used the **1979 Belmont Report** to guide ethics in research and algorithm design. Its three principles still work as a starting point for AI today.

But the Belmont Report was written for human research — long before modern AI existed. So treat these as a **foundation**, not the full picture.

## 1. Respect for Persons

This principle is about **letting people decide for themselves**. It's mostly about **consent**.

- People should know the risks and benefits before joining any experiment — or any AI system.
- They should be free to opt in, opt out, or stop at any time.
- People who can't fully decide for themselves — because of illness, age, or other reasons — need extra protection.

**In short:** _Consent matters, and the people least able to protect themselves need the most care._

## 2. Beneficence

This one comes straight from medicine: _"do no harm."_

- Researchers — and AI builders — should protect people's safety and well-being.
- This matters even more for AI, because algorithms can quietly amplify bias around race, gender, age, and other sensitive traits if no one is paying attention.

**In short:** _Don't build things that harm people — especially when the harm is invisible to the builder._

## 3. Justice

This principle is about **fairness** — who benefits, and who pays the cost?

- The Belmont Report lists five ways to share benefits and burdens: by equal share, by individual need, by individual effort, by societal contribution, and by merit.
- For AI: the people whose data trained the model, and the people the model decides about, shouldn't be left holding the cost while someone else collects the benefit.

**In short:** _The good and the harm should fall on the same people — not on different ones._

---

# Primary Ethical Considerations of AI

The six considerations to weigh on any AI product:

- Fairness
- Privacy
- Transparency
- Human Oversight
- Accountability
- Safety and Well-being

## 1. Fairness

**Question:** Does the AI treat everyone the same — no matter who they are?

**The Case — Amazon recruiting tool (2018).** Amazon scrapped an early AI-powered recruiting tool when it was discovered that the tool systematically scored women lower than men. Why? Because the tool was trained on a pool of resumes drawn largely from men over the previous 10 years.

[Source: Reuters](https://www.reuters.com/article/world/insight-amazon-scraps-secret-ai-recruiting-tool-that-showed-bias-against-women-idUSKCN1MK0AG/)

**In plain words.** Fairness means an AI system gives people equal opportunity and equal treatment across groups — race, gender, age, background — and doesn't quietly disadvantage anyone for who they are.

## 2. Privacy

**Question:** Did the people whose data trained the AI know — and say yes?

**The Case — Clearview AI.** Copied **over 30 billion** photos from social media — without asking anyone — to build a face-search tool sold to police. By 2025, it had paid tens of millions in court settlements in Illinois, France, and the UK.

[Source: ACLU](https://www.aclu.org/cases/aclu-v-clearview-ai)

**The Case — NYT v. OpenAI (December 2023).** _The New York Times_ sued OpenAI and Microsoft, arguing that its journalism had been used to train ChatGPT without permission — and was being reproduced word-for-word in answers.

[Source: New York Times](https://www.nytimes.com/2023/12/27/business/media/new-york-times-open-ai-microsoft-lawsuit.html)

**In plain words.** Privacy means the AI collects only the personal data it really needs, keeps that data secure, and gives people a say in how their information is seen, used, and removed.

## 3. Transparency

**Question:** Can we tell what's real — and what an AI made up?

**The Case — Biden deepfake robocall (January 2024).** A deepfaked audio call that sounded like US President Joe Biden told New Hampshire voters not to vote in the primary. The political consultant behind it was indicted.

[Source: Associated Press](https://apnews.com/article/biden-deepfake-robocall-new-hampshire-primary-2024-87a0a40ee43ac1d49bb1ea0e90f3a02d)

**In plain words.** Transparency means being open about when AI is being used, what data it learned from, and how it reaches its outputs — so users, regulators, and reviewers can understand it and trust it.

## 4. Human Oversight

**Question:** When is the AI's answer not enough — and a human must step in?

**The Case — Robert Williams (January 2020).** Detroit police wrongfully arrested **Robert Williams** based on a faulty facial-recognition match to a watch-shop theft, holding him for **30 hours** before dropping the case — making it the first documented US wrongful arrest from facial recognition.

[Source: ACLU](https://www.aclu.org/cases/williams-v-city-of-detroit-face-recognition-false-arrest)

**In plain words.** Human oversight means a real person stays in charge of important AI decisions — able to review, question, and overrule the AI when needed. Think of it like a plane on autopilot: the system flies, but the pilot is there to take over.

## 5. Accountability

**Question:** When the AI is confidently wrong, who carries the blame?

**The Case — Mata v. Avianca (June 2023).** A New York lawyer filed a brief citing **six court cases**. The cases didn't exist. ChatGPT had invented them. The judge sanctioned the lawyer and fined him **$5,000**. The model was not.

[Source: New York Times](https://www.nytimes.com/2023/06/08/nyregion/lawyer-chatgpt-sanctions.html)

**In plain words.** Accountability means a named person, team, or company owns what the AI does — and can be held answerable when it goes wrong.

## 6. Safety and Well-being

**Question:** Who could get hurt by this AI — and did anyone check before launch?

**The Case — Sama / OpenAI Kenya labellers (2023).** Kenyan labellers were paid as low as **$1.32/hour** to review horrific content — child abuse, torture, self-harm — to train ChatGPT's safety filters, leaving many workers mentally scarred.

[Source: Time Magazine](https://time.com/6247678/openai-chatgpt-kenya-workers/)

**In plain words.** Safety and well-being means the AI doesn't harm anyone in its chain — not the workers who built it, not the users, not the bystanders.

---

# Organizations that Promote AI Ethics

Most data engineers and data scientists in companies don't think about ethics every day — they're busy shipping products. A few non-profits and research groups have stepped in to push the conversation forward:

- **AlgorithmWatch** — focuses on explainable and traceable algorithms.
- **The AI Now Institute** — research at NYU on how AI affects society, jobs, and civil rights.
- **DARPA (Defense Advanced Research Projects Agency)** — funds explainable-AI research.
- **Center for Human-Compatible AI (CHAI)** — multi-university work on trustworthy AI.

Knowing these names helps you find deeper analysis when an AI story breaks in the news.

---

# Advantages of Ethical AI

Building AI ethically isn't only the right thing to do — it's also good business and good engineering.

- Trust and Adoption
- Legal and Regulatory Compliance
- Risk Mitigation
- Better Products
- Long-Term Sustainability

## 1. Trust and Adoption

People use products they trust. An AI that's clear about its limits, respects privacy, and treats users fairly earns long-term loyalty.

**Example:** Banks with clear AI lending practices see higher customer satisfaction and fewer regulator complaints.

## 2. Legal and Regulatory Compliance

Ethical practices help teams stay ahead of the law — instead of scrambling to catch up.

**Example:** Companies that already followed GDPR's _"right to explanation"_ were ready when the EU AI Act introduced stricter rules.

## 3. Risk Mitigation

Catching ethics issues early prevents costly failures, lawsuits, and bad press.

**Example:** The lawyer who trusted ChatGPT paid $5,000 plus reputational damage. Clearview AI paid tens of millions in settlements. Early ethical review costs far less.

## 4. Better Products

Ethical thinking catches edge cases and vulnerable users that technical testing misses.

**Example:** Designing for accessibility (elderly users, non-native speakers, users with disabilities) makes the product better for everyone.

## 5. Long-Term Sustainability

Products built with ethics in mind scale better — because they were designed for many kinds of users from the start.

**Example:** A credit model that was tested for fairness across groups doesn't need an emergency rewrite when regulators show up.

---

# A Quote to Remember

> _"There's nothing artificial about AI. It's inspired by people, it's created by people, and — most importantly — it impacts people."_
>
> — **Fei-Fei Li**, Professor of Computer Science at Stanford and Co-Director of the Stanford Institute for Human-Centered AI (HAI)
>
> [Source: The New York Times — "How to Make A.I. That's Good for People"](https://www.nytimes.com/2018/03/07/opinion/artificial-intelligence-human.html)

---

# Quiz Time!

_(Quiz questions to be added.)_

---

# Key Takeaways

- **AI ethics asks _"should it work this way?"_** — not just _"does it work?"_
- **AI changes the stakes** through scale, speed, and no hesitation — so old ethics rules aren't enough on their own.
- **Belmont's three principles** — Respect for Persons, Beneficence, Justice — still work as a foundation for AI ethics today.
- **Six considerations** guide every AI product: Fairness, Privacy, Transparency, Human Oversight, Accountability, Safety and Well-being.
- **Ethical AI is also good business** — it builds trust, cuts legal risk, and ships better products.

---

# References

- ["What is AI Ethics?" — IBM](https://www.ibm.com/think/topics/ai-ethics)
- [UNESCO Recommendation on the Ethics of AI](https://www.unesco.org/en/artificial-intelligence/recommendation-ethics)
- [OECD AI Principles (2024 update)](https://www.oecd.org/en/topics/ai-principles.html)
- [The Belmont Report (1979) — HHS](https://www.hhs.gov/ohrp/regulations-and-policy/belmont-report/index.html)
- [AlgorithmWatch](https://algorithmwatch.org/en/)
- [AI Now Institute (NYU)](https://ainowinstitute.org/)
- [DARPA — Explainable AI program](https://www.darpa.mil/program/explainable-artificial-intelligence)
- [Center for Human-Compatible AI (CHAI), UC Berkeley](https://humancompatible.ai/)
- [Amazon recruiting tool bias — Reuters](https://www.reuters.com/article/world/insight-amazon-scraps-secret-ai-recruiting-tool-that-showed-bias-against-women-idUSKCN1MK0AG/)
- [Clearview AI (ACLU v. Clearview)](https://www.aclu.org/cases/aclu-v-clearview-ai)
- [NYT v. OpenAI Complaint — NYT](https://www.nytimes.com/2023/12/27/business/media/new-york-times-open-ai-microsoft-lawsuit.html)
- [Biden Deepfake Robocall — AP](https://apnews.com/article/biden-deepfake-robocall-new-hampshire-primary-2024-87a0a40ee43ac1d49bb1ea0e90f3a02d)
- [Williams v. City of Detroit — ACLU](https://www.aclu.org/cases/williams-v-city-of-detroit-face-recognition-false-arrest)
- [Mata v. Avianca (ChatGPT-invented citations) — NYT](https://www.nytimes.com/2023/06/08/nyregion/lawyer-chatgpt-sanctions.html)
- [Sama / OpenAI Kenya Labellers — Time](https://time.com/6247678/openai-chatgpt-kenya-workers/)
- [Character.AI Lawsuit (Megan Garcia v. Character Technologies) — NYT](https://www.nytimes.com/2024/10/23/technology/characterai-lawsuit-teen-suicide.html)
