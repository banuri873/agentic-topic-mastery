# Introduction to Generative AI

Generative AI is transforming how we create content like text, images, and videos. In this unit, we will cover the landscape of Generative AI, explore its applications, and dive into Large Language Models (LLMs), including how they work and their role in text generation.

> _"AI is one of the most profound things we’re working on as humanity — it's more profound than fire or electricity."_  
> — **Sundar Pichai**

> _"Generative AI is the most powerful tool for creativity that has ever been created. It can unleash a new era of human innovation."_  
> — **Elon Musk**

> _"Generative AI is the key to solving global problems like climate change, poverty, and disease."_  
> — **Mark Zuckerberg**

# 1. Generative AI

### Topics Covered

- **Introduction to Generative AI**
- **Understanding Image, Audio & Video Generation**
- **Prompting Fundamentals**
- **Introduction to AI Workflows**
- **Agents & MCP**
- **Building Multi-Agent Systems**

### Introduction to Generative AI

- Generative AI is a subset of deep learning that focuses on creating new content such as text, images, audio, and video, based on previously learned data. It is one of the most powerful tools for creativity and problem-solving.

## 1.1 Generative AI Applications

### 1.1.1 Text Generation

Text Generation is the process where an AI model creates human-like written content based on the input or prompt you give it.

**Tools:**

- **Gemini**
- **Jasper**
- **Claude**
- **Rytr**

**Example:** Rytr generates story plots in seconds,including a title, plot outline, and what should happen in each act

<details>

 <summary>**Rytr** </summary> <a href="https://app.rytr.me/create" target="_blank">https://app.rytr.me/create</a>
 <br>
 **Settings:**<br>
 Language: US English<br>
 Tone: Convincing<br>
 Use Case: Story Plot<br>
</details>
<details>

<summary>**Prompt** </summary> "Indian comedy thriller about a heist with 3 friends from Mumbai"
</details>
---

<details>
 
<summary>**Claude** </summary> <a href="https://claude.ai/" target="_blank">https://claude.ai/ </a>
<br>
</details>

<details>
<summary> **Prompt**</summary>"Teach me how (anything) works by asking questions about my level of understanding of necessary concepts. With each response, fill in gaps in my understanding, then recursively ask me more questions to check my understanding also to that topic."
</details>

---

###Traditional vs GenAI
**Traditional:** Invoves Scriptwriters, Proofreaders, Researchers. Takes days or weeks to complete.
**GenAI:** Generates content in 10-30 seconds using simple prompts.

### 1.1.2 Image Generation

Image Generation is the process where AI creates images from text descriptions or sample inputs.

**Tools:**

- **Dall.E 3** (OpenAI)
- **Midjourney**
- **Flux**

<details>

<Summary>**Dall E3 ** </summary> <a href="https://chatgpt.com/?model=gpt-4o" target="_blank">https://chatgpt.com/?model=gpt-4o </a>
<br>

</details>

 <details>
    <summary><strong>Prompt</strong></summary>
    "A picture of a teddy bear skateboarding near Charminar in Hyderabad"
  </details>

---

###Traditional vs GenAI

**Traditional:** Professional photographers Expensive camera equipment Models, makeup artists, etc
**GenAI:** No camera, no shoot location , no artists Just Text descriptions / sample image

### 1.1.3 Video Generation

Video Generation is when AI creates full videos from simple text inputs.

**Tools**

- **Veo 2,3**
- **Sora**
- **Runway ML**
- **Kling**

<details>

<summary>**Runway ML ** </summary> <a href="https://runwayml.com/" target="_blank">https://runwayml.com/ </a>
<br>

</details>
<details>

<summary>**Kling** </summary> <a href="https://klingai.com/global/" target="_blank">https://klingai.com/global/ </a>
<br>

</details>
  <details>
    <summary><strong>Prompt</strong></summary>
    "A palm tree on a tropical beach in the style of professional cinematography with depth of field, feature film"
  </details>

---

###Traditional vs GenAI
**Traditional:**Cameraman , Director , Cinematographer Locations , Production, Editors etc
**GenAI:** End to End Video from text description

### 1.1.4 Speech Generation

Speech Generation is when AI creates human-like voices from written text.

**Tools**

- **ElevenLabs**
- **Murfai**
- **PLAY.HT**

<details>

<summary>**Murfai ** </summary> <a href="https://murf.ai/studio/project/2/P0175152481050934T?workspaceId=WORKSPACEID017472219273154DL" target="_blank">https://murf.ai/studio/project/2/P0175152481050934T?workspaceId=WORKSPACEID017472219273154DL </a>
<br>
</details>
  <details>
    <summary><strong>Prompt</strong></summary>
    "Hello everyone! Welcome to the first ever Generative AI Course"
  </details>

---

###Traditional vs GenAI
**Traditional:** Needs lyricists , Professional recording studio, Musical instruments, musicians, etc
**GenAI:** Complete songs with vocals, instruments, and lyrics from text

### 1.1.5 Music Generation

Music Generation is when AI creates original songs, beats, or instrumentals from text prompts.

**Tools**

- **Hugging Face Musicgen**
- **Suno**
- **Mubert**
- **Beatbot**

<details>

<summary>**HuggingFace Music Gen ** </summary>  <a href="https://huggingface.co/spaces/facebook/MusicGen" target="_blank">https://huggingface.co/spaces/facebook/MusicGen </a>
<br>
</details>
  <details>
    <summary><strong>Prompt</strong></summary>
    "An Indian hiphop beat using guitar riffs"
  </details>

