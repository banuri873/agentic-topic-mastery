## Generative AI Foundations

# Generative AI Foundations

### Recap



So far in this course we have covered the Generative AI Awareness Session, Generative AI Applications, the Generative AI Landscape, and the evolution of the ecosystem — from models to **Agents** and the pursuit of **AGI**. In this session, we go deeper into the technology that powers all of it: the **Large Language Model (LLM)**.

# 1. LLMs – The Brain Behind Generative AI

**Understanding with a Car Example**

We all know what a car is and how it works. But what is the most important component in a car? It's the **engine** — the core engine gives the power to the car, driving the wheels and determining its performance.

Similarly, when building a Generative AI application, the **Large Language Model (LLM)** acts like the powerful **engine**. Just as an engine powers a car, the LLM is the powerful engine behind most Generative AI applications.

## 1.1 Large Language Models (LLMs)

An LLM is the core part of Generative AI. It is an advanced type of AI model that is trained on vast amounts of text data to understand, generate, and process human language. It behaves like a **Super Intelligent Model**.

**Capabilities:**

- Text Generation
- Language Translation
- Summarization
- Language Understanding
- Reasoning

**Resources Required to Build an LLM:**

- **Compute:** CPU / GPU / TPU (Millions)
- **Memory:** Terabytes
- **Time & Cost:** Months of training, hundreds of crores
- **Datasets:** Peta Bytes
- **Research & Development:** Top-notch researchers, developers, and entrepreneurs

**Number of Parameters:**

The scale of an LLM is often described by its number of parameters, which spans a huge range:

- 1 Billion
- 4.5 Billion
- 125 Billion

### A High-Level Look

> When you give a prompt (Input) to an LLM, it processes your request and provides an Output — this is how text generation tools like chatbots or content creators work.

### Multimodal LLMs

> These are advanced models that can handle different types of data like text, images, audio, and video. Instead of just understanding and generating text, they can process input and generate output across multiple formats.

### Pre-Trained LLM Models

> Pre-trained LLM models — for example, **GPT-4o** — are large language models that have already been trained by big companies on massive amounts of data. These models are ready to use, allowing small companies and individuals to build solutions without spending a lot of time, money, or resources on training their own models.

### Fine-Tuned LLM Models

> Fine-tuned models start from a pre-trained base and are further trained with specific context for specialized tasks or domains. In short: **Fine-Tuning = Adding Specific Context + a Pre-trained model.**

### Fine-Tuning a Pre-Trained Model

> For example, imagine an 8th-grade student who has already **passed** 8th-grade mathematics — that prior learning is the **pre-trained** knowledge. When the same student prepares specifically for the **9th-grade mathematics exam**, that focused, goal-based preparation is the **fine-tuning**. Similarly, LLMs are fine-tuned with additional data for targeted performance.

## 1.2 Open vs Closed Source Models

Models broadly fall into two categories. **Open source** models are publicly available and allow anyone to use, modify, and distribute them. **Closed source** models are not publicly accessible and are developed and maintained by organizations or companies.

| Model Type     | Open Source Models                                                        | Closed Source Models                                                        |
| -------------- | ------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| **Definition** | Publicly available; anyone can use, modify, and distribute the software.  | Not publicly accessible; developed and maintained by organizations/companies. |
| **Examples**   | **Llama 4**, **Mistral Large 3**, **Gemma 4** …and many more              | **Claude Opus 4.8**, **Gemini 3**, **GPT-5.5** …and many more               |

### Closed Source Models

**Pros:**

1. Easy to use (just sign up and start)
2. Regular updates and improvements
3. Better customer support

**Cons:**

1. Can be expensive for heavy usage
2. Privacy concerns (data goes to their servers)
3. Limited customization

### Open Source Models

**Pros:**

1. Free to use and modify
2. Complete control over the model
3. Privacy — run locally on your own computer

**Cons:**

1. Requires technical knowledge to set up
2. May need powerful hardware
3. No official customer support

