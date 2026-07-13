# Unit 04 — Code Reference

## Initial Code

```python
!pip install -qU langchain-community pypdf
!pip install -qU langchain langchain-text-splitters langchain-huggingface langchain-chroma
!pip install -qU langchain-google-genai

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from google.colab import userdata
import requests

# Load the official government PDFs
pdf_urls = [
    "https://investor.sebi.gov.in/pdf/downloadable-documents/Financial%20Education%20Booklet%20-%20English.pdf",
    "https://gstcouncil.gov.in/sites/default/files/2024-02/gst-ready-reckoner-cgst-01052022.pdf",
]

all_documents = []
for url in pdf_urls:
    loader = PyPDFLoader(url)
    documents = loader.load()
    print(f"Loaded {len(documents)} pages from {url.split('/')[-1]}")
    all_documents.extend(documents)

# Split, embed, and store in a vector store
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
chunks = text_splitter.split_documents(all_documents)
print(f"Total chunks: {len(chunks)}")

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vector_store = Chroma(
    collection_name="finance_docs",
    embedding_function=embeddings,
    persist_directory="./chroma_langchain_db"
)
vector_store.add_documents(documents=chunks)
print("Knowledge base ready!")

# Tool 1: Search government documents
@tool
def search_finance_docs(question: str) -> str:
    """Search official Indian government financial documents for rules, regulations, tax rates, investment guidance, and financial education content."""
    results = vector_store.similarity_search(question, k=3)
    if not results:
        return "No relevant information found in the knowledge base."
    context = ""
    for doc in results:
        source = doc.metadata.get('source', 'Unknown')
        page = doc.metadata.get('page', 'N/A')
        context += f"Source: {source} (Page {page + 1})\n"
        context += f"Content: {doc.page_content}\n\n"
    return context

# Tool 2: Get live market prices for gold/silver
@tool
def get_market_price(asset: str) -> str:
    """Get current market price for a financial asset in Indian Rupees. Pass one of: gold, silver."""
    symbols = {"gold": "XAU", "silver": "XAG"}
    symbol = symbols.get(asset.lower())
    if not symbol:
        return "Supported assets: gold, silver"

    url = f"https://api.gold-api.com/price/{symbol}/INR"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        price = data.get("price")
        if price:
            price_per_gram = price / 31.1035
            return f"{asset.title()}: ₹{price_per_gram:.2f} per gram (₹{price:.2f} per troy ounce). Source: Gold-API"
    return f"Could not fetch price for {asset}"

# Configure the Gemini model and agent
api_key = userdata.get('GEMINI_API_KEY')

model = init_chat_model(
    "google_genai:gemini-2.5-flash",
    api_key=api_key,
)

system_prompt = """You are a Personal Finance AI Advisor for Indian citizens.

You have access to these tools:
- search_finance_docs: Search official Indian government documents for GST rates,
  investment guidance, tax saving options, and financial education
- get_market_price: Get live market prices for gold and silver in Indian Rupees

Help the user by looking up the relevant data using your tools and giving clear,
specific answers with actual numbers and rates. Always mention the source of
your information. All monetary values should be in Indian Rupees (₹) unless
specified otherwise.
"""

agent = create_agent(
    model=model,
    tools=[search_finance_docs, get_market_price],
    system_prompt=system_prompt,
)

# rag_bot function for evaluation — returns both the answer and the retrieved documents
def rag_bot(question: str) -> dict:
    docs = vector_store.similarity_search(question, k=3)
    context = "\n\n".join(doc.page_content for doc in docs)
    prompt = f"""Use the following context to answer the question. If the answer isn't in the context, say so.

Context:
{context}

Question: {question}

Answer:"""
    ai_msg = model.invoke(prompt)
    return {"answer": ai_msg.content, "documents": docs}
```

---

## Final Code