###1.1.6 Code Generation
Code Generation is when AI writes computer code from natural language instructions.

AI Code Generation **Tools**

- **Github Copilot**
- **Cursor**

<details>

<summary>**Github Copilot ** </summary> <a href="https://github.com/features/copilot" target="_blank">https://github.com/features/copilot </a>
<br>
</details>

###1.1.7 Application Building
AI Application Building **Tools**

- **Wix ADI**
- **Replit**
- **Lovable**

---

###Traditional vs GenAI
**Traditional:** Requires designers, developers, managers, and testers to build apps step by step.
**GenAI:** Apps can be created instantly from simple natural language prompts, with no coding.

###1.1.8 Enormous Possibilities

- **Agriculture**
- **Education**
- **Healthcare**
- **Manufacturing**

<MultiLineNote>
In order to stand out, and survive in this AI Era,most of the companies and even the countries are competing among themselves to lead in AI.
</MultiLineNote>

# 2. LLMs – The Brain Behind Generative AI

**Understanding with a Car Example**

We all know what a car is and how it works. But what is the most important component in a car? It's the **engine** — it powers the wheels, controls speed and acceleration, and determines performance under different conditions like uphill or downhill.
Similarly, when building a Generative AI application, the **Large Language Model (LLM)** acts like the powerful **engine**. It drives the core capabilities of most text-based Generative AI applications.

## 2.1 Large Language Models (LLMs)

It is an advanced type of AI model that is trained on vast amounts of text data to

- Understand natural language
- Generate human-like responses
- Perform reasoning, translation, summarization, and more

**Resources Required:**

- CPU/GPU/TPU
- Large memory (terabytes)
- High time & cost
- PetaBytes of datasets

**Capabilities:**

Text generation, summarization, translation Language understanding, reasoning.

###A High-Level Look

> When you give a prompt to an LLM, it processes your request and provides an output — this is how text generation tools like chatbots or content creators work.

###Multimodal LLMs

> These are advanced models that can handle different types of data like text, images, audio, and video. Instead of just understanding and generating text, they can generate across multiple formats.

###Pre-Trained LLM Models

> Pre-trained LLM models are large language models that have already been trained by big companies on massive amounts of data. These models are ready to use, allowing small companies and individuals to build solutions without spending a lot of time, money, or resources on training their own models.

###Fine-Tuned LLM Models

> Fine-tuned models start from a pre-trained base and are further trained with specific data for specialized tasks or domains.

###Fine-Tuning a Pre-Trained Model

> For example, imagine a student who has already passed 8th-grade math (pre-trained), and then prepares specifically for the 9th-grade exam. That preparation is the "fine-tuning" — it's focused learning based on a goal. Similarly, LLMs are fine-tuned with additional data for targeted performance.

## 2.2 Open vs Closed Source Models

| Model Type        | Open Source Models                                                       | Closed Source Models                                                 |
| ----------------- | ------------------------------------------------------------------------ | -------------------------------------------------------------------- |
| **Definition**    | Publicly available, anyone can use, modify, and distribute the software. | Not publicly accessible, maintained and controlled by organizations. |
| **Cost**          | Free to use and modify.                                                  | Can be expensive for heavy usage.                                    |
| **Privacy**       | Can run locally, ensuring privacy.                                       | Privacy concerns, as data is sent to their servers.                  |
| **Customization** | Complete control, customizable to specific needs.                        | Limited customization, restricted by the organization.               |
| **Support**       | No official support, community-based help.                               | Official customer support provided by the maintaining company.       |
| **Examples**      | **Llama**, **Mistral**, **GPT-Neo**                                      | **GPT-4**, **Claude**, **Gemini**                                    |

## 2.3. Hugging Face Models

The platform where the machine learning community collaborates on models, datasets, and applications.

###Github Vs Hugging Face

#### **GitHub**

- Launched: 2008
- **Average Monthly Visits**: ~462 million
- **Acquisition**: Acquired by Microsoft for $7.5B
- GitHub is a widely popular platform among developers worldwide, where software developers collaborate to build and share applications.

####**Hugging Face**

- Launched: 2016 (8 years after GitHub)
- **Average Monthly Visits**: ~30 million (about 1/15th of GitHub's)
- **Valuation**: ~4-4.5 Billion USD
- Over 10,000 companies use Hugging Face’s platform for machine learning and AI development.

---

### Top Tech Companies in the Hugging Face Community

Many top tech companies are publishing their models and datasets on Hugging Face. Some of the prominent contributors include:

- **Google**
- **Microsoft**
- **Amazon**
- **IBM**
- **Twitter**
- **Meta**
- And many more...

Hugging Face has become a central platform where over **50,000 companies** have deployed models, datasets, and applications. These are made available to the community for collaboration, development, feedback, and improvement, allowing everyone to grow together and innovate in the field of AI.

---

###Hugging Face Models

On Hugging Face, you will find:

- **Models** developed by top companies and researchers.
- **Datasets** for training and fine-tuning models.
- **Apps** built using these models.

---

###Using Hugging Face Models
We can use/run the Hugging face models in different ways
Using Inference Providers
Running Locally, etc

---

###Using Inference Providers
Hugging Face integrates with multiple inference providers
(e.g., Together AI, Replicate, fal.ai, Cohere, etc.)
The model runs on the provider's cloud servers

---