## 1.3 The Open Source Community & Ecosystem

### Open Source AI Research & Model Developers

A growing set of organizations research and release open models for everyone to build on:

| Organization     | Description                                        |
| ---------------- | -------------------------------------------------- |
| **Meta**         | Releases state-of-the-art open models.             |
| **Mistral AI**   | Specializes in high-performance, open-weight LLMs. |
| **Hugging Face** | Leading hub for AI models, datasets, and tools.    |
| **Stability AI** | Focuses on open generative AI for images and text. |
| **DeepMind**     | AI research in science, health, and reasoning.     |
| …many more       |                                                    |

### Open Source Model Hosting Platforms

Once built, models need to be hosted and shared. Some of the leading platforms are:

| Platform           | Description                                         |
| ------------------ | --------------------------------------------------- |
| **Hugging Face**   | The largest open-source AI model repository.        |
| **TensorFlow Hub** | Model repository for Google's TensorFlow ecosystem. |
| **PyTorch Hub**    | PyTorch-based model repository.                      |
| **Civit AI**       | Specializes in AI art models and LoRA sharing.      |
| …many more         |                                                     |

## 1.4 Hugging Face

Hugging Face is the AI community that is building the future — the platform where the machine learning community collaborates on models, datasets, and applications.

### GitHub vs Hugging Face

#### **GitHub**

- **Launched:** 2008
- **Monthly Visits:** ~462.4 million
- **Acquisition:** Acquired by Microsoft for $7.5B
- GitHub is a widely popular platform among developers worldwide, where software developers collaborate to build and share applications.

#### **Hugging Face**

- **Launched:** 2016
- **Monthly Visits:** ~37.9 million
- **Valuation:** ~$4 Billion
- Hugging Face is where the machine learning community collaborates on and shares models, datasets, and AI applications.

---

### Top Tech Companies

More than **50,000 companies** have deployed models on Hugging Face, making it a central platform where the community collaborates, gives feedback, and improves models together.

---

### What Hugging Face Contains

On Hugging Face you will find a massive, ever-growing collection of resources:

- **Models** — 400K+
- **Applications** — 150K+
- **Datasets** — 100K+

---

### Build Your Portfolio

Hugging Face also lets you share your work with the world and build your ML profile through:

- **Research Papers**
- **Models Built**
- **Applications**

---

### Accelerate Your ML

Hugging Face provides the compute and memory resources you need to accelerate your machine learning work:

- **CPU**
- **GPU**
- **TPU**
- **Memory**

---

### Using Hugging Face Models

We can use/run the Hugging Face models in different ways:

- Using Inference Providers
- Running Locally, etc.

---

### Using Inference Providers

- Hugging Face integrates with multiple inference providers (e.g., Together AI, Replicate, fal.ai, Cohere, etc.).
- The model runs on the provider's cloud servers.

---

### Hands-on: Meta Llama Model

<details>

<summary>**Meta Llama 3.1 8B Instruct**</summary> <a href="https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct" target="_blank">https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct</a>
<br>
</details>

---

### Hugging Face vs GitHub — Who Uses What?

- **GitHub** → built for **programmers** collaborating on software.
- **Hugging Face** → open to **everyone**, including non-programmers, to discover, use, and share AI models.

# 2. Summary

1. **LLMs & Fine-Tuning**
2. **Open and Closed Source Models**
3. **Hugging Face**


## Exploring Gen AI Capabilities

# Exploring Gen AI Capabilities

In the previous unit, we learned how Gen AI can help us talk better, be more creative, learn new things, and solve problems in daily life. In this unit, we will explore useful Gen AI capabilities like searching the internet for the latest information using tools like ChatGPT, Claude, Gemini, and Perplexity, conducting deep research with Llama, talking to AI using our voice interaction, getting help by sharing our screen with tools like Google AI Studio, and choosing the right AI model for tasks like quick answers, writing code, or solving hard problems.

> *"Think of a task or problem you faced recently where you think Gen AI could have been helpful"*