```python
!pip install -qU langchain-community pypdf
!pip install -qU langchain langchain-text-splitters langchain-huggingface langchain-chroma
!pip install -qU langchain-google-genai
!pip install -qU ragas google-genai jsonref

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from google.colab import userdata
import os
import requests
from google import genai
from ragas import evaluate, EvaluationDataset
from ragas.llms import llm_factory
from ragas.metrics import Faithfulness, ContextPrecision, ContextRecall

# Load the official government PDFs
pdf_urls = [
    "https://investor.sebi.gov.in/pdf/downloadable-documents/Financial%20Education%20Booklet%20-%20English.pdf",
    "https://gstcouncil.gov.in/sites/default/files/2024-02/gst-ready-reckoner-cgst-01052022.pdf",
]

all_documents = []
for url in pdf_urls:
    loader = PyPDFLoader(url)
    documents = loader.load()
    print(f"Loaded {len(documents)} pages from {url.split('/')[-1]}")
    all_documents.extend(documents)

# Split, embed, and store in a vector store
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
chunks = text_splitter.split_documents(all_documents)
print(f"Total chunks: {len(chunks)}")

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vector_store = Chroma(
    collection_name="finance_docs",
    embedding_function=embeddings,
    persist_directory="./chroma_langchain_db"
)
vector_store.add_documents(documents=chunks)
print("Knowledge base ready!")

# Tool 1: Search government documents
@tool
def search_finance_docs(question: str) -> str:
    """Search official Indian government financial documents for rules, regulations, tax rates, investment guidance, and financial education content."""
    results = vector_store.similarity_search(question, k=3)
    if not results:
        return "No relevant information found in the knowledge base."
    context = ""
    for doc in results:
        source = doc.metadata.get('source', 'Unknown')
        page = doc.metadata.get('page', 'N/A')
        context += f"Source: {source} (Page {page + 1})\n"
        context += f"Content: {doc.page_content}\n\n"
    return context

# Tool 2: Get live market prices for gold/silver
@tool
def get_market_price(asset: str) -> str:
    """Get current market price for a financial asset in Indian Rupees. Pass one of: gold, silver."""
    symbols = {"gold": "XAU", "silver": "XAG"}
    symbol = symbols.get(asset.lower())
    if not symbol:
        return "Supported assets: gold, silver"

    url = f"https://api.gold-api.com/price/{symbol}/INR"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        price = data.get("price")
        if price:
            price_per_gram = price / 31.1035
            return f"{asset.title()}: ₹{price_per_gram:.2f} per gram (₹{price:.2f} per troy ounce). Source: Gold-API"
    return f"Could not fetch price for {asset}"

# Configure the Gemini model and agent
api_key = userdata.get('GEMINI_API_KEY')

model = init_chat_model(
    "google_genai:gemini-2.5-flash",
    api_key=api_key,
)

system_prompt = """You are a Personal Finance AI Advisor for Indian citizens.

You have access to these tools:
- search_finance_docs: Search official Indian government documents for GST rates,
  investment guidance, tax saving options, and financial education
- get_market_price: Get live market prices for gold and silver in Indian Rupees

Help the user by looking up the relevant data using your tools and giving clear,
specific answers with actual numbers and rates. Always mention the source of
your information. All monetary values should be in Indian Rupees (₹) unless
specified otherwise.
"""

agent = create_agent(
    model=model,
    tools=[search_finance_docs, get_market_price],
    system_prompt=system_prompt,
)

# rag_bot function for evaluation — returns both the answer and the retrieved documents
def rag_bot(question: str) -> dict:
    docs = vector_store.similarity_search(question, k=3)
    context = "\n\n".join(doc.page_content for doc in docs)
    prompt = f"""Use the following context to answer the question. If the answer isn't in the context, say so.

Context:
{context}

Question: {question}

Answer:"""
    ai_msg = model.invoke(prompt)
    return {"answer": ai_msg.content, "documents": docs}

# Test questions with ground truth answers
test_questions = [
    {
        "question": "What is the GST rate on laptops and computers?",
        "ground_truth": "Laptops and computers attract 18% GST.",
    },
    {
        "question": "What are the tax saving options under Section 80C?",
        "ground_truth": "Section 80C of the Income Tax Act allows deductions through investments in life insurance, provident fund, ELSS mutual fund schemes, 5-year bank term deposits, NPS Tier 1 account, National Savings Certificate, and housing loan principal repayment.",
    },
]

# Collect RAG bot outputs
eval_data = []
for item in test_questions:
    result = rag_bot(item["question"])
    eval_data.append({
        "user_input": item["question"],
        "response": result["answer"],
        "retrieved_contexts": [doc.page_content for doc in result["documents"]],
        "reference": item["ground_truth"],
    })

# Configure the evaluator LLM
os.environ["GOOGLE_API_KEY"] = userdata.get("GEMINI_API_KEY")

client = genai.Client(api_key=os.environ.get("GOOGLE_API_KEY"))
evaluator_llm = llm_factory("gemini-2.5-flash", provider="google", client=client)

# Create the metrics
faithfulness = Faithfulness(llm=evaluator_llm)
context_precision = ContextPrecision(llm=evaluator_llm)
context_recall = ContextRecall(llm=evaluator_llm)

# Run the evaluation
eval_dataset = EvaluationDataset.from_list(eval_data)

results = evaluate(
    dataset=eval_dataset,
    metrics=[faithfulness, context_precision, context_recall],
    llm=evaluator_llm,
)
print(results)
```
