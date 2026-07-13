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