> *"Let's explore the most practical and powerful capabilities we can start using immediately"*

# 1. Gen AI Capabilities

## 1.1 Search (Web Browsing)

Modern LLMs like ChatGPT, Claude, Gemini, and Perplexity can search for recent or real-time information on the internet. This feature is particularly helpful for questions about current events, unfamiliar topics, or when you want source-backed responses.

### Advantages:
- **Current Events**: Stay updated with the latest news and trends.
- **Unfamiliar Topics**: Quickly learn about new or complex subjects.
- **Source-backed Responses**: Get reliable information with inline citations.

### How to Use:
1. Open ChatGPT, Claude, Gemini, or Perplexity.
2. Enter your query in the input box.
3. Review the response and click on citations to verify sources.

### Example Prompts:
- "What are the trending Instagram reel challenges right now?"
- "Show me the best restaurants near me."
- "What are the top 3 AI tools launched this week?"
- "How has Apple's stock performed over the last week?"

### Notes:
- Inline citations allow you to verify the information by hovering over them.
- Try these prompts in ChatGPT or Gemini for a hands-on experience.

### 1.1.1 Real-Time Information Access
Search (Web Browsing) is the process where AI models access current information from the internet to provide up-to-date responses.

**Tools:**

- **ChatGPT** 
- **Claude** 
- **Gemini**
- **Perplexity**

**Search-ChatGPT**
ChatGPT searches for trending Instagram challenges and provides current information.

<details> <summary><strong>Trending Reels</strong></summary> 

>**Prompt**

>```
>What are the trending Instagram reel challenges right now?
>```

</details>

<details> <summary><strong>Local Recommendations</strong></summary>

>**Prompt**

>```
>Show me the best restaurants near me
>```

</details>

<details> <summary><strong>Top AI Tools</strong></summary>

>**Prompt**

>```
>What are the top 3 AI tools launched this week?
>```

</details>

<details> <summary><strong>Financial Updates</strong></summary>

>**Prompt**

>```
>How has Apple's stock performed over the last week?
>```

</details>

The LLM response will contain inline citations, and we can hover over the citations to learn more

### Using Across Domains

- **Agriculture**: To find crop care tips, pest control methods, and weather forecasts
- **Education**: For the latest course materials or tutorial videos on specific subjects
- **Sports**: For live scores, player stats, and upcoming match schedules
- **Fashion**: For the latest trends, and brand comparisons in online stores

## 1.2 Deep Research

### What is Deep Research?
Deep Research is designed to perform in-depth, multi-step research using data from the web. It extracts, analyzes, and summarizes information to provide a comprehensive understanding of complex topics.

### Key Features:
- **Search**: Gathers data from multiple sources.
- **Extract**: Identifies relevant information.
- **Analyze**: Compares different viewpoints.
- **Summarize**: Presents a complete picture.

### Use Cases:
- Major purchase decisions (e.g., buying a laptop).
- Academic research.
- Career or education planning.
- Investment research.
- Travel planning.

### Supported Tools:
- **Llama**: For deep research and advanced voice mode.
- **Claude**: For comprehensive, multi-source research.
- **Gemini**: For detailed and accurate information gathering.

### Example Prompts:
1. "I am planning to buy a new laptop and need a detailed comparison to make the right decision. My budget is ₹60,000 to ₹80,000, and I will mainly use it for web development and occasional video editing. Please suggest 3–5 laptops that are best suited for this use case."
2. "I am a computer science student interested in AI/ML careers. Can you do deep research on:
   - The current job market for AI engineers in India
   - Skills and certifications most in demand
   - Average starting salaries
   - Growth prospects over the next 5 years
   - Companies hiring the most AI engineers in India."

### Timeframe:
Deep research typically completes a query within 5 to 30 minutes, depending on its complexity.

### Note:
There is a daily limit for using the deep research feature. Try using **Claude**, **Gemini**, and **Llama** for your research needs.

