TOPIC: RAG Pipeline
SUB_TOPIC: Document Splitting and Chunking
CONCEPT: rag_indexing_steps
QUESTION_ID: 4aefb9df-de70-45e7-a70f-e56158446c37
QUESTION_KEY: q01_v2
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: In a RAG pipeline, what is the primary consequence of skipping the document splitting step before creating embeddings?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_splitting_purpose_in_rag
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 63a3d989-f573-4d5e-9a46-b95a404880c9
OPTION_1: The embedding model refuses to process documents longer than one page
OPTION_2_ID: a36f2387-d641-41d3-931d-3dbd323cf614
OPTION_2: The vector store cannot persist embeddings to the local directory
OPTION_3_ID: ace0de20-f713-4f42-b486-6790bc5ccd5b
OPTION_3: Similarity search returns the entire document instead of a focused relevant chunk
OPTION_4_ID: e8e205ee-7e9d-4f1a-81cc-2f75d688b268
OPTION_4: The loading step fails because unsplit documents exceed the loader's format
CORRECT_OPTION: OPTION_3
EXPLANATION: Splitting breaks a document into smaller chunks so that similarity search can return only the portion most relevant to a query; without splitting, the whole document is embedded as a single unit, so retrieval returns the entire document rather than a targeted, relevant chunk.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: RAG Pipeline
SUB_TOPIC: Embedding Models
CONCEPT: embedding_models_langchain
QUESTION_ID: e76ba3df-53cf-4412-ba44-4f0754ba59aa
QUESTION_KEY: q03_match
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: The session selects HuggingFace over other embedding providers for three specific reasons. Which combination of reasons correctly explains that choice?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_huggingface_selection_criteria
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: f2f5c37d-2ad3-4e0c-b865-c8ee729073a5
OPTION_1: Low latency, multilingual support, and cloud scalability
OPTION_2_ID: 45b2db96-928d-4557-82e7-03cc18c96c50
OPTION_2: Free to use, high quality embeddings, and data privacy
OPTION_3_ID: 40315d7f-d439-47fc-865c-a9bc9e85a4bf
OPTION_3: Paid tier available, open-source license, and fast inference
OPTION_4_ID: 1f3cff99-af7f-40a1-bdcf-86d3db2994af
OPTION_4: Wide provider support, REST API access, and large context window
CORRECT_OPTION: OPTION_2
EXPLANATION: HuggingFace is chosen because it is completely free, produces high-quality embeddings, and preserves privacy by running locally — all three criteria are explicitly listed in the session as the reasons for this selection.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Purpose
CONCEPT: vector_store_purpose
QUESTION_ID: 2f507ab4-55ce-4f1e-890f-e275542f3f46
QUESTION_KEY: q05_tf_true
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: A vector store stores vectors together with their metadata and returns results ranked by similarity to a query.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: vector_store_purpose
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 7428621b-b902-4f16-a129-99594735c7f4
OPTION_1: True
OPTION_2_ID: bf26af05-9ef0-4817-a1d4-171a02a1b7cd
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: A vector store is defined as a specialized storage system that stores vectors along with their metadata and allows quick searching by similarity, returning results ranked by closeness.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: ChromaDB Initialization
CONCEPT: chromadb_initialization
QUESTION_ID: 4da406b2-ce95-4499-9bc4-9d1e171d01b9
QUESTION_KEY: q06_cfun
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: What does the following code accomplish?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: chromadb_initialization
CODE: from langchain_chroma import Chroma
vector_store = Chroma(
    collection_name="research_collection",
    embedding_function=embedding_model,
    persist_directory="./chroma_langchain_db"
)
CODE_LANGUAGE: PYTHON
OPTION_1_ID: f86ed2e2-c9e2-4777-b0b1-8a5cb64a937e
OPTION_1: Queries an existing ChromaDB collection and returns the top matching documents
OPTION_2_ID: 8c25e5ea-9bf8-475b-a972-e172c25a11d1
OPTION_2: Creates a ChromaDB vector store with a named collection, an embedding function, and a local persistence directory
OPTION_3_ID: 3b7c72da-8f76-47a8-baa2-8f8ad5d3c05c
OPTION_3: Converts raw text documents into embeddings and prints them to the console
OPTION_4_ID: 9fab1329-5916-4402-949f-d1c7cbdab2e3
OPTION_4: Installs the ChromaDB package and verifies the embedding model is reachable
CORRECT_OPTION: OPTION_2
EXPLANATION: The `Chroma(...)` constructor call initializes a vector store by specifying the collection name, the embedding function to use, and the local directory where data will be persisted.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: RAG Pipeline
SUB_TOPIC: Similarity Search and Retrieval
CONCEPT: cosine_similarity_scoring
QUESTION_ID: 48a8e525-9d40-436c-afaa-fb2df5ad75f4
QUESTION_KEY: q08_v2
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: The session describes cosine similarity scores of `1.0`, `0.75`, and `-1.0` for comparing vectors. Based only on those described values, what does a score of `-1.0` indicate?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: interpret_cosine_similarity_scores
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: c9995678-a9b6-4022-9b12-dd51364d1e7d
OPTION_1: The two vectors point in the same direction, indicating a 100% match
OPTION_2_ID: eba7af1e-04da-4589-9459-2c688f4f86f9
OPTION_2: The two vectors point somewhat the same way, indicating a partial match
OPTION_3_ID: d0570eb8-020e-4e7a-9540-5bf15ca01656
OPTION_3: The two vectors point in opposite directions, indicating opposite meaning
OPTION_4_ID: a90bae4e-7d70-4828-9b85-827089f3b9e9
OPTION_4: The two vectors are unrelated, indicating a score closer to zero
CORRECT_OPTION: OPTION_3
EXPLANATION: The session explicitly states that a cosine similarity of `-1.0` means the vectors point in opposite directions, which corresponds to opposite meaning; a score of `1.0` means same direction and full match, while `0.75` means a partial match.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Similarity Search Method
CONCEPT: similarity_search_method
QUESTION_ID: f8991531-32b2-438b-b324-336e09d15a6f
QUESTION_KEY: q09_tf_false
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: The `similarity_search` method finds chunks that contain an exact keyword match to the query string.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: similarity_search_method
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 3d981434-8dbd-4042-9708-0bd3d94b8efb
OPTION_1: True
OPTION_2_ID: 52ede16f-a85c-43b6-8706-e0f476562131
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: Similarity search retrieves chunks that are semantically similar to the query by comparing vectors, not by matching exact keywords.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieve Context Function
CONCEPT: retrieve_context_function
QUESTION_ID: 51b90930-d657-43e6-b149-bad2958ae2ef
QUESTION_KEY: q10_clogic
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: What does the `for` loop inside `retrieve_context` accomplish?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: retrieve_context_function
CODE: def retrieve_context(query: str, k: int = 2):
    retrieved_docs = vector_store.similarity_search(query, k=k)
    docs_content = ""
    for doc in retrieved_docs:
        docs_content += f"Source: {doc.metadata}\n"
        docs_content += f"Content: {doc.page_content}\n\n"
    return docs_content, retrieved_docs
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 2e198f97-215f-4322-8086-470add2b00e1
OPTION_1: Filters retrieved documents to keep only those whose metadata matches the query
OPTION_2_ID: efaa2662-0e8a-4232-ba69-c467a3a99c7d
OPTION_2: Iterates over each retrieved document and appends its metadata and page content into a single string
OPTION_3_ID: 630836d1-6912-4c0f-b11b-ba17f6cc7573
OPTION_3: Ranks the retrieved documents by their cosine similarity score before returning them
OPTION_4_ID: cc95dee9-da55-4346-a42e-4c29ae06de9d
OPTION_4: Splits each retrieved document into smaller chunks and stores them back in the vector store
CORRECT_OPTION: OPTION_2
EXPLANATION: The loop iterates over each document returned by `similarity_search` and concatenates its `metadata` and `page_content` into the `docs_content` string that is ultimately returned.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: RAG Pipeline
SUB_TOPIC: Generating Answers with LLM
CONCEPT: docuchat_complete_flow
QUESTION_ID: 4ef990db-b62f-47cb-b0fd-9cc22a09c543
QUESTION_KEY: q12_co
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: A student calls `docu_chat("Explain decoders in transformers")` and wants to access only the retrieved document objects, not the generated answer text. Which key from the returned dictionary should they use?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: 
CODE: def docu_chat(user_query):
    context, source_docs = retrieve_context(user_query, k=2)
    system_message = f"""You are a helpful chatbot.
                     Use only the following pieces of context to answer the
                     question. Don't makeup any new information: {context} """
    messages = [
        {"role": "system", "content": system_message},
        {"role": "user", "content": user_query}
    ]
    response = model.invoke(messages)
    return {
        "answer": response.content,
        "source_documents": source_docs,
        "context_used": context
    }
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 1dc46697-fbf0-4e01-bf8f-de1cc6c65823
OPTION_1: `"answer"` — stores the text generated by the LLM
OPTION_2_ID: e946854e-ac4a-42da-af0f-36094be5849e
OPTION_2: `"context_used"` — stores the raw context string passed to the LLM
OPTION_3_ID: f2cfcf47-752c-4185-833c-68b7de8ed5d1
OPTION_3: `"source_documents"` — stores the retrieved document objects
OPTION_4_ID: 7aafe70c-ace2-4357-9c2c-8d58275905bb
OPTION_4: `"source_docs"` — stores the variable returned by `retrieve_context`
CORRECT_OPTION: OPTION_3
EXPLANATION: The returned dictionary maps `source_docs` to the key `"source_documents"`, making that the correct key to access the retrieved document objects; `"answer"` holds the LLM's response text, `"context_used"` holds the raw context string, and `"source_docs"` is the internal variable name, not a dictionary key.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: RAG Pipeline
SUB_TOPIC: Vector Store and Embeddings
CONCEPT: embeddings_as_vectors
QUESTION_ID: 5f073601-bc71-4eba-b8b1-5c04df15abae
QUESTION_KEY: q15_cotf
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: After adding documents to a ChromaDB vector store, a student runs the code below and sees `Embedding dimensions: 768`. What concept does this output demonstrate about the embedding model used?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: 
CODE: sample = vector_store.get(limit=1, include=["embeddings", "documents"])
print(f"Embedding dimensions: {len(sample['embeddings'][0])}")
CODE_LANGUAGE: PYTHON
OPTION_1_ID: e9908dcd-7b01-4e67-96b5-69263e9f0624
OPTION_1: Each document is stored as a vector with a fixed number of numerical dimensions
OPTION_2_ID: f9e0dd18-2ed6-41c2-9c3b-7dde31b75f68
OPTION_2: The vector store currently holds 768 individual document chunks
OPTION_3_ID: 564378ce-5d28-48c1-ad8d-8127454cd3e5
OPTION_3: The embedding model tokenizes each document into exactly 768 tokens
OPTION_4_ID: 5ee8ed7c-ea51-431d-be8b-3f188ece288c
OPTION_4: The similarity search returns a ranked list of 768 candidate chunks
CORRECT_OPTION: OPTION_1
EXPLANATION: `sample['embeddings'][0]` is the numerical vector for the first document; `len()` counts its elements, which equals the number of dimensions the embedding model produces — demonstrating that text is converted into a fixed-length numerical vector, the core concept of embeddings described in the session.
BLOOM_LEVEL: UNDERSTAND
-END-
