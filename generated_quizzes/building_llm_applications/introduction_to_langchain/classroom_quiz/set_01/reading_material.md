# Introduction to LangChain

## Introduction

In this unit, we will understand the challenges involved in building LLM applications and why a framework like LangChain is needed. We’ll explore how LangChain simplifies working with different LLM providers and learn about its core components. We will then focus on key components such as Models and Messages, and see how they help structure interactions with LLMs in a clean and consistent way.

### Manual and Repetitive Tasks in LLM Development

When working directly with LLM providers, developers are required to perform several repetitive tasks manually:

- Rewrite tool schemas for different providers
- Manage entire conversation flow manually
- Handle tool execution logic ourselves
- Format and structure model response

### The Provider Problem

Consider an application built using an LLM from Groq, such as the Weather Application. While the application works well with Groq, challenges arise when there is a need to, Switch to Claude (Anthropic), Gemini (Google), GPT-5 (OpenAI).

### Challenges in Switching Between Models

Switching from one LLM provider to another introduces multiple technical differences:

- Different API structures
- Different response formats
- Different ways to handle tool calling
- Different message formatting requirements

As a result, significant portions of the application code must be rewritten for each provider change.

### Growing Complexity in LLM Applications

As LLM applications evolve, additional requirements increases overall complexity.

Common challenges include:

- Adding conversation memory
- Integrating multiple tools
- Handling errors

### Limitations of Implementing from Scratch

Building and maintaining LLM applications without a framework is:

- Time-consuming
- Error-prone
- Difficult to maintain
- Hard to scale

## Solution: We Need a Framework

A framework should:

- Standardize working with different LLM providers
- Provide pre-built components for common tasks
- Enable easy switching between models and tools
- Handle repetitive code automatically
- Be well-tested and community-maintained

### Popular Frameworks available for building LLM Applications

- LangChain
- LlamaIndex
- Haystack
- Semantic Kernel
- CrewAI

## What is LangChain?

LangChain is the easiest way to start building agents and applications powered by LLMs. It provides pre-built, modular components and standardized interfaces to build LLM applications quickly and efficiently.

### Why LangChain?

- Most Widely Adopted: Over 1,20,000+ GitHub stars, used by thousands of companies.
- Integrations for 100+ LLM Providers.

### LangChain Features

- Comprehensive Documentation: LangChain has extensive tutorials, <a href="https://docs.langchain.com/oss/python/langchain/overview" target="_blank">documentation</a> and active community support.
- Modular and Flexible: Use what you need, extend when necessary.

### Advantages of LangChain

- Standardized Interfaces and Modularity
- External Data Integration (RAG)
- Agentic Capabilities and Automation
- Active Community and Resources

### LangChain Core Components

- Models
- Messages
- Tools
- Agents

There are many more components present in LangChain.