### 1.2.1 Comprehensive Analysis
For complex decisions or in-depth understanding, we need comprehensive research that explores multiple sources and presents a complete picture

Designed to perform in-depth, multi-step research using data from the web

- **Search** → **Extract** → **Analyze** → **Summarize**

Try using **Llama** for deep research tasks.

### **Deep Research as a Team of Researchers**

- Reading Through Webpages
- Analyzing Information
- Comparing Different Viewpoints

It is great for people who need to find detailed and accurate information from various websites

**Example:** 

- **Buying a Laptop**

Let’s say you want to buy a laptop

instead of spending hours comparing specs across: 

- Different Websites
- Reading Reviews
- Checking Prices

We can use deep research feature

<details> <summary><strong>Deep Research for Purchasing</strong></summary>
>**Prompt**

>```
>I am planning to buy a new laptop and need a detailed comparison to make the right decision. My budget is ₹60,000 to ₹80,000, and I will mainly use it for web development and occasional video editing. Please suggest 3–5 laptops that are best suited for this use case
>```

</details>

<details> <summary><strong>Deep Research for Career Planning</strong></summary>

>**Prompt**

>```
>I am a computer science student interested in AI/ML careers. Can you do deep research on: 1. The current job market for AI engineers in India 2. Skills and certifications most in demand 3. Average starting salaries 4. Growth prospects over the next 5 years 5. Companies hiring the most AI engineers in India
>```

</details>

Deep research typically completes a query within 5 to 30 minutes, depending on its complexity

<MultiLineNote>
There will be a daily limit for using the search and deep research features
Try using Claude, Gemini, and Llama
</MultiLineNote>

### 1.2.2 Use Cases for Deep Research

Deep Research capabilities extend across major decision-making scenarios.

- **Major Purchase Decisions**
- **Academic Research**  
- **Career Planning**
- **Investment Research**
- **Travel Planning**

## 1.3 Voice Input and Output

### 1.3.1 Voice Input
Modern LLMs can understand natural speech and respond with human-like voices, making interactions more intuitive and accessible

They can accept voice input, allowing us to speak directly, with our speech being converted into text for processing

- **Speech** → **Text** → **Processing** → **Voice Response**

<details> <summary><strong>Voice to Text</strong></summary>

>**Prompt**

>```
>Hey, Can you suggest the best places to visit in India?
>```

</details>

<MultiLineNote>
There will be a daily limit for using the deep research and advanced voice mode features
Try using Claude, Gemini, and Llama 4

</MultiLineNote>

<details> <summary><strong>Advanced Voice Mode</strong></summary>

>**Prompt**

>```
>Act as my best friend who cares about me a lot. Let’s role-play a conversation
>```

</details>

<details> <summary><strong>Practice Speaking and Listening</strong></summary>

>**Prompt**

>```
>Can you teach me English by having a conversation with me? Please ask me questions in between and correct my mistakes
>```

</details>

<details> <summary><strong>Speaking Practice</strong></summary>

>**Prompt**

>```
>I need to practice my presentation speech for tomorrow. Can you listen and give me feedback? My topic is Generative AI
>```

</details>

<details> <summary><strong>Preparing for Interview(mock interview)</strong></summary>

>**Prompt**

>```
>Hey, I want to prepare for an AI Engineer fresher Role? Can we have a mock interview?
>```

</details>

### ChatGPT Voice Mode
During a voice chat, we can ask ChatGPT to search for something, and it will provide us with fast, timely answers.

## 1.4 Screen Sharing Capability

Modern LLMs now support screen sharing, enabling users to share their screens and ask questions directly. This feature allows the AI to view the content on your screen and provide tailored assistance.

### Key Features:
- **Code Debugging and Review**: Share your screen to get help with debugging or reviewing code.
- **Filling Complex Forms**: Receive guidance on filling out intricate forms.
- **Resume/Document Review**: Get feedback on resumes or other documents.

### Availability:
- Screen sharing is available in **ChatGPT** but is exclusively supported on the iOS and Android mobile apps for paid subscribers. It is not currently supported on desktop browsers.
- **Google AI Studio** also offers a screen-sharing feature, allowing users to experiment with Google's AI models, including Gemini.

### Example Use Cases:
1. **Creating a Presentation**: "I am working on this slide. Can you guide me with the steps on how to insert an image on it?"
2. **Debugging Code**: "I am getting an error in my Python code. Can you look at my screen and help me figure out what's wrong?"
3. **Job Applications**: "What does ‘Stream’ mean here? Should I select ‘IT’ or ‘Engineering’? I want to apply for the AI Engineer role, and I am from CSE."

### Think About:
In what use cases would the screen-sharing feature be most helpful?

### 1.4.1 Screen Sharing Capability
We can also share the screen and ask questions. This feature allows LLMs to see what’s on your screen

**Use Cases:**

- **Code Debugging and Review**
- **Filling Complex Forms**
- **Resume/Document Review**

Screen sharing is available in ChatGPT, but it is exclusively supported on the iOS and Android mobile apps for paid subscribers. It is not currently supported on desktop browsers.

Let’s use the Google AI Studio’s screen share feature

**Google AI Studio** is a platform where we can access and experiment with Google's AI models, including Gemini

**Example**: Let’s say you are creating or editing a PPT for your project presentation, and you don't know how to insert an image

<details> <summary><strong>While Creating PPT</strong></summary>

>**Prompt**

>```
>Hey, I am working on this slide. Can you guide me with the steps on how to insert an image on it?
>```

</details>

<details> <summary><strong>Debugging Code</strong></summary>

>**Prompt**

>```
>I am getting an error in my Python code. Can you look at my screen and help me figure out what's wrong?
>```

</details>

<details> <summary><strong>Job Application</strong></summary>
>**Prompt**

>```
>What does 'Stream' mean here? Should I select 'IT' or 'Engineering'? I want to apply for the AI Engineer role, and I am from CSE
>```

</details>

## 1.5 Understanding Different AI Models

Just as we would not use a hammer for every task in a toolbox, different types of AI models are optimized for different kinds of tasks

### 1.5.1 Most Common Model Categories

Different AI models are optimized for specific tasks, similar to having different tools in a toolbox for different purposes.

**Model Types:**

- **Reasoning Models**
- **Flash Models**
- **Coding Specialists**
- **General Purpose**
- **Cost-Efficient**
- **Small Language Models**

### 1.5.2 Reasoning Models
Reasoning models are helpful in handling complex logical tasks through step-by-step thinking processes

- Breaking down multi-step problems into smaller components
- Following logical chains of thought
- Supporting deeper analysis and more thorough consideration of problems

<details>
<summary><strong>Example</strong></summary> 

```
What is the next number in the series? 2, 6, 12, 20, 30, ___?
```

</details>

### 1.5.3 Flash Models
Flash models (sometimes called "fast" models) are optimized for speed and efficiency, rather than deep reasoning

**Capabilities:**

- Quick responses to routine queries
- Efficient processing of simple tasks
- Lower computational requirements
- High-volume interaction handling

<details>
<summary><strong>Example</strong></summary> 

```
Create a simple weekly workout plan for a beginner
```
</details>

**Top Flash Models:**

- GPT-5.4 mini
- Claude Haiku 4.5
- Gemini 3.5 Flash
- DeepSeek-V4 Flash

### Models

**Specialized in Coding**

- Anthropic Claude Opus 4.8
- OpenAI GPT-5.5
- Google Gemini 3.1 Pro

**General Purpose: **
**For day-to-day Use**

- GPT-5.4
- GPT-5.4 mini
- Claude Sonnet 4.6
- Gemini 3.5 Flash
- Llama 4

**Cost Efficient**

- DeepSeek (all models)
- Llama 4
- Gemma 4
- Qwen3.5

**Choosing an LLM**

Make sure you choose the ‘best’ LLM depending on your needs..!