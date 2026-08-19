TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Comparing LLM Solutions
CONCEPT: comparing_llm_limitation_solutions
QUESTION_ID: 29ff4635-1fc9-46e0-a04f-37da6590ea1a
QUESTION_KEY: rag_q1_comparing_solutions
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: A knowledge base is updated monthly and spans hundreds of documents. Which approach avoids both **retraining** and **context window limits** when the documents change?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_rag_vs_alternatives
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 6a535894-6a2d-490c-bc78-80a6f0a60121
OPTION_1: Prompt context injection, because it requires no infrastructure setup
OPTION_2_ID: d51ce512-6949-4827-9673-77d72615c747
OPTION_2: RAG, because it retrieves relevant chunks at query time from an external knowledge base
OPTION_3_ID: 3c386ae6-efa6-4066-b9ca-f08e74b7de76
OPTION_3: Fine-tuning, because the model internalises document knowledge after training
OPTION_4_ID: 077b02a0-30b5-4b1c-b028-db2237678499
OPTION_4: Prompt context injection, because it can handle unlimited document length
CORRECT_OPTION: OPTION_2
EXPLANATION: RAG retrieves up-to-date information at query time from an external knowledge base, so monthly updates require no retraining and no full-document injection — making it the only option that avoids both constraints simultaneously. Prompt context injection fails on context window limits with hundreds of documents, and fine-tuning requires a full retraining cycle whenever source documents change.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Pipeline Steps
CONCEPT: rag_retrieve_augment_generate_process
QUESTION_ID: 89bd3025-afc5-4007-ba95-88c4e5d35d8c
QUESTION_KEY: rag_q2_retrieve_augment_generate
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: In the RAG pipeline, what does the **Augment** step do with the information retrieved from the knowledge base?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_rag_augment_step
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 3be7f97b-3fb6-42fd-abc6-48e0fa996811
OPTION_1: It scores each retrieved chunk and discards those below a threshold
OPTION_2_ID: 276e9da6-c723-4377-98a2-21d7777d26cc
OPTION_2: It adds the retrieved information to the user's question to form the LLM's input
OPTION_3_ID: 33ed99f1-3fee-4b7d-b1d0-bbee112096f0
OPTION_3: It rewrites the user's question to match the language of the retrieved chunks
OPTION_4_ID: 265990af-31d7-48c9-8cae-03810dee106b
OPTION_4: It compresses the retrieved chunks into a shorter passage before generation
CORRECT_OPTION: OPTION_2
EXPLANATION: The Augment step combines the retrieved information with the user's original question, forming the enriched input that the LLM then uses to generate a grounded answer.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Document Loading
CONCEPT: selecting_document_loader_type
QUESTION_ID: 8860c215-b66e-4066-a608-ce113a5f5ecd
QUESTION_KEY: rag_q3_selecting_loader
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: A developer wants to ingest documents from Google Drive and Amazon S3 into a RAG pipeline. Which LangChain loader category is **most appropriate**, and why?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_loader_category_selection
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: f650c30a-695c-4cf8-adf2-1dbcf318cffb
OPTION_1: File loaders, because they handle any document format regardless of storage location
OPTION_2_ID: 5165f036-f9b6-41b4-a533-c8c5eddba5a0
OPTION_2: Webpage loaders, because cloud storage buckets expose public URLs like websites
OPTION_3_ID: 688e425b-0b67-4889-9e65-846d0b371b4f
OPTION_3: Database loaders, because cloud services store documents in structured tables
OPTION_4_ID: 76813728-1fff-4a3f-a84a-c8cad090cc07
OPTION_4: Cloud loaders, because this category is purpose-built for services like Google Drive and S3
CORRECT_OPTION: OPTION_4
EXPLANATION: Cloud loaders are specifically designed to connect to cloud storage services such as Google Drive, OneDrive, and Amazon S3. File loaders handle local documents, webpage loaders scrape web URLs, and database loaders query structured sources like SQL or MongoDB — none of which match cloud storage services.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Strategies
CONCEPT: splitting_strategy_tradeoffs
QUESTION_ID: 440824d0-e13f-4d7a-88f4-9dd1c614e379
QUESTION_KEY: rag_q4_splitting_tradeoffs
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Which splitting strategy preserves semantic meaning by attempting to split on paragraphs first, then sentences, then words, before falling back to characters?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: distinguish_document_splitting_strategies
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: c2195f44-54df-4a4a-955d-282e9b027ded
OPTION_1: Document structure-based splitting, which uses markup tags like HTML headers
OPTION_2_ID: 13a6debd-baf3-48bb-a81d-58795b857868
OPTION_2: Length-based splitting with a larger fixed character count
OPTION_3_ID: 861cce46-c1f0-4856-b12e-c878ff48fa0d
OPTION_3: Text structure-based splitting, which works through a hierarchy of natural boundaries
OPTION_4_ID: 3b019f16-b34a-4a36-a20e-da9d9214304e
OPTION_4: Length-based splitting with whitespace as the only delimiter
CORRECT_OPTION: OPTION_3
EXPLANATION: Text structure-based splitting uses a hierarchy of natural language boundaries — paragraphs, then sentences, then words — to avoid cutting text mid-sentence and preserve semantic coherence, unlike length-based splitting which cuts purely on character count.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Configuration
CONCEPT: configuring_chunk_size_overlap
QUESTION_ID: 73818be7-d3a1-4dae-8966-2d1fa2c443eb
QUESTION_KEY: rag_q5_chunk_size_overlap
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: When splitting a document into chunks, consecutive chunks are configured to share a portion of overlapping text. What problem does this overlap solve?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_chunk_overlap_purpose
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 7bad408c-32de-42f3-891e-38a0a0fe5eb3
OPTION_1: It reduces the total number of chunks produced, lowering storage requirements
OPTION_2_ID: 2fb9336c-5942-4d57-a906-cfc7bcd61a03
OPTION_2: It preserves context at chunk boundaries so meaning spanning two chunks is not lost
OPTION_3_ID: a178cfb4-4e9e-4d95-bb2f-527f5745a60a
OPTION_3: It ensures every chunk is the same length so the LLM receives uniform inputs
OPTION_4_ID: 7efa29ef-e0e3-46e1-960a-4862b922b4a6
OPTION_4: It allows the splitter to retry a failed split using the repeated characters
CORRECT_OPTION: OPTION_2
EXPLANATION: Overlapping text between consecutive chunks ensures that context spanning a boundary is preserved — without overlap, information that falls across a split point could be lost during retrieval.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Pipeline Stages
CONCEPT: rag_indexing_pipeline_stages
QUESTION_ID: 9e599130-a014-4194-b9f0-9ef10044fd5f
QUESTION_KEY: rag_q6_indexing_stages
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: In the RAG indexing pipeline, the `Store` stage saves numerical representations into a searchable index. Which stage **directly precedes** `Store` and produces those numerical representations?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_indexing_pipeline_order
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 65c916fa-523e-40ba-b41c-8acf552119f5
OPTION_1: `Load`, because documents must be ingested before any processing can occur
OPTION_2_ID: ddae48a3-070f-4066-8439-bf99e6f7a11a
OPTION_2: `Split`, because breaking text into chunks is the final step before storage
OPTION_3_ID: 8f2d00bf-d493-485b-8c98-d85769c004f6
OPTION_3: `Embed`, because text chunks are converted into vectors immediately before storage
OPTION_4_ID: 1a3aaa78-de34-4c45-bbb2-93bbed3bd5b7
OPTION_4: `Split`, because chunk boundaries determine which vectors are stored together
CORRECT_OPTION: OPTION_3
EXPLANATION: The `Embed` stage converts text chunks into numerical vectors, and those vectors are precisely what the `Store` stage saves into the searchable index — making `Embed` the stage that directly precedes `Store`. `Load` and `Split` are earlier prerequisite stages that produce text, not vectors.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Context Window Limitations
CONCEPT: context_window_impact_on_rag
QUESTION_ID: 1b34ef90-efaf-4f95-835c-2144e46d5159
QUESTION_KEY: rag_q7_context_window_impact
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Why does RAG retrieve only the relevant paragraphs from a document rather than passing the entire document to the LLM?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_context_window_constraint
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 3172e411-8613-470a-a0df-a517a2eeac54
OPTION_1: LLMs can only accept plain text, so documents must be split before any input is possible
OPTION_2_ID: 6885ee0c-35c9-4e55-b901-87baad8234d2
OPTION_2: LLMs have a limited context window and cannot process entire large documents at once
OPTION_3_ID: 6af5012e-6bfe-44b1-9f2f-6270ed568a28
OPTION_3: Passing a full document makes retrieval slower but the LLM can still generate a response
OPTION_4_ID: 636c6916-a187-4d45-85e1-7b48038578b6
OPTION_4: Sending the full document to the LLM increases cost but does not affect answer quality
CORRECT_OPTION: OPTION_2
EXPLANATION: LLMs have limited context windows, meaning they cannot process entire large documents at once — RAG addresses this by retrieving only the paragraphs most relevant to the user's question, keeping the input within the model's processing capacity.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Fine-Tuning vs RAG
CONCEPT: fine_tuning_vs_rag_tradeoffs
QUESTION_ID: 742a0d99-6d5b-4662-ae76-8f296d34e622
QUESTION_KEY: rag_q8_finetuning_vs_rag
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Both fine-tuning and RAG can specialise an LLM for specific documents. Which disadvantage applies to **fine-tuning** but not to RAG when source documents are updated frequently?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_finetuning_rag_tradeoffs
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: c8a890b0-7f4c-41ff-9ee4-7681c9f3b736
OPTION_1: It requires an external vector store to be queried at inference time
OPTION_2_ID: 774b5cf7-60b3-4088-ac2a-456f89687cdf
OPTION_2: The model must be retrained each time the source documents change
OPTION_3_ID: 75617fdf-68f8-493f-a65e-46412d8e18cd
OPTION_3: It requires a prompt template to inject retrieved context before every query
OPTION_4_ID: f3e44c78-944d-4c03-9400-27495a2656e4
OPTION_4: It cannot produce domain-specific answers without additional configuration
CORRECT_OPTION: OPTION_2
EXPLANATION: A key disadvantage of fine-tuning is that when source data changes the model must be fine-tuned again to incorporate the new knowledge, whereas RAG simply updates the external knowledge base without any retraining. Requiring an external vector store and prompt context injection are characteristics of RAG, not fine-tuning.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Text Splitting Strategies
CONCEPT: recursive_splitter_boundary_logic
QUESTION_ID: c6c90ab8-f6e9-467c-961d-e2b1a0620000
QUESTION_KEY: rag_q9_recursive_splitter_logic
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: `RecursiveCharacterTextSplitter` is preferred for generic text over a simple fixed-length splitter. What behaviour makes it better at preserving semantic meaning?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_recursive_splitter_behaviour
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: a62d9ec9-b237-4c44-b211-dccfa0b29e61
OPTION_1: It splits only on fixed character counts, producing perfectly uniform chunk sizes
OPTION_2_ID: c6159434-cdc3-4c29-b39f-b3a6167857df
OPTION_2: It attempts natural boundaries — paragraphs, then sentences, then words — before splitting on characters
OPTION_3_ID: a7f9df0b-d741-4f9c-907d-63ac6146ca19
OPTION_3: It merges short chunks together until each reaches the minimum chunk size
OPTION_4_ID: b3174cf8-e43d-471e-b2af-8256fc3ed829
OPTION_4: It splits exclusively on paragraph boundaries and discards any remaining text
CORRECT_OPTION: OPTION_2
EXPLANATION: `RecursiveCharacterTextSplitter` works through a hierarchy of natural boundaries — paragraphs first, then sentences, then words, then characters — so it avoids cutting text mid-sentence wherever possible, preserving semantic coherence better than a fixed-length splitter.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Embeddings — Provider Selection
CONCEPT: initializing_huggingface_embeddings
QUESTION_ID: 22286920-2fac-4631-876a-9680a73cab67
QUESTION_KEY: rag_q12_hf_embeddings_init
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: A team is choosing an embedding provider for a RAG application that will process confidential internal documents and must run at no cost. Which provider best fits these requirements, and why?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_embedding_provider_selection
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 104c2775-9e8c-40e7-84dc-abd0c809b7b8
OPTION_1: OpenAI, because it offers the highest-quality embeddings for enterprise use
OPTION_2_ID: 606ebc3b-b4aa-4ff5-bd62-dc87200ff97a
OPTION_2: Google Vertex, because it integrates directly with cloud storage services
OPTION_3_ID: 7a6fd86b-6a5f-473e-9c3e-646f9c9e4d77
OPTION_3: HuggingFace, because it is completely free, high quality, and privacy-preserving
OPTION_4_ID: 687d971c-c99b-4233-b0f1-a50158606ff7
OPTION_4: Cohere, because it provides a unified API for both embedding and generation
CORRECT_OPTION: OPTION_3
EXPLANATION: HuggingFace is chosen because it is completely free, produces high-quality embeddings, and preserves privacy — making it the right fit when cost and confidentiality are both constraints. The other providers are cloud-hosted services that may incur costs or send data to external servers.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: configuring_chromadb_vector_store
QUESTION_ID: 5bea026e-5a6c-46ac-8a83-a907930dbc44
QUESTION_KEY: rag_q13_chromadb_config
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: When initialising a ChromaDB vector store, why must an `embedding_function` be provided as a configuration parameter?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_vector_store_configuration
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 08d4bffa-1ee5-4e96-a4a0-5b1631b640af
OPTION_1: It sets the maximum number of documents the store can hold
OPTION_2_ID: 7bb927b2-1c1b-4252-b43a-83a50d73b8c7
OPTION_2: It tells the store which similarity metric to use when ranking results
OPTION_3_ID: b71a9c3c-467d-403f-81ab-a3de1f1ebc51
OPTION_3: It converts text into vectors so documents and queries can be compared numerically
OPTION_4_ID: e72f8540-870d-4601-8fe0-3bc7a05f5d5a
OPTION_4: It determines the local file path where the database is saved to disk
CORRECT_OPTION: OPTION_3
EXPLANATION: The `embedding_function` parameter provides the model that converts text into numerical vectors — without it, the store cannot represent documents or queries in a form that supports similarity search.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Scoring
CONCEPT: cosine_similarity_in_retrieval
QUESTION_ID: a65ca0a5-b853-4f65-acb1-3688e672a208
QUESTION_KEY: rag_q14_cosine_similarity
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Two text chunks produce embedding vectors that point in nearly opposite directions. What cosine similarity score does the retriever assign to this pair?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: cosine_similarity_in_retrieval
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 497689ac-a22c-4576-8411-9a3c7eb9dce3
OPTION_1: 1.0, indicating a perfect semantic match
OPTION_2_ID: 7ee1c237-5ac0-45b5-a8a5-502b2f865d6f
OPTION_2: 0.75, indicating a partial match
OPTION_3_ID: 2b4ae538-d908-49ac-af3b-5754466de9ce
OPTION_3: 0.0, indicating no relationship between the vectors
OPTION_4_ID: b30480d7-e3c5-4bdd-bf22-b2b3ac9323cf
OPTION_4: -1.0, indicating opposite meaning
CORRECT_OPTION: OPTION_4
EXPLANATION: The material states that vectors pointing in opposite directions have a cosine similarity of -1.0, representing opposite meaning, while vectors pointing in the same direction score 1.0.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Search
CONCEPT: implementing_similarity_search
QUESTION_ID: 09a4dd9e-4bf2-452d-8ddf-75625fce276e
QUESTION_KEY: rag_q15_similarity_search
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: What does the parameter k control in vector_store.similarity_search(query, k=2)?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: implementing_similarity_search
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 8eedae0c-e714-4f82-8646-89fbfb46c373
OPTION_1: The minimum cosine similarity threshold a chunk must exceed to be returned
OPTION_2_ID: 707a0617-4770-430d-a744-97fd9c0294f9
OPTION_2: The number of top semantically similar chunks returned by the search
OPTION_3_ID: 553e927a-2585-4816-b1c6-fb93268aabea
OPTION_3: The maximum character length of each retrieved chunk
OPTION_4_ID: 7aed26c8-65ee-4eab-bb97-8fb254369321
OPTION_4: The number of embedding dimensions used when comparing vectors
CORRECT_OPTION: OPTION_2
EXPLANATION: The material states that k=2 finds the top 2 most similar chunks, so k controls how many results the similarity search returns.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval and Generation
CONCEPT: building_retrieval_context_function
QUESTION_ID: c6035a79-c252-4356-98ab-4fa692579cb1
QUESTION_KEY: rag_q16_retrieval_context_fn
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: The `retrieve_context` function returns both a formatted context string and the original source document objects. Which RAG benefit does returning the **source document objects** directly enable?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_rag_trust_benefit
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 8e1d30cc-39a1-4bac-b41d-4d6f36e83304
OPTION_1: It allows the retriever to re-rank chunks based on their similarity scores
OPTION_2_ID: 5a15d646-3ae1-425f-b1cc-4807fb38d791
OPTION_2: It enables the caller to show users where the answer came from, increasing trust
OPTION_3_ID: 44a27a25-8cf2-4598-b88f-3b00cdfcdadf
OPTION_3: It lets the LLM select which chunks to include in its context window
OPTION_4_ID: 9f92327b-f1f2-472b-a282-dc0644f49f34
OPTION_4: It allows the system to merge overlapping chunks before generating a response
CORRECT_OPTION: OPTION_2
EXPLANATION: Returning the raw source document objects gives the caller the provenance data needed to display references to users — this directly supports the RAG benefit of increased user trust, because users can see the source of the information used to generate the answer.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Generation — LLM Prompt Construction
CONCEPT: constructing_llm_prompt_with_context
QUESTION_ID: 4bee3d88-0c4c-4df7-a1d3-9aaea2c78a46
QUESTION_KEY: rag_q17_llm_prompt_construction
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: In the docu_chat function, the retrieved context is embedded inside the system_message rather than the user message. What constraint does the system message impose on the LLM?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: constructing_llm_prompt_with_context
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: aa65b43b-a65b-418e-9ed1-456086183553
OPTION_1: The LLM must respond only in the language detected in the retrieved context
OPTION_2_ID: da586208-b554-47f2-85c7-6932d1d943e3
OPTION_2: The LLM must use only the provided context and must not fabricate new information
OPTION_3_ID: 3527dee5-6aea-49db-bafe-fb348e93d228
OPTION_3: The LLM must limit its response to the top-ranked chunk and ignore the others
OPTION_4_ID: c4e94665-4ac2-4fe6-84d0-360e4f1be51d
OPTION_4: The LLM must return the source document metadata alongside every answer
CORRECT_OPTION: OPTION_2
EXPLANATION: The system message instructs the LLM to "use only the following pieces of context to answer the question" and explicitly tells it not to make up any new information, grounding the response in the retrieved chunks.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: End-to-End RAG Pipeline
CONCEPT: end_to_end_rag_pipeline_flow
QUESTION_ID: 408f1178-4a35-4670-873f-def585e22c3d
QUESTION_KEY: rag_q18_e2e_pipeline_flow
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: At query time in the DocuChat pipeline, which sequence of operations produces the final answer?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: end_to_end_rag_pipeline_flow
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 5de64f14-2f94-45cb-8a9e-078556c5bb17
OPTION_1: Embed query → similarity search → augment prompt → LLM generates answer
OPTION_2_ID: 0d6cba5b-b593-47e6-8db0-335c82bd86e8
OPTION_2: Split query → embed query → fine-tune model → LLM generates answer
OPTION_3_ID: 11b449f2-6b3d-4df5-9b06-b0e0646d1d9c
OPTION_3: Load document → split document → embed chunks → LLM generates answer
OPTION_4_ID: 89a0103f-e440-4e00-b440-71a990f541e9
OPTION_4: Similarity search → re-embed chunks → augment prompt → store result
CORRECT_OPTION: OPTION_1
EXPLANATION: At query time the user question is converted to an embedding, compared against stored chunk embeddings via similarity search, the retrieved chunks augment the prompt, and the LLM generates a grounded answer — matching the Retrieve → Augment → Generate flow.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: vector_store_provider_comparison
QUESTION_ID: 162e3a21-ead7-4d58-b396-fe913e65f416
QUESTION_KEY: rag_q19_vector_store_comparison
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: When initialising ChromaDB, a developer must decide whether to set a `persist_directory`. What is the **consequence** of omitting this setting?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_vector_store_persistence
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 90735236-adcd-4071-80c5-cecb146c2d12
OPTION_1: Similarity search will use keyword matching instead of vector comparison
OPTION_2_ID: 5af947ae-99d4-4716-b54f-6c3612a38375
OPTION_2: The embedding model will need to be re-initialised on every query
OPTION_3_ID: 90045a59-86c2-469d-94d3-bdaef1cff95a
OPTION_3: The vector index exists only in memory and is lost when the session ends
OPTION_4_ID: 7a104d59-4d01-49fb-8209-7bf8b4b16fc7
OPTION_4: ChromaDB will reject documents that exceed the default chunk size limit
CORRECT_OPTION: OPTION_3
EXPLANATION: Without a `persist_directory`, ChromaDB stores the index only in memory — meaning all embeddings are lost as soon as the session ends and must be recreated from scratch on the next run. Setting `persist_directory` writes the index to disk so it survives across sessions.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Comparing LLM Solutions
CONCEPT: comparing_llm_limitation_solutions
QUESTION_ID: 419be79c-091f-4974-bba8-24dd5f229735
QUESTION_KEY: rag_q1_comparing_solutions_v2
BASE_QUESTION_KEYS: rag_q1_comparing_solutions
QUESTION_TEXT: Which limitation makes fine-tuning impractical for frequently changing document collections?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_rag_vs_alternatives
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 62bdfced-4f74-4162-9cf5-59f39bbdfdf8
OPTION_1: Fine-tuning cannot process documents longer than the context window
OPTION_2_ID: c8e975ce-ebf2-4417-bfae-307656e2ff41
OPTION_2: Fine-tuning requires retraining the model each time source data changes
OPTION_3_ID: 0e1926bd-ad32-47ad-b014-1aca655bb2f3
OPTION_3: Fine-tuning retrieves chunks at query time, causing high latency
OPTION_4_ID: a505a8f4-f7fe-4093-b203-bb6139464f8a
OPTION_4: Fine-tuning stores embeddings externally, making updates expensive
CORRECT_OPTION: OPTION_2
EXPLANATION: Fine-tuning embeds knowledge directly into the model's weights, so whenever source documents are updated, the entire fine-tuning process must be repeated. This makes it impractical for frequently changing document collections. Context window limits apply to prompt injection, not fine-tuning, and fine-tuning does not involve chunk retrieval or external embedding storage.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Comparing LLM Solutions
CONCEPT: comparing_llm_limitation_solutions
QUESTION_ID: c11318c0-594a-4f81-b347-4c712cbe8124
QUESTION_KEY: rag_q1_comparing_solutions_fill
BASE_QUESTION_KEYS: rag_q1_comparing_solutions
QUESTION_TEXT: Unlike fine-tuning, RAG does not require \_\_\_\_\_\_\_ when source documents are updated.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_rag_vs_alternatives
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 34c13272-cced-4ad1-a081-c125f49d42e5
OPTION_1: retraining the model
OPTION_2_ID: a578da11-e5fc-42e0-b057-547abdf4f0ca
OPTION_2: splitting documents into chunks
OPTION_3_ID: 504b3a55-daa3-4529-b8db-fe5251cca7e5
OPTION_3: storing vectors in a vector store
OPTION_4_ID: 8f8f3c3a-8613-4b73-b36f-66c6454e9b3b
OPTION_4: converting text into embeddings
CORRECT_OPTION: OPTION_1
EXPLANATION: RAG retrieves information from an external knowledge base at query time, so updating documents requires no retraining. Fine-tuning, by contrast, bakes knowledge into model weights and must be repeated whenever the data changes. Splitting, storing vectors, and creating embeddings are all steps within the RAG indexing pipeline itself.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Comparing LLM Solutions
CONCEPT: comparing_llm_limitation_solutions
QUESTION_ID: 4e8b55b4-4e9d-4069-91b4-0644d30025e5
QUESTION_KEY: rag_q1_comparing_solutions_tf_true
BASE_QUESTION_KEYS: rag_q1_comparing_solutions
QUESTION_TEXT: Prompt context injection is limited by the LLM's context window size, making it impractical when working with multiple large documents.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_rag_vs_alternatives
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: ecd80f56-8037-4213-85d6-dcd111ebf876
OPTION_1: True
OPTION_2_ID: bb791782-9ceb-4ae5-b7a6-8053f0c37e22
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: This statement is true. Prompt context injection requires pasting document content directly into the prompt, but LLMs have a limited context window. When documents are long or numerous, this limit is quickly exceeded, making the approach impractical for large or multi-document scenarios.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Comparing LLM Solutions
CONCEPT: comparing_llm_limitation_solutions
QUESTION_ID: ec50de91-c843-4625-9809-8cef2c374277
QUESTION_KEY: rag_q1_comparing_solutions_tf_false
BASE_QUESTION_KEYS: rag_q1_comparing_solutions
QUESTION_TEXT: Fine-tuning an LLM is the most cost-effective solution for keeping a model current with monthly document updates.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_rag_vs_alternatives
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: d16c8f32-e179-4167-b3e8-ee5970e9c603
OPTION_1: True
OPTION_2_ID: 871026ac-832a-4f3a-b363-f5a31bad0d01
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: This statement is false. Fine-tuning is described as expensive and computationally intensive, and it must be repeated every time the source data changes. For monthly updates, this cycle makes fine-tuning the least cost-effective option. RAG avoids retraining by retrieving updated information from an external knowledge base at query time.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Comparing LLM Solutions
CONCEPT: comparing_llm_limitation_solutions
QUESTION_ID: 6dc0599a-2674-4485-a4e1-467308f5fb0d
QUESTION_KEY: rag_q1_comparing_solutions_sb_two
BASE_QUESTION_KEYS: rag_q1_comparing_solutions
QUESTION_TEXT: **Statement I:** Prompt context injection requires no infrastructure setup but is constrained by the LLM's context window size.\n\n**Statement II:** RAG retrieves relevant chunks from an external knowledge base at query time, so document updates do not require model retraining.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_rag_vs_alternatives
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 06b6979b-316f-41ef-8728-263bd3815733
OPTION_1: Only Statement I
OPTION_2_ID: 8ba73105-76c7-49cc-859f-a2f11df6306b
OPTION_2: Only Statement II
OPTION_3_ID: fbb6ff82-be77-40a6-b416-c244c1b9fb57
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: 211fe34b-8f76-4b14-a1de-13a94ff6e7c3
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_3
EXPLANATION: Both statements are correct. Prompt context injection is described as requiring no setup and being free to use, but it is limited by the LLM's context window and is impractical for multiple large documents. RAG retrieves information from an external knowledge base at query time, meaning document updates require no retraining of the model.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Comparing LLM Solutions
CONCEPT: comparing_llm_limitation_solutions
QUESTION_ID: 942d1226-ff92-4689-8a70-313366ac659f
QUESTION_KEY: rag_q1_comparing_solutions_multi
BASE_QUESTION_KEYS: rag_q1_comparing_solutions
QUESTION_TEXT: Which of the following are stated disadvantages of fine-tuning an LLM on private documents?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_rag_vs_alternatives
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 81e846d9-7a3a-48ce-9f4d-e851221a6a7c
OPTION_1: It is expensive and computationally intensive
OPTION_2_ID: a11a176b-6d76-4bf4-9ab9-51c7e5ef9b15
OPTION_2: It requires retraining whenever the source data changes
OPTION_3_ID: 80a0cbb7-07db-4369-8028-c388733b645b
OPTION_3: It cannot process documents longer than the context window
OPTION_4_ID: 8a126429-096d-4c40-983a-f0328657cf6d
OPTION_4: It takes significant time to complete the fine-tuning process
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_4
EXPLANATION: Fine-tuning is explicitly described as expensive and computationally intensive, time-consuming, and requiring a full retraining cycle whenever source data changes. Context window limits apply to prompt context injection, not to fine-tuning, so Option 3 is incorrect.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Comparing LLM Solutions
CONCEPT: comparing_llm_limitation_solutions
QUESTION_ID: 63c6179b-eb90-46c4-84cc-1a97d98872d0
QUESTION_KEY: rag_q1_comparing_solutions_all
BASE_QUESTION_KEYS: rag_q1_comparing_solutions
QUESTION_TEXT: Which of the following are listed as benefits of RAG over the other two LLM solutions?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_rag_vs_alternatives
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 97527e4b-fa91-46e3-9e4a-2764234ad45b
OPTION_1: Answers are based on up-to-date data without retraining the model
OPTION_2_ID: c286f962-4e5e-4354-bee8-061a7d8364d9
OPTION_2: Responses are grounded in provided facts, decreasing hallucinations
OPTION_3_ID: 7139a6ec-fd85-4568-be46-2ae275810615
OPTION_3: Users can see the source of the information, increasing trust
OPTION_4_ID: f8be9be5-067c-4f5e-9832-92746b7c5ff1
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: All three options describe explicitly listed benefits of RAG. RAG provides current information without retraining, decreases hallucinations by grounding responses in retrieved facts, and increases user trust by making sources visible. All of the given options are therefore correct.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Comparing LLM Solutions
CONCEPT: comparing_llm_limitation_solutions
QUESTION_ID: 1e477138-2c62-4247-a192-78a9ba42464e
QUESTION_KEY: rag_q1_comparing_solutions_none
BASE_QUESTION_KEYS: rag_q1_comparing_solutions
QUESTION_TEXT: Which of the following correctly describes prompt context injection according to the material?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_rag_vs_alternatives
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 51b7ae64-e153-41f3-829c-f0d658028e63
OPTION_1: It requires expensive infrastructure and significant setup time
OPTION_2_ID: 81a5c690-382f-4133-befc-1ddf0cbf54aa
OPTION_2: It embeds document knowledge permanently into the model's weights
OPTION_3_ID: 6d99d013-5205-4fa5-9719-4f905e7b2662
OPTION_3: It retrieves relevant chunks from an external vector store at query time
OPTION_4_ID: b72b3379-1a97-4de5-9e47-532d849ffd60
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: None of the given options correctly describes prompt context injection. It requires no infrastructure setup and is free to use — not expensive. It does not embed knowledge into model weights (that is fine-tuning). It does not retrieve from a vector store (that is RAG). Prompt context injection simply means manually adding document content to the prompt before querying the LLM.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Comparing LLM Solutions
CONCEPT: comparing_llm_limitation_solutions
QUESTION_ID: ca3d22de-bdad-4c3a-931b-1ac5c4df8c97
QUESTION_KEY: rag_q1_comparing_solutions_match
BASE_QUESTION_KEYS: rag_q1_comparing_solutions
QUESTION_TEXT: Match each LLM solution in **List I** with its primary limitation in **List II**.\n\n| List I | List II |\n|---|---|\n| A. Prompt context injection | 1. Must be repeated every time source data changes |\n| B. Fine-tuning | 2. Cannot access local files or private databases |\n| C. Base LLM (no solution) | 3. Impractical when working with multiple large documents |
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_rag_vs_alternatives
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: f119f88d-0a53-49f5-8ec1-e5b535e22bae
OPTION_1: A-3, B-1, C-2
OPTION_2_ID: f2c9e9fc-35d7-4c4a-a2db-e4bdcb36e58d
OPTION_2: A-1, B-3, C-2
OPTION_3_ID: 47398203-f9d4-4572-9683-44c4c5ff7d9e
OPTION_3: A-2, B-3, C-1
OPTION_4_ID: 56518b4c-3ee2-49ea-a932-7ed0c4eb7c09
OPTION_4: A-3, B-2, C-1
CORRECT_OPTION: OPTION_1
EXPLANATION: The correct mapping is A-3, B-1, C-2. Prompt context injection is impractical when working with multiple large documents due to context window limits. Fine-tuning must be repeated every time source data changes. A base LLM with no solution cannot access local files or private databases, which is the core limitation RAG and the other approaches aim to address.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Pipeline Steps
CONCEPT: rag_retrieve_augment_generate_process
QUESTION_ID: 971a8128-dd98-4e33-9452-03b30cef9396
QUESTION_KEY: rag_q2_retrieve_augment_generate_v2
BASE_QUESTION_KEYS: rag_q2_retrieve_augment_generate
QUESTION_TEXT: Which of the following best describes the role of the Augment step in the RAG pipeline?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_rag_augment_step
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: fe0c878a-06b4-4024-b550-741eed749809
OPTION_1: It combines retrieved document chunks with the user's question as LLM input
OPTION_2_ID: 37943eed-9489-450a-9417-35a0425d8b18
OPTION_2: It converts the user's question into a numerical vector for searching
OPTION_3_ID: d1cd15d7-da6f-4f98-b6e4-28f5f385706a
OPTION_3: It ranks retrieved chunks by relevance and removes duplicates
OPTION_4_ID: 17b7f78f-9668-4573-adb5-d28835ee1bea
OPTION_4: It sends the retrieved chunks directly to the user as the final answer
CORRECT_OPTION: OPTION_1
EXPLANATION: The Augment step adds the retrieved information to the user's original question, forming the enriched input that the LLM uses to generate a grounded response. Option 1 correctly captures this combination of retrieved content and the user query.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Pipeline Steps
CONCEPT: rag_retrieve_augment_generate_process
QUESTION_ID: e9af1a84-835c-486a-a3df-adff3ddb8d8a
QUESTION_KEY: rag_q2_retrieve_augment_generate_fill
BASE_QUESTION_KEYS: rag_q2_retrieve_augment_generate
QUESTION_TEXT: In the RAG pipeline, the Augment step \_\_\_\_\_\_\_ the retrieved information to the user's question before passing it to the LLM.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_rag_augment_step
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 4789718b-dd39-407a-8d6c-d90af1fb754a
OPTION_1: adds (augments)
OPTION_2_ID: 65f41d55-5da1-49e1-b151-9f4086cdf328
OPTION_2: replaces
OPTION_3_ID: ac0e19c5-030c-479e-ac4a-10f50b0f2689
OPTION_3: compresses
OPTION_4_ID: cf989a6f-3b6c-453b-a0f8-22d1d0210684
OPTION_4: discards
CORRECT_OPTION: OPTION_1
EXPLANATION: The Augment step adds (augments) the retrieved information to the user's question, creating the enriched input the LLM uses to generate an accurate, grounded answer. "Adds (augments)" is the correct fill-in.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Pipeline Steps
CONCEPT: rag_retrieve_augment_generate_process
QUESTION_ID: 13936a68-6fb2-4e31-a2b1-a569654dda77
QUESTION_KEY: rag_q2_retrieve_augment_generate_tf_true
BASE_QUESTION_KEYS: rag_q2_retrieve_augment_generate
QUESTION_TEXT: In the RAG pipeline, the Augment step combines retrieved information with the user's question to form the input that the LLM uses for generation.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_rag_augment_step
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: e46d4e35-3808-4020-b643-ff30fbd8fba8
OPTION_1: True
OPTION_2_ID: a91eb6d8-7e57-4abc-b6a5-31443eb79bbc
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: This statement is true. The Augment step adds the retrieved information to the user's question, and the LLM then uses this combined input to generate a grounded answer.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Pipeline Steps
CONCEPT: rag_retrieve_augment_generate_process
QUESTION_ID: 5b5f7f69-1831-4ad6-b9a5-4d219e68b395
QUESTION_KEY: rag_q2_retrieve_augment_generate_tf_false
BASE_QUESTION_KEYS: rag_q2_retrieve_augment_generate
QUESTION_TEXT: In the RAG pipeline, the Augment step rewrites the user's question to match the language style of the retrieved document chunks.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_rag_augment_step
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 0e50059b-6a05-4889-a5d8-2cf3c9746c94
OPTION_1: True
OPTION_2_ID: 840e2d84-f5e0-42a1-a90a-dd67d65a7ea7
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: This statement is false. The Augment step does not rewrite the user's question; it adds the retrieved information to the user's original question to form the enriched input for the LLM.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Pipeline Steps
CONCEPT: rag_retrieve_augment_generate_process
QUESTION_ID: a217d8f3-4cd3-4c14-84f7-de7017528811
QUESTION_KEY: rag_q2_retrieve_augment_generate_sb_two
BASE_QUESTION_KEYS: rag_q2_retrieve_augment_generate
QUESTION_TEXT: **Statement I:** The Augment step adds retrieved information to the user's question to form the LLM's input.\n\n**Statement II:** The Generate step produces the final answer using both the retrieved information and the LLM's own knowledge.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_rag_augment_step
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: ac7d1f4c-a851-4e1c-9791-86f5f4c31854
OPTION_1: Only Statement I is correct
OPTION_2_ID: 5a2fa8a5-a08b-41a6-bad6-a4078bd8837a
OPTION_2: Only Statement II is correct
OPTION_3_ID: 8f5c04b7-b8ad-4939-9151-cef7250555ed
OPTION_3: Both Statement I and Statement II are correct
OPTION_4_ID: 3bb2edc4-2002-422c-9784-83f244fbed0d
OPTION_4: Neither Statement I nor Statement II is correct
CORRECT_OPTION: OPTION_3
EXPLANATION: Both statements are correct. Statement I accurately describes the Augment step as combining retrieved information with the user's question. Statement II correctly describes the Generate step as producing an answer using both retrieved information and the LLM's knowledge.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Pipeline Steps
CONCEPT: rag_retrieve_augment_generate_process
QUESTION_ID: b14c8345-c17f-4ca8-a2ec-dc1979bec3cd
QUESTION_KEY: rag_q2_retrieve_augment_generate_multi
BASE_QUESTION_KEYS: rag_q2_retrieve_augment_generate
QUESTION_TEXT: Which of the following are true about the Augment step in the RAG pipeline? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_rag_augment_step
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 2cd452ee-32a7-4288-8a0a-dac71c34b719
OPTION_1: It adds retrieved information to the user's question
OPTION_2_ID: 46c8759d-eade-432f-ad67-075082314214
OPTION_2: It forms the enriched input that is passed to the LLM
OPTION_3_ID: 20e0f470-2009-4bb0-881c-7045931b6214
OPTION_3: It converts document text into numerical vectors for storage
OPTION_4_ID: 2118268f-c172-496f-b786-fca7822daebd
OPTION_4: It scores and filters chunks before storing them in the vector store
CORRECT_OPTION: OPTION_1, OPTION_2
EXPLANATION: Options 1 and 2 are correct. The Augment step adds retrieved information to the user's question (Option 1) and this combined content forms the enriched input the LLM receives for generation (Option 2). Options 3 and 4 describe embedding and retrieval filtering processes, not the Augment step.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Pipeline Steps
CONCEPT: rag_retrieve_augment_generate_process
QUESTION_ID: b2394ac2-a14f-4f1b-8258-6606c1baef6d
QUESTION_KEY: rag_q2_retrieve_augment_generate_all
BASE_QUESTION_KEYS: rag_q2_retrieve_augment_generate
QUESTION_TEXT: Which of the following correctly describe what happens in the Augment step of the RAG pipeline?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_rag_augment_step
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: b392eb06-963d-4de0-bf27-e019a4206ac4
OPTION_1: Retrieved information is added to the user's original question
OPTION_2_ID: f2f62c46-8d70-45ec-ac2c-4e70e372a35f
OPTION_2: The combined content forms the input that is sent to the LLM
OPTION_3_ID: b86f0fc2-d18a-4883-b215-95c41bac5922
OPTION_3: The step bridges the Retrieve and Generate stages of the pipeline
OPTION_4_ID: a6ff3efd-af7b-4120-b270-7457ec68a8d3
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: All options are correct. The Augment step adds retrieved information to the user's question (Option 1), the combined content becomes the LLM's input (Option 2), and this step connects the Retrieve and Generate stages of the RAG pipeline (Option 3).
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Pipeline Steps
CONCEPT: rag_retrieve_augment_generate_process
QUESTION_ID: aea473a8-eb7c-4725-a724-ab2d903268ed
QUESTION_KEY: rag_q2_retrieve_augment_generate_none
BASE_QUESTION_KEYS: rag_q2_retrieve_augment_generate
QUESTION_TEXT: Which of the following correctly describes the Augment step in the RAG pipeline?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_rag_augment_step
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 20054c58-0b11-42ef-aa86-180c8e9e47a4
OPTION_1: It rewrites the user's question using vocabulary from retrieved chunks
OPTION_2_ID: f982d20a-b6d0-41e9-831a-64379cbd21be
OPTION_2: It compresses retrieved chunks into a single sentence before generation
OPTION_3_ID: 668d1e66-ed58-4791-9334-345daa1c552c
OPTION_3: It scores retrieved chunks and discards those below a similarity threshold
OPTION_4_ID: e0934327-7844-47e5-8985-fee5057116d0
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: None of the given options correctly describes the Augment step. The Augment step adds retrieved information to the user's original question to form the enriched input for the LLM — it does not rewrite, compress, or filter chunks.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Pipeline Steps
CONCEPT: rag_retrieve_augment_generate_process
QUESTION_ID: 0b6722d9-4c27-41c1-b362-2b1386c0cc07
QUESTION_KEY: rag_q2_retrieve_augment_generate_match
BASE_QUESTION_KEYS: rag_q2_retrieve_augment_generate
QUESTION_TEXT: Match each RAG pipeline step in **List I** with its correct description in **List II**.\n\n**List I**\nA. Retrieve\nB. Augment\nC. Generate\n\n**List II**\n1. Produce a final answer using retrieved information and LLM knowledge\n2. Find the most relevant information from the knowledge base\n3. Add retrieved information to the user's question to form the LLM's input
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_rag_augment_step
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: addc7487-5c9c-494b-a66f-395f80cbacc1
OPTION_1: A-2, B-3, C-1
OPTION_2_ID: 34f2535e-9099-4a1b-84c3-f164d4f607f6
OPTION_2: A-3, B-1, C-2
OPTION_3_ID: 0c3067a1-74dc-492c-8cf9-8fea28b43e87
OPTION_3: A-1, B-2, C-3
OPTION_4_ID: 7ed6f3b8-4698-4395-804f-d49edb33cb14
OPTION_4: A-2, B-1, C-3
CORRECT_OPTION: OPTION_1
EXPLANATION: The correct mapping is A-2, B-3, C-1. Retrieve (A) finds the most relevant information from the knowledge base; Augment (B) adds that retrieved information to the user's question to form the LLM's input; Generate (C) produces the final answer using both the retrieved information and the LLM's knowledge.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Document Loading
CONCEPT: selecting_document_loader_type
QUESTION_ID: 112a9732-7ede-4cf5-917e-dd26315dbdf1
QUESTION_KEY: rag_q3_selecting_loader_v2
BASE_QUESTION_KEYS: rag_q3_selecting_loader
QUESTION_TEXT: A developer needs to load data from a MongoDB database into a RAG pipeline. Which LangChain loader category should they use?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_loader_category_selection
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: abf09be3-a4ae-4287-bbde-e2b349a97ad3
OPTION_1: File loaders, because MongoDB exports data as flat files before ingestion
OPTION_2_ID: dc10e204-36d2-4f6d-983c-58af1626efa6
OPTION_2: Cloud loaders, because MongoDB is hosted on remote servers
OPTION_3_ID: 2e28534e-40c0-4444-8a39-5642097ab369
OPTION_3: Database loaders, because this category is designed for querying structured sources like MongoDB
OPTION_4_ID: 69b75e48-a250-44fe-b8ed-98661489e73a
OPTION_4: Webpage loaders, because MongoDB Atlas exposes a web-based interface
CORRECT_OPTION: OPTION_3
EXPLANATION: Database loaders are the correct category. The material explicitly lists MongoDBLoader under the Database loader category, which is purpose-built for querying structured data sources such as SQL databases and MongoDB. File, cloud, and webpage loaders serve entirely different source types.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Document Loading
CONCEPT: selecting_document_loader_type
QUESTION_ID: ee9c21b3-f2e9-4f5e-8468-1adcfacdc85d
QUESTION_KEY: rag_q3_selecting_loader_fill
BASE_QUESTION_KEYS: rag_q3_selecting_loader
QUESTION_TEXT: According to LangChain's loader categories, GoogleDriveLoader and S3Loader both belong to the \_\_\_\_\_\_\_ category.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_loader_category_selection
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 2576e22e-dcae-42a0-ad2e-fc12d5ce0cc0
OPTION_1: File loaders
OPTION_2_ID: 71541e38-ac3c-449b-a09b-9cc353c46944
OPTION_2: Cloud loaders
OPTION_3_ID: e25bde09-06b6-4d2a-8ebe-f94690dee3dd
OPTION_3: Database loaders
OPTION_4_ID: a55d47ba-d624-4dac-9740-925ebad6d761
OPTION_4: Webpage loaders
CORRECT_OPTION: OPTION_2
EXPLANATION: Cloud loaders is the correct fill-in. The material explicitly groups GoogleDriveLoader, OneDriveLoader, and S3Loader together under the Cloud loader category, which is designed for cloud storage services.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Document Loading
CONCEPT: selecting_document_loader_type
QUESTION_ID: aa549611-b19b-489a-bb79-d34a052c508d
QUESTION_KEY: rag_q3_selecting_loader_tf_true
BASE_QUESTION_KEYS: rag_q3_selecting_loader
QUESTION_TEXT: LangChain's WebBaseLoader and PlaywrightURLLoader are both classified under the Webpage loader category, used for scraping websites.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_loader_category_selection
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 64a56cbf-da64-4b1a-9afc-aaea94125115
OPTION_1: True
OPTION_2_ID: 1e4c9a01-c643-4f2f-94d4-2449102e8d05
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: This statement is true. The material explicitly lists WebBaseLoader and PlaywrightURLLoader together under the Webpage loader category, with the stated use case of scraping websites.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Document Loading
CONCEPT: selecting_document_loader_type
QUESTION_ID: 3fcb244e-984f-4f40-880b-cd5fdb27153b
QUESTION_KEY: rag_q3_selecting_loader_tf_false
BASE_QUESTION_KEYS: rag_q3_selecting_loader
QUESTION_TEXT: SQLDatabaseLoader is classified under the Cloud loader category in LangChain because SQL databases are often hosted on remote servers.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_loader_category_selection
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 05c41d4a-a9d0-49e6-a1a7-77dcbdc362fa
OPTION_1: True
OPTION_2_ID: 4630cb54-2a43-4528-99d7-3725d166b378
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: This statement is false. The material places SQLDatabaseLoader under the Database loader category, not the Cloud loader category. Cloud loaders are reserved for services like Google Drive, OneDrive, and S3.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Document Loading
CONCEPT: selecting_document_loader_type
QUESTION_ID: be0d29dd-37d2-4131-86e6-970171894aa3
QUESTION_KEY: rag_q3_selecting_loader_sb_two
BASE_QUESTION_KEYS: rag_q3_selecting_loader
QUESTION_TEXT: **Statement I:** LangChain provides over 100 Document Loaders covering file formats, webpages, cloud storage, and databases.\n\n**Statement II:** The File loader category in LangChain includes loaders such as TextLoader, PDFLoader, DocxLoader, and CSVLoader, intended for local documents.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_loader_category_selection
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 501409c7-b560-47b6-aca5-d2f42f07770d
OPTION_1: Only Statement I
OPTION_2_ID: 32cbc236-2050-48be-9504-0851cb8c2333
OPTION_2: Only Statement II
OPTION_3_ID: f3129150-8c35-47b8-be15-efb313aca304
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: f95e003c-6a6c-4c33-885c-bbfb7d052a1f
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_3
EXPLANATION: Both statements are correct. The material states that LangChain provides over 100 Document Loaders for various file formats and sources, and it explicitly lists TextLoader, PDFLoader, DocxLoader, and CSVLoader under the File loader category for local documents.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Document Loading
CONCEPT: selecting_document_loader_type
QUESTION_ID: 3e7f7239-b572-40a3-93a2-dfb6373f1524
QUESTION_KEY: rag_q3_selecting_loader_multi
BASE_QUESTION_KEYS: rag_q3_selecting_loader
QUESTION_TEXT: Which of the following loaders are correctly matched to the Cloud loader category in LangChain?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_loader_category_selection
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 18901e2c-30d6-48fc-883a-7cabb8462867
OPTION_1: GoogleDriveLoader
OPTION_2_ID: 0cc3d18a-3b97-4fed-ae60-aad7924e7f96
OPTION_2: OneDriveLoader
OPTION_3_ID: 3d793082-a374-491c-88cf-b5f95332f021
OPTION_3: WebBaseLoader
OPTION_4_ID: e4f68327-c15d-435f-918d-1973f0a9416b
OPTION_4: S3Loader
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_4
EXPLANATION: GoogleDriveLoader, OneDriveLoader, and S3Loader are all listed under the Cloud loader category in the material. WebBaseLoader belongs to the Webpage loader category and is used for scraping websites, not cloud storage.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Document Loading
CONCEPT: selecting_document_loader_type
QUESTION_ID: 0a78ff7e-cdca-4d4e-a989-5a470ec86dac
QUESTION_KEY: rag_q3_selecting_loader_all
BASE_QUESTION_KEYS: rag_q3_selecting_loader
QUESTION_TEXT: Which of the following are loader categories provided by LangChain for ingesting documents into a RAG pipeline?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_loader_category_selection
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 6ee5cb43-e22f-4b75-ba12-ca215ed0c6ab
OPTION_1: File loaders, for local document formats like PDF and CSV
OPTION_2_ID: 2b8239ac-c397-4fbf-b899-ab2caeabacb4
OPTION_2: Cloud loaders, for services like Google Drive and S3
OPTION_3_ID: 4bcf47c5-08bd-4a3d-a7c3-0f0778185499
OPTION_3: Database loaders, for querying sources like SQL and MongoDB
OPTION_4_ID: 95c5fc96-2f84-437f-b92b-1469fc0148db
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: All of the given options are correct. The material explicitly lists File loaders (TextLoader, PDFLoader, CSVLoader for local documents), Cloud loaders (GoogleDriveLoader, S3Loader for cloud storage), and Database loaders (SQLDatabaseLoader, MongoDBLoader for structured sources) as distinct LangChain loader categories.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Document Loading
CONCEPT: selecting_document_loader_type
QUESTION_ID: f530cb28-4eab-4f0c-aedf-2b020f77cec9
QUESTION_KEY: rag_q3_selecting_loader_none
BASE_QUESTION_KEYS: rag_q3_selecting_loader
QUESTION_TEXT: Which of the following correctly describes a LangChain loader category?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_loader_category_selection
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 7261e032-b23c-41f6-8089-be137b9c6eec
OPTION_1: File loaders are used to scrape and ingest content from public websites
OPTION_2_ID: b0480b1b-5f57-4e8f-8bfc-40f54fc0128f
OPTION_2: Cloud loaders are designed to query structured relational databases
OPTION_3_ID: 2211fe26-458d-46e0-9fa7-fc3ae98b4ab1
OPTION_3: Webpage loaders handle ingestion from services like Google Drive and OneDrive
OPTION_4_ID: 420c148a-c724-4bcc-b1fd-bbb90e38a9ae
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: None of the given options is correct. The material states that File loaders handle local document formats, Cloud loaders connect to services like Google Drive and S3, and Webpage loaders scrape websites — each option above swaps these definitions incorrectly.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Document Loading
CONCEPT: selecting_document_loader_type
QUESTION_ID: 0f2d81cd-c4e4-4ebc-9f31-8d2d40a727e1
QUESTION_KEY: rag_q3_selecting_loader_match
BASE_QUESTION_KEYS: rag_q3_selecting_loader
QUESTION_TEXT: Match each LangChain loader in **List I** with its correct category in **List II**.\n\n**List I**\nA. PyPDFLoader\nB. GoogleDriveLoader\nC. SQLDatabaseLoader\nD. WebBaseLoader\n\n**List II**\n1. Webpage loaders\n2. Database loaders\n3. Cloud loaders\n4. File loaders
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_loader_category_selection
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 142ff2a0-b0cc-4729-8aa7-ab30ebbce64a
OPTION_1: A-4, B-3, C-2, D-1
OPTION_2_ID: f48367cc-2401-47d7-bbc8-53cdd8bed1f7
OPTION_2: A-3, B-4, C-1, D-2
OPTION_3_ID: 00d39c4f-493b-469b-95b6-ecc37edb64a3
OPTION_3: A-4, B-1, C-3, D-2
OPTION_4_ID: 0c1a5c45-4cea-4359-b175-f52179afa72f
OPTION_4: A-2, B-3, C-4, D-1
CORRECT_OPTION: OPTION_1
EXPLANATION: A-4, B-3, C-2, D-1 is the correct mapping. The material lists PyPDFLoader under File loaders (local documents), GoogleDriveLoader under Cloud loaders, SQLDatabaseLoader under Database loaders, and WebBaseLoader under Webpage loaders (scraping websites).
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Strategies
CONCEPT: splitting_strategy_tradeoffs
QUESTION_ID: 9acbb4b2-ce07-40ce-8926-2fa0f6949d92
QUESTION_KEY: rag_q4_splitting_tradeoffs_v2
BASE_QUESTION_KEYS: rag_q4_splitting_tradeoffs
QUESTION_TEXT: What is the main drawback of length-based splitting compared to text structure-based splitting?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: distinguish_document_splitting_strategies
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 13794942-a632-4d8c-aace-987a7becda19
OPTION_1: It cannot handle documents longer than a fixed character limit
OPTION_2_ID: 268e33ac-c46c-4731-b344-f5d8e704b132
OPTION_2: It may cut text in the middle of sentences or ideas
OPTION_3_ID: 163a0ff1-21f4-4791-8963-2a69da62fbe7
OPTION_3: It requires documents to be in HTML or Markdown format
OPTION_4_ID: 2626ed7a-bec9-4ab7-b6f7-62bb920ed928
OPTION_4: It splits only on paragraph boundaries and ignores sentences
CORRECT_OPTION: OPTION_2
EXPLANATION: Length-based splitting cuts documents purely based on character count, which means it may cut text in the middle of sentences or ideas, unlike text structure-based splitting which respects natural language boundaries to preserve semantic coherence.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Strategies
CONCEPT: splitting_strategy_tradeoffs
QUESTION_ID: 1791ffa5-f7cb-4b67-9d09-fc66be34f226
QUESTION_KEY: rag_q4_splitting_tradeoffs_fill
BASE_QUESTION_KEYS: rag_q4_splitting_tradeoffs
QUESTION_TEXT: Text structure-based splitting uses a hierarchy of natural boundaries, trying paragraphs first, then sentences, then words, and finally \_\_\_\_\_\_\_ as a last resort.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: distinguish_document_splitting_strategies
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 60338422-688a-4417-b707-3a594557384b
OPTION_1: Characters
OPTION_2_ID: d635f232-5a94-42a4-bf79-087c4d7e026c
OPTION_2: HTML tags
OPTION_3_ID: 2dbb8d35-34d4-483c-8c84-892653189ba4
OPTION_3: Token counts
OPTION_4_ID: fa6276e9-db33-4602-a8f8-4a4db868b243
OPTION_4: Fixed chunk sizes
CORRECT_OPTION: OPTION_1
EXPLANATION: According to the hierarchy described for text structure-based splitting, after paragraphs, sentences, and words, the final fallback level is characters, ensuring the text is always split even when no higher-level boundary is found.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Strategies
CONCEPT: splitting_strategy_tradeoffs
QUESTION_ID: cfbedd56-24d3-4aef-9aa0-9d8a232f91eb
QUESTION_KEY: rag_q4_splitting_tradeoffs_tf_true
BASE_QUESTION_KEYS: rag_q4_splitting_tradeoffs
QUESTION_TEXT: Text structure-based splitting helps preserve semantic coherence by respecting natural language boundaries such as paragraphs and sentences before falling back to smaller units.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: distinguish_document_splitting_strategies
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 3cf9d96f-dea0-47e3-a6ec-b399c4e6f29b
OPTION_1: True
OPTION_2_ID: 42eba31f-eac9-4cbf-aaa3-0ea4927bb92d
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: Text structure-based splitting works through a hierarchy — paragraphs, sentences, words, then characters — which preserves semantic coherence by avoiding cuts in the middle of meaningful language units.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Strategies
CONCEPT: splitting_strategy_tradeoffs
QUESTION_ID: f9d0c7c1-bd8d-4ff8-89cd-5ee906e2c46c
QUESTION_KEY: rag_q4_splitting_tradeoffs_tf_false
BASE_QUESTION_KEYS: rag_q4_splitting_tradeoffs
QUESTION_TEXT: Document structure-based splitting is designed for plain text and uses a hierarchy of paragraphs, sentences, and words to determine split points.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: distinguish_document_splitting_strategies
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 0a22d79f-b7eb-44d6-9070-20e5e92030d9
OPTION_1: True
OPTION_2_ID: 57902c36-5cdc-4d1f-a00b-0280803745b3
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: Document structure-based splitting is designed for structured formats such as HTML, Markdown, or JSON, and splits based on their inherent structure. It is text structure-based splitting that uses the hierarchy of paragraphs, sentences, and words.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Strategies
CONCEPT: splitting_strategy_tradeoffs
QUESTION_ID: 7371a576-882b-4d96-b563-cebd3451b648
QUESTION_KEY: rag_q4_splitting_tradeoffs_sb_two
BASE_QUESTION_KEYS: rag_q4_splitting_tradeoffs
QUESTION_TEXT: Statement I: Length-based splitting produces consistent chunk sizes but may cut text mid-sentence because it splits purely on character count.\n\nStatement II: Document structure-based splitting is suited for formats like HTML and Markdown because it splits based on their inherent structural elements.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: distinguish_document_splitting_strategies
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 6fb3b8fc-959d-4a51-90f6-a109f6a9dc42
OPTION_1: Only Statement I
OPTION_2_ID: 33865058-6d38-4904-a58a-6f8ccf9d20fe
OPTION_2: Only Statement II
OPTION_3_ID: 759a91c6-4c66-4479-b0d0-4f25b4e460ac
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: 8d18695d-3f1e-4781-abee-cbfbaa56965c
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_3
EXPLANATION: Both statements are correct. Length-based splitting is consistent but may cut mid-sentence due to its purely character-count approach. Document structure-based splitting targets structured formats like HTML, Markdown, and JSON by using their inherent structural boundaries.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Strategies
CONCEPT: splitting_strategy_tradeoffs
QUESTION_ID: d47a7213-9071-44fa-9bde-88d67863d578
QUESTION_KEY: rag_q4_splitting_tradeoffs_multi
BASE_QUESTION_KEYS: rag_q4_splitting_tradeoffs
QUESTION_TEXT: Which of the following are listed as advantages of splitting documents into smaller chunks?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: distinguish_document_splitting_strategies
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 33e30d42-53d5-4e9e-8b9a-b3d4695062a3
OPTION_1: Efficient Retrieval
OPTION_2_ID: b2581e75-54c2-4704-ac6c-c1e55942d2f5
OPTION_2: Respects LLM context window limits
OPTION_3_ID: 93da7a7b-a5a1-4ff5-9432-3a4b9c9a3f33
OPTION_3: Eliminates the need for an embedding model
OPTION_4_ID: 27fb524b-dfc6-4ba4-b60b-2aa24ff5c4f8
OPTION_4: Improved Accuracy and Relevance
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_4
EXPLANATION: Efficient Retrieval, respecting LLM context window limits, and Improved Accuracy and Relevance are all explicitly listed as advantages of splitting. Eliminating the need for an embedding model is not mentioned and is incorrect — embeddings are still required after splitting.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Strategies
CONCEPT: splitting_strategy_tradeoffs
QUESTION_ID: 41e872bc-d428-47da-860b-b0ed7c29c376
QUESTION_KEY: rag_q4_splitting_tradeoffs_all
BASE_QUESTION_KEYS: rag_q4_splitting_tradeoffs
QUESTION_TEXT: Which of the following are splitting strategies described for breaking documents into chunks in a RAG pipeline?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: distinguish_document_splitting_strategies
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: b78a35fb-5045-4a19-b2d7-9c3b48e69665
OPTION_1: Length-based splitting on fixed character count
OPTION_2_ID: 0601ef14-a911-45af-9177-7da0d1fd6661
OPTION_2: Text structure-based splitting on natural language boundaries
OPTION_3_ID: d885c2f1-883e-49d2-924e-eb86bbd84db5
OPTION_3: Document structure-based splitting on markup or format structure
OPTION_4_ID: a43fea93-2a47-46e1-9780-5468a114bbd3
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: All three options are correct. The material explicitly describes length-based splitting, text structure-based splitting, and document structure-based splitting as the three strategies for breaking documents into chunks in a RAG pipeline.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Strategies
CONCEPT: splitting_strategy_tradeoffs
QUESTION_ID: a2c6f547-bdbf-43ec-8da2-0d807bf40857
QUESTION_KEY: rag_q4_splitting_tradeoffs_none
BASE_QUESTION_KEYS: rag_q4_splitting_tradeoffs
QUESTION_TEXT: Which of the following accurately describes text structure-based splitting as defined in the material?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: distinguish_document_splitting_strategies
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: d0c07224-0f6f-47e8-a7e1-058c0e80878e
OPTION_1: It splits documents based on token count to respect LLM input limits
OPTION_2_ID: 9ac21e7c-b8d3-4fa8-9dd4-b2b7fa58b29d
OPTION_2: It splits structured formats like HTML and JSON using markup tags
OPTION_3_ID: 796ba423-903f-4493-bdec-9601fd0969a9
OPTION_3: It splits purely on a fixed character count for consistent chunk sizes
OPTION_4_ID: cbdc607f-6e6a-48b7-8aca-e2b3665da90d
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: None of the given options correctly describes text structure-based splitting. Token-count splitting describes TokenTextSplitter, markup-based splitting describes document structure-based splitting, and fixed character count describes length-based splitting. Text structure-based splitting uses a hierarchy of paragraphs, sentences, words, and characters.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Strategies
CONCEPT: splitting_strategy_tradeoffs
QUESTION_ID: fcb98b12-a6bf-4894-8e5b-68ee01deb975
QUESTION_KEY: rag_q4_splitting_tradeoffs_match
BASE_QUESTION_KEYS: rag_q4_splitting_tradeoffs
QUESTION_TEXT: Match each splitting strategy in List I with its defining characteristic in List II.\n\n**List I**\nA. Length-based splitting\nB. Text structure-based splitting\nC. Document structure-based splitting\n\n**List II**\n1. Uses inherent format structure of HTML, Markdown, or JSON\n2. Splits purely based on character count regardless of language boundaries\n3. Works through a hierarchy of paragraphs, sentences, words, then characters
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: distinguish_document_splitting_strategies
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: defc1d29-d567-4964-83d0-283d6288c83c
OPTION_1: A-2, B-3, C-1
OPTION_2_ID: 33757a40-0816-49b7-9913-5645d8d2b37a
OPTION_2: A-3, B-1, C-2
OPTION_3_ID: fde13d3b-5c67-46bc-97c1-2ff1aec06852
OPTION_3: A-1, B-2, C-3
OPTION_4_ID: 1ccdce36-6b5d-4325-8847-25d574478256
OPTION_4: A-2, B-1, C-3
CORRECT_OPTION: OPTION_1
EXPLANATION: A-2 is correct because length-based splitting cuts purely on character count. B-3 is correct because text structure-based splitting uses a hierarchy of paragraphs, sentences, words, and characters. C-1 is correct because document structure-based splitting uses the inherent structure of formats like HTML, Markdown, or JSON.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Configuration
CONCEPT: configuring_chunk_size_overlap
QUESTION_ID: bba6d328-ebfc-44bf-a0e6-1c365bc265ba
QUESTION_KEY: rag_q5_chunk_size_overlap_v2
BASE_QUESTION_KEYS: rag_q5_chunk_size_overlap
QUESTION_TEXT: In the DocuChat implementation, the RecursiveCharacterTextSplitter is configured with chunk_size=1000 and chunk_overlap=200. What is the purpose of the chunk_overlap=200 setting?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_chunk_overlap_purpose
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 97052ed9-d557-4fde-b638-21e045a544b2
OPTION_1: It repeats 200 characters between adjacent chunks to preserve boundary context
OPTION_2_ID: 911df897-233a-4812-9cbf-109e406a7a1f
OPTION_2: It limits each chunk to a maximum of 200 characters in length
OPTION_3_ID: 8620cf5b-bc6c-4626-8463-99705765f8ac
OPTION_3: It skips 200 characters between chunks to reduce redundant content
OPTION_4_ID: 86dac928-79df-46b1-a979-69bb89ea5298
OPTION_4: It sets the minimum number of chunks the document must be split into
CORRECT_OPTION: OPTION_1
EXPLANATION: chunk_overlap=200 causes the splitter to repeat the last 200 characters of one chunk at the start of the next, ensuring that meaning spanning a split boundary is not lost during retrieval.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Configuration
CONCEPT: configuring_chunk_size_overlap
QUESTION_ID: aca74aa8-c96f-477f-96d4-78e4086b8ed1
QUESTION_KEY: rag_q5_chunk_size_overlap_fill
BASE_QUESTION_KEYS: rag_q5_chunk_size_overlap
QUESTION_TEXT: When splitting documents, a chunk_overlap value is set so that consecutive chunks share a portion of text, which helps preserve \_\_\_\_\_\_\_ at split boundaries.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_chunk_overlap_purpose
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 02ccecd3-8b82-486a-a86d-8ee5da0e6854
OPTION_1: context
OPTION_2_ID: 1645e9c8-4a02-4c61-9404-80d27388ba2a
OPTION_2: metadata
OPTION_3_ID: 09f16fbb-a98e-4639-b618-ea24b61156e6
OPTION_3: chunk count
OPTION_4_ID: 5f8fce9e-80a2-493d-859f-b1128f1d5a05
OPTION_4: token limits
CORRECT_OPTION: OPTION_1
EXPLANATION: The correct fill-in is "context." Overlapping text between consecutive chunks ensures that meaning or context spanning a boundary is not lost when the document is split for retrieval.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Configuration
CONCEPT: configuring_chunk_size_overlap
QUESTION_ID: 67fabab8-7ebc-4445-87a2-aee352899777
QUESTION_KEY: rag_q5_chunk_size_overlap_tf_true
BASE_QUESTION_KEYS: rag_q5_chunk_size_overlap
QUESTION_TEXT: Setting a chunk_overlap greater than zero causes consecutive document chunks to share some repeated text, helping retain meaning that spans a split boundary.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_chunk_overlap_purpose
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 25a42ca3-e679-4719-9976-0792dc0c6fb0
OPTION_1: True
OPTION_2_ID: e406ae5d-e7b3-4d31-8e7f-983d96b70353
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: This statement is true. A non-zero chunk_overlap repeats a portion of text between adjacent chunks, ensuring that context crossing a split point is preserved and not lost during retrieval.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Configuration
CONCEPT: configuring_chunk_size_overlap
QUESTION_ID: ec225edc-fdfb-4230-835f-60a2473868eb
QUESTION_KEY: rag_q5_chunk_size_overlap_tf_false
BASE_QUESTION_KEYS: rag_q5_chunk_size_overlap
QUESTION_TEXT: Chunk overlap is used to ensure all chunks produced from a document are exactly equal in length.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_chunk_overlap_purpose
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 87fe25cc-2944-43a1-86eb-9520efd28c4e
OPTION_1: True
OPTION_2_ID: f632645e-68e0-482a-b00e-b517a929b9e2
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: This statement is false. Chunk overlap repeats a portion of text between consecutive chunks to preserve context at boundaries — it does not enforce uniform chunk length.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Configuration
CONCEPT: configuring_chunk_size_overlap
QUESTION_ID: 38d488b1-ff24-4b6f-a399-a5ec463bcb8c
QUESTION_KEY: rag_q5_chunk_size_overlap_sb_two
BASE_QUESTION_KEYS: rag_q5_chunk_size_overlap
QUESTION_TEXT: Statement I: Chunk overlap repeats a portion of text between adjacent chunks so that context at split boundaries is not lost during retrieval. Statement II: Splitting documents into smaller chunks improves retrieval accuracy and respects LLM context window limits.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_chunk_overlap_purpose
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: d6c041e4-5848-499b-8365-d8a7efe84f63
OPTION_1: Only Statement I
OPTION_2_ID: fc0ff6c0-e5bb-47f0-88ff-648ff9c4aa1b
OPTION_2: Only Statement II
OPTION_3_ID: 85970194-ceb2-43f5-a6a9-6f4670399bed
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: 9d4a88e2-bb42-413b-b90c-0ead807c690d
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_3
EXPLANATION: Both statements are correct. Statement I accurately describes the purpose of chunk overlap — preserving boundary context. Statement II correctly states that splitting improves retrieval accuracy and respects LLM context window limits, as described in the material.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Configuration
CONCEPT: configuring_chunk_size_overlap
QUESTION_ID: d59dc979-861b-44fd-ac5f-ea9bd20580f5
QUESTION_KEY: rag_q5_chunk_size_overlap_multi
BASE_QUESTION_KEYS: rag_q5_chunk_size_overlap
QUESTION_TEXT: Which of the following are stated advantages of splitting documents into smaller chunks before storing them in a vector store?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_chunk_overlap_purpose
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: b9225432-8816-4bf5-b084-66cd6918cd96
OPTION_1: It respects LLM context window limits
OPTION_2_ID: 3d6c118e-8d9f-439d-8142-46e98f8d956a
OPTION_2: It improves retrieval accuracy and relevance
OPTION_3_ID: 5102e211-ba0a-42a7-8b7a-da463f597553
OPTION_3: It eliminates the need for an embedding model
OPTION_4_ID: 4c7f0337-f87c-41d4-97c8-d209b0ada9e0
OPTION_4: It reduces cost and latency during retrieval
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_4
EXPLANATION: Options 1, 2, and 4 are correct. The material explicitly lists "LLM Context Window Limits," "Improved Accuracy & Relevance," and "Cost & Latency" as advantages of splitting. Option 3 is incorrect — splitting does not remove the need for an embedding model.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Configuration
CONCEPT: configuring_chunk_size_overlap
QUESTION_ID: b383720d-957f-44b5-a783-ceee06b092ad
QUESTION_KEY: rag_q5_chunk_size_overlap_all
BASE_QUESTION_KEYS: rag_q5_chunk_size_overlap
QUESTION_TEXT: Which of the following are listed as advantages of splitting documents into smaller chunks in a RAG pipeline?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_chunk_overlap_purpose
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: d75f93a6-0faa-41b8-8941-d050a2ecbe96
OPTION_1: Efficient retrieval of relevant information
OPTION_2_ID: 7321e44a-302d-4dca-9348-1860aea07b59
OPTION_2: Improved accuracy and relevance of results
OPTION_3_ID: 083fa68f-3dfb-40ca-81fc-f2c2930e2f5e
OPTION_3: Reduced cost and latency during processing
OPTION_4_ID: 0387baa4-5bc1-42a8-9f1b-d5d613a00fa4
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: All of the given options are correct. The material explicitly lists "Efficient Retrieval," "Improved Accuracy & Relevance," and "Cost & Latency" among the stated advantages of splitting documents into smaller chunks.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Configuration
CONCEPT: configuring_chunk_size_overlap
QUESTION_ID: fe358d28-b3b4-4db2-bf79-b471d14da52b
QUESTION_KEY: rag_q5_chunk_size_overlap_none
BASE_QUESTION_KEYS: rag_q5_chunk_size_overlap
QUESTION_TEXT: Which of the following correctly describes the purpose of chunk_overlap in document splitting?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_chunk_overlap_purpose
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: f02eeb2f-6afb-40c5-a0ae-6ef2310e0974
OPTION_1: It reduces the total number of chunks to lower storage costs
OPTION_2_ID: ac3cd56a-290b-4bff-8fee-9ad571b6fe7f
OPTION_2: It guarantees every chunk contains exactly the same number of tokens
OPTION_3_ID: 5f936619-50e1-4e9f-8e0c-c5d7968d4ca7
OPTION_3: It allows the splitter to skip irrelevant sections of the document
OPTION_4_ID: 6a91a6db-b1ae-4a5d-90fd-b52f95dba766
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: None of the given options correctly describes chunk_overlap. Overlap repeats a portion of text between consecutive chunks to preserve context at boundaries — it does not reduce chunk count, enforce uniform token length, or skip sections.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Document Splitting Configuration
CONCEPT: configuring_chunk_size_overlap
QUESTION_ID: ba959e18-61ed-438d-9668-7416ead7338f
QUESTION_KEY: rag_q5_chunk_size_overlap_match
BASE_QUESTION_KEYS: rag_q5_chunk_size_overlap
QUESTION_TEXT: Match each splitting parameter or concept in List I with its correct description in List II.
**List I**
A. chunk_size
B. chunk_overlap
C. RecursiveCharacterTextSplitter
**List II**
1. Splits on natural boundaries such as paragraphs, sentences, and words
2. The maximum number of characters allowed in a single chunk
3. The number of characters repeated at the start of the next chunk to preserve boundary context
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_chunk_overlap_purpose
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: eceed1c2-e10c-41da-8240-bfbbebb77bad
OPTION_1: A-2, B-3, C-1
OPTION_2_ID: 008d8cf3-faf5-4ebb-af11-b038b2e55694
OPTION_2: A-3, B-1, C-2
OPTION_3_ID: c95c0189-2915-4e3c-a5fb-b9b8ae7f9754
OPTION_3: A-1, B-2, C-3
OPTION_4_ID: a5345968-f534-4e87-9c8d-9ab2d9650a65
OPTION_4: A-2, B-1, C-3
CORRECT_OPTION: OPTION_1
EXPLANATION: The correct mapping is A-2, B-3, C-1. chunk_size sets the maximum character length of each chunk; chunk_overlap repeats characters between consecutive chunks to preserve boundary context; RecursiveCharacterTextSplitter splits on natural boundaries like paragraphs, sentences, and words.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Pipeline Stages
CONCEPT: rag_indexing_pipeline_stages
QUESTION_ID: ad41da0c-ab88-4555-82ab-36ef408c6754
QUESTION_KEY: rag_q6_indexing_stages_v2
BASE_QUESTION_KEYS: rag_q6_indexing_stages
QUESTION_TEXT: What is the correct order of stages in the RAG indexing pipeline?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_indexing_pipeline_order
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: d3345686-f74e-414e-af6e-66f442b0ff39
OPTION_1: Load → Split → Embed → Store
OPTION_2_ID: ae947330-ed55-48de-bd13-d381e0f26813
OPTION_2: Split → Load → Embed → Store
OPTION_3_ID: 34910648-140d-4c5b-8430-96d1a8602b1c
OPTION_3: Load → Embed → Split → Store
OPTION_4_ID: a96d35f5-1be7-47f9-8d04-7c831d3dc3a1
OPTION_4: Load → Split → Store → Embed
CORRECT_OPTION: OPTION_1
EXPLANATION: The RAG indexing pipeline follows four sequential stages: Load (ingest documents), Split (break into chunks), Embed (convert chunks into vectors), and Store (save vectors in a searchable index). Any other ordering misplaces a stage that depends on the output of the one before it.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Pipeline Stages
CONCEPT: rag_indexing_pipeline_stages
QUESTION_ID: 84a6d2d8-634f-4b1a-960e-181f5ed43df8
QUESTION_KEY: rag_q6_indexing_stages_fill
BASE_QUESTION_KEYS: rag_q6_indexing_stages
QUESTION_TEXT: In the RAG indexing pipeline, the \_\_\_\_\_\_\_ stage converts text chunks into numerical vectors before they are saved into the vector store.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_indexing_pipeline_order
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: c88ab269-9b9d-4a68-9b80-a9848893d846
OPTION_1: Embed
OPTION_2_ID: 66725256-5572-42f8-9a35-3795a62e99b5
OPTION_2: Split
OPTION_3_ID: e48ce34c-56a9-4d40-9edb-ff36646c4354
OPTION_3: Load
OPTION_4_ID: 57fc5dfc-3bfb-47c0-8e2e-27f1fc884507
OPTION_4: Store
CORRECT_OPTION: OPTION_1
EXPLANATION: The Embed stage is responsible for converting text chunks into numerical vectors (embeddings). These vectors are what the Store stage then saves into the searchable index, making Embed the stage that fills the blank correctly.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Pipeline Stages
CONCEPT: rag_indexing_pipeline_stages
QUESTION_ID: abf6f0d5-7ca1-4f83-9bb4-282cb40a50c8
QUESTION_KEY: rag_q6_indexing_stages_tf_true
BASE_QUESTION_KEYS: rag_q6_indexing_stages
QUESTION_TEXT: The Split stage in RAG indexing must occur after the Load stage, because documents must be ingested before they can be broken into smaller chunks.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_indexing_pipeline_order
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 8c32f6ca-ca60-448e-bba3-10128a3b894c
OPTION_1: True
OPTION_2_ID: 16e3748c-bc88-459b-949f-c1c53f5a6ba3
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: This statement is true. The RAG indexing pipeline begins with Load, which ingests documents and makes them available for processing. Only after documents are loaded can the Split stage break them into smaller, structured sections. The pipeline order is Load → Split → Embed → Store.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Pipeline Stages
CONCEPT: rag_indexing_pipeline_stages
QUESTION_ID: d3adc40c-1f00-4d5f-a845-0e57d871c219
QUESTION_KEY: rag_q6_indexing_stages_tf_false
BASE_QUESTION_KEYS: rag_q6_indexing_stages
QUESTION_TEXT: In the RAG indexing pipeline, the Store stage directly precedes the Embed stage, saving chunks so they can be converted into vectors afterward.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_indexing_pipeline_order
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 96f2dcfa-a45e-4811-8a66-6edd72a5a17b
OPTION_1: True
OPTION_2_ID: c671a0c4-ee5d-4597-96b5-56ab1cf2fa79
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: This statement is false. The correct order is Embed → Store, not Store → Embed. The Embed stage converts text chunks into numerical vectors first, and the Store stage then saves those vectors into the searchable index. Store does not precede Embed.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Pipeline Stages
CONCEPT: rag_indexing_pipeline_stages
QUESTION_ID: e2603d21-b768-4215-84df-f99c7be0d7ee
QUESTION_KEY: rag_q6_indexing_stages_sb_two
BASE_QUESTION_KEYS: rag_q6_indexing_stages
QUESTION_TEXT: **Statement I:** The Load stage in RAG indexing ingests documents from various sources and makes them available for further processing.\n\n**Statement II:** The Embed stage produces text chunks by breaking large documents into smaller, structured sections.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_indexing_pipeline_order
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 054a1383-b2e9-46f9-b41c-ac182b7b4528
OPTION_1: Only Statement I
OPTION_2_ID: ea89f8be-f4c4-4d34-b1d8-fb3f078aa308
OPTION_2: Only Statement II
OPTION_3_ID: 9c7541b2-1548-4315-b426-eacb60f4c5ff
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: 7158656c-191c-4096-b5f0-8787396abbe0
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_1
EXPLANATION: Only Statement I is correct. The Load stage ingests documents from various sources so they are available for processing. Statement II is incorrect because producing text chunks by breaking documents into smaller sections is the role of the Split stage, not the Embed stage. The Embed stage converts those chunks into numerical vectors.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Pipeline Stages
CONCEPT: rag_indexing_pipeline_stages
QUESTION_ID: 30e23fce-5931-4836-aeb2-656372b7b575
QUESTION_KEY: rag_q6_indexing_stages_multi
BASE_QUESTION_KEYS: rag_q6_indexing_stages
QUESTION_TEXT: Which of the following statements about RAG indexing pipeline stages are correct?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_indexing_pipeline_order
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: bee1b83c-2c8b-4cf0-b4b2-d8cb6532cefa
OPTION_1: The Embed stage converts text chunks into numerical vectors
OPTION_2_ID: a4846b85-5618-413f-8e4a-517c87e48479
OPTION_2: The Store stage saves vectors into a searchable index
OPTION_3_ID: 75c2756c-d077-4156-9369-4d510bab981e
OPTION_3: The Load stage converts document text into embeddings
OPTION_4_ID: d170effc-cc2c-4b6a-8b52-fcb76dc5bcaf
OPTION_4: The Split stage stores chunks directly into the vector database
CORRECT_OPTION: OPTION_1, OPTION_2
EXPLANATION: OPTION_1 is correct because the Embed stage is explicitly responsible for converting text chunks into numerical vectors. OPTION_2 is correct because the Store stage saves those vectors into a searchable index. OPTION_3 is incorrect because Load only ingests documents; embedding is done by the Embed stage. OPTION_4 is incorrect because Split only breaks documents into chunks; storage is handled by the Store stage.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Pipeline Stages
CONCEPT: rag_indexing_pipeline_stages
QUESTION_ID: af16f3a7-854e-47e3-914e-e91214b4d143
QUESTION_KEY: rag_q6_indexing_stages_all
BASE_QUESTION_KEYS: rag_q6_indexing_stages
QUESTION_TEXT: Which of the following correctly describes a stage in the RAG indexing pipeline?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_indexing_pipeline_order
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 02dd4c24-520e-45d8-9520-abc3023d6028
OPTION_1: Load ingests documents from various sources for processing
OPTION_2_ID: 377c826a-7cbf-4ce5-a247-62ef767392d3
OPTION_2: Split breaks documents into smaller, structured sections
OPTION_3_ID: b4e6c3a3-e8df-44d5-8394-56dcba0921eb
OPTION_3: Store saves vectors into a searchable index for retrieval
OPTION_4_ID: 602bd175-faa2-4aa0-a4d3-76df80b1edbd
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: All of the given options are correct. Load ingests documents from various sources, Split breaks them into smaller structured sections, and Store saves the resulting vectors into a searchable index. Each option accurately describes a distinct stage in the RAG indexing pipeline.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Pipeline Stages
CONCEPT: rag_indexing_pipeline_stages
QUESTION_ID: 205fec69-d550-4bb4-a9ee-3cd385ff952d
QUESTION_KEY: rag_q6_indexing_stages_none
BASE_QUESTION_KEYS: rag_q6_indexing_stages
QUESTION_TEXT: Which of the following correctly describes the role of the Embed stage in the RAG indexing pipeline?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_indexing_pipeline_order
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 0f78a44b-6beb-4215-b3a0-95d3f14e8bcb
OPTION_1: Embed ingests documents from local files and cloud sources
OPTION_2_ID: f00cc498-5a79-4906-81a6-711294a3d88f
OPTION_2: Embed breaks large documents into smaller, structured chunks
OPTION_3_ID: 087a16ca-2d08-4e5b-8888-b3be41f38f3a
OPTION_3: Embed saves numerical vectors into a searchable vector store
OPTION_4_ID: 6ba4d86c-081c-4234-bcf7-1700d81de1fb
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: None of the given options correctly describes the Embed stage. Ingesting documents is the role of the Load stage, breaking documents into chunks is the role of the Split stage, and saving vectors into a vector store is the role of the Store stage. The Embed stage's actual role — converting text chunks into numerical vectors — is not represented by any of the options.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: RAG Indexing — Pipeline Stages
CONCEPT: rag_indexing_pipeline_stages
QUESTION_ID: 784dc930-54e7-46fb-85ed-3baac3fb01a0
QUESTION_KEY: rag_q6_indexing_stages_match
BASE_QUESTION_KEYS: rag_q6_indexing_stages
QUESTION_TEXT: Match each RAG indexing stage in **List I** with its correct action in **List II**.\n\n**List I**\nA. Load\nB. Split\nC. Embed\nD. Store\n\n**List II**\n1. Saves vectors into a searchable index\n2. Converts text chunks into numerical vectors\n3. Breaks documents into smaller, structured sections\n4. Ingests documents from various sources for processing
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_indexing_pipeline_order
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 9799d9f5-d58f-4597-b16d-1b391881aabc
OPTION_1: A-4, B-3, C-2, D-1
OPTION_2_ID: 0c2f9bae-84cf-4da8-9e07-743d9d9fafba
OPTION_2: A-3, B-4, C-1, D-2
OPTION_3_ID: afcddf50-f14e-48e0-b88e-b8818d6a3c2b
OPTION_3: A-4, B-2, C-3, D-1
OPTION_4_ID: 22366227-eed1-44b7-a74e-cecdd2973299
OPTION_4: A-1, B-3, C-4, D-2
CORRECT_OPTION: OPTION_1
EXPLANATION: The correct mapping is A-4 (Load ingests documents from various sources), B-3 (Split breaks documents into smaller structured sections), C-2 (Embed converts text chunks into numerical vectors), and D-1 (Store saves vectors into a searchable index). This reflects the exact four-stage RAG indexing pipeline described in the material.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Context Window Limitations
CONCEPT: context_window_impact_on_rag
QUESTION_ID: 804d0fd3-8653-4f58-9565-0037c5b3c201
QUESTION_KEY: rag_q7_context_window_impact_v2
BASE_QUESTION_KEYS: rag_q7_context_window_impact
QUESTION_TEXT: What problem does RAG solve by retrieving only relevant chunks instead of sending the full document to the LLM?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_context_window_constraint
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 7579612c-e17c-4718-b25d-786d4807fa24
OPTION_1: LLMs cannot read structured file formats like PDF without prior conversion
OPTION_2_ID: 054ce0a9-14b7-47ec-83a0-3496e968ddda
OPTION_2: LLMs have limited context windows and cannot process entire large documents
OPTION_3_ID: be960575-acc5-4041-804f-d73be161f079
OPTION_3: LLMs require documents to be translated into a single language before processing
OPTION_4_ID: 4ee0a1a9-d1ed-451f-b742-eba9c0816ae1
OPTION_4: LLMs reject inputs that contain more than one topic in a single request
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct because LLMs have limited context windows, meaning they cannot process entire large documents at once. RAG addresses this constraint by retrieving only the chunks most relevant to the user's question, keeping the input within the model's processing capacity.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Context Window Limitations
CONCEPT: context_window_impact_on_rag
QUESTION_ID: e48d17fa-ba95-461f-9802-9371d0549974
QUESTION_KEY: rag_q7_context_window_impact_fill
BASE_QUESTION_KEYS: rag_q7_context_window_impact
QUESTION_TEXT: LLMs have limited \_\_\_\_\_\_\_, which is why RAG retrieves only the relevant paragraphs from a document rather than passing the entire document to the model.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_context_window_constraint
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 8b1332f3-f7d9-4126-9b51-182622b507f8
OPTION_1: context windows
OPTION_2_ID: 6f969343-c38f-48d5-b432-8eef6313791f
OPTION_2: embedding dimensions
OPTION_3_ID: e1edc91c-9cc9-4973-a83d-a9c4707ae89e
OPTION_3: retrieval pipelines
OPTION_4_ID: 0821fd57-fd68-42d3-bc5a-4ca2162c55d1
OPTION_4: training datasets
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because LLMs have limited context windows, meaning they can only process a certain amount of text at once. RAG retrieves only relevant paragraphs to stay within this limit rather than passing the entire document.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Context Window Limitations
CONCEPT: context_window_impact_on_rag
QUESTION_ID: 61650175-6ade-4047-9872-df122e7ec998
QUESTION_KEY: rag_q7_context_window_impact_tf_true
BASE_QUESTION_KEYS: rag_q7_context_window_impact
QUESTION_TEXT: Even if an LLM could accept an entire document, finding specific information buried in pages of text is inefficient, which is a reason RAG retrieves only relevant chunks.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_context_window_constraint
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: d1c4a4b7-b8ca-461d-a4da-ab57b1b46baa
OPTION_1: True
OPTION_2_ID: dc2522e0-ce91-4bce-aacf-014704ec7dcb
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 (True) is correct. The material explicitly states that even if LLMs could process entire documents, finding specific information buried in pages of text is inefficient, reinforcing why RAG retrieves only the relevant chunks.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Context Window Limitations
CONCEPT: context_window_impact_on_rag
QUESTION_ID: 8e4984ad-0087-47ee-9579-2fe49a018db9
QUESTION_KEY: rag_q7_context_window_impact_tf_false
BASE_QUESTION_KEYS: rag_q7_context_window_impact
QUESTION_TEXT: RAG passes the entire document to the LLM because modern LLMs have unlimited context windows and can process any document size.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_context_window_constraint
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: f04dbe66-2bf4-4032-b031-d3385af4694e
OPTION_1: True
OPTION_2_ID: 9b09f400-5cf3-4294-871f-660bba6dfbc2
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 (False) is correct. LLMs have limited context windows and cannot process entire documents at once. RAG retrieves only the relevant paragraphs specifically to work within this constraint, not because context windows are unlimited.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Context Window Limitations
CONCEPT: context_window_impact_on_rag
QUESTION_ID: 0d6fb1cd-5e99-4de8-a719-cc5515632df6
QUESTION_KEY: rag_q7_context_window_impact_sb_two
BASE_QUESTION_KEYS: rag_q7_context_window_impact
QUESTION_TEXT: Statement I: LLMs have a limited context window and cannot process entire large documents at once.\n\nStatement II: Splitting documents into smaller chunks improves retrieval accuracy and respects LLM context window limits.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_context_window_constraint
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 1a1431b2-3ac3-47e3-a67f-7657e6fd9ec4
OPTION_1: Only Statement I
OPTION_2_ID: 01b79ac5-0412-4990-830d-d3f02f2822ba
OPTION_2: Only Statement II
OPTION_3_ID: 37aa091a-1723-461d-8ca9-d54cdc41482e
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: 22c45cb4-0fd8-4b44-ab44-fe8d0492bb1f
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_3
EXPLANATION: OPTION_3 is correct. Both statements are accurate. Statement I reflects that LLMs have limited context windows preventing full document processing. Statement II reflects that splitting documents respects those limits and improves retrieval accuracy, as stated in the material.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Context Window Limitations
CONCEPT: context_window_impact_on_rag
QUESTION_ID: 5f166e65-393f-4b81-bc56-a6abfbca8685
QUESTION_KEY: rag_q7_context_window_impact_multi
BASE_QUESTION_KEYS: rag_q7_context_window_impact
QUESTION_TEXT: Which of the following are valid reasons why RAG retrieves only relevant chunks rather than passing the entire document to the LLM?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_context_window_constraint
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: ddc0a79d-003f-4ad0-aeb1-4e44cba28567
OPTION_1: LLMs have a limited context window and cannot process entire large documents
OPTION_2_ID: 47add326-ad03-4d12-a9c7-87acf20138ed
OPTION_2: Finding specific information buried in pages of text is inefficient
OPTION_3_ID: 3c8cdb3c-df05-412e-94bb-d4b87d17e0aa
OPTION_3: LLMs can only accept inputs formatted as numbered lists
OPTION_4_ID: 30bcafcb-7bf4-46d8-b521-1745314712e5
OPTION_4: Retrieving chunks reduces cost and latency compared to full document input
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_4
EXPLANATION: OPTION_1, OPTION_2, and OPTION_4 are correct. The material states that LLMs have limited context windows, that locating specific information in full documents is inefficient, and that splitting and retrieving chunks reduces cost and latency. OPTION_3 is incorrect as no such formatting restriction is mentioned.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Context Window Limitations
CONCEPT: context_window_impact_on_rag
QUESTION_ID: 8948f633-9840-4a24-ad2e-9ebd8345c948
QUESTION_KEY: rag_q7_context_window_impact_all
BASE_QUESTION_KEYS: rag_q7_context_window_impact
QUESTION_TEXT: Which of the following are advantages of splitting documents into smaller chunks in a RAG pipeline?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_context_window_constraint
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: d410fd20-5092-43d1-af86-00b8d1eb8744
OPTION_1: Respects LLM context window limits by keeping input size manageable
OPTION_2_ID: fc275819-05fc-4018-a056-7e6bef4de692
OPTION_2: Improves retrieval accuracy by returning focused, relevant content
OPTION_3_ID: db121a0e-e8f9-476c-ae0d-179a866d1d8c
OPTION_3: Reduces cost and latency by processing smaller pieces of text
OPTION_4_ID: 84e4a44e-d00b-4a00-853f-5c72e42fd675
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 (All of the given options) is correct. The material explicitly lists respecting LLM context window limits, improving retrieval accuracy, and reducing cost and latency as advantages of splitting documents into smaller chunks in a RAG pipeline.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Context Window Limitations
CONCEPT: context_window_impact_on_rag
QUESTION_ID: 82da231a-acb3-44a1-a8a1-8b911853c423
QUESTION_KEY: rag_q7_context_window_impact_none
BASE_QUESTION_KEYS: rag_q7_context_window_impact
QUESTION_TEXT: Which of the following correctly describes why RAG retrieves only relevant chunks rather than passing the full document to the LLM?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_context_window_constraint
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 55cdd0e9-e3d8-43bf-b691-c7b5f49455b1
OPTION_1: LLMs reject documents that contain more than 10 pages of content
OPTION_2_ID: e8f4d898-62d2-47d0-8b9a-1b550d079745
OPTION_2: LLMs can only process documents written in English
OPTION_3_ID: 9db3f2cf-0cf7-4ae8-9837-57f446a9e145
OPTION_3: Passing a full document always produces lower-quality embeddings
OPTION_4_ID: 79a05929-1ed8-476e-99f9-edda2975022d
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 (None of the given options) is correct. None of the other options reflect what the material states. The actual reason is that LLMs have limited context windows and cannot process entire large documents at once, and finding specific information in full documents is inefficient.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Context Window Limitations
CONCEPT: context_window_impact_on_rag
QUESTION_ID: 5aefedb1-7546-4a80-9519-855dd2353d18
QUESTION_KEY: rag_q7_context_window_impact_match
BASE_QUESTION_KEYS: rag_q7_context_window_impact
QUESTION_TEXT: Match each RAG indexing step in List I with its correct description in List II.\n\n**List I**\nA. Load\nB. Split\nC. Embed\nD. Store\n\n**List II**\n1. Save vectors in a searchable database for retrieval\n2. Convert document sections into numerical vectors\n3. Break documents into smaller chunks to respect context limits\n4. Ingest documents from sources so they are available for processing
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_context_window_constraint
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 4baaf872-7fe3-4689-b8f2-3b4bd730f1d1
OPTION_1: A-4, B-3, C-2, D-1
OPTION_2_ID: bf73089f-8f67-46bf-bc70-e9bbf8de2030
OPTION_2: A-3, B-4, C-1, D-2
OPTION_3_ID: d9aaea3e-64bc-4e3b-825b-4694d6059356
OPTION_3: A-2, B-1, C-4, D-3
OPTION_4_ID: 573a22c0-86c8-484c-a16a-cacbae6d46e8
OPTION_4: A-4, B-2, C-3, D-1
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 (A-4, B-3, C-2, D-1) is correct. Load means ingesting documents from sources (4); Split means breaking documents into smaller chunks to respect context limits (3); Embed means converting sections into numerical vectors (2); Store means saving those vectors in a searchable database (1), as described in the material.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Fine-Tuning vs RAG
CONCEPT: fine_tuning_vs_rag_tradeoffs
QUESTION_ID: c489fcf3-8b47-4236-83f3-528d050f14fd
QUESTION_KEY: rag_q8_finetuning_vs_rag_v2
BASE_QUESTION_KEYS: rag_q8_finetuning_vs_rag
QUESTION_TEXT: Which statement correctly describes a disadvantage of fine-tuning compared to RAG?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_finetuning_rag_tradeoffs
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: cc7efa4d-0b05-4d2d-a9d3-fba1388b12dc
OPTION_1: Fine-tuning is expensive, computationally intensive, and takes significant time
OPTION_2_ID: 25d56812-eecf-42c2-aa6e-78433c1b16c5
OPTION_2: Fine-tuning requires an external vector store to be queried at inference time
OPTION_3_ID: 10453afa-467f-4a12-9898-88981c9442ca
OPTION_3: Fine-tuning requires retrieved context to be injected into every prompt
OPTION_4_ID: 994eacce-2abf-4fd7-9d79-df980281bbd9
OPTION_4: Fine-tuning cannot produce domain-specific answers without extra configuration
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct — fine-tuning is explicitly described as expensive, computationally intensive, and time-consuming. Requiring an external vector store and prompt context injection are characteristics of RAG, not fine-tuning, and fine-tuning does produce domain-specific answers by embedding knowledge directly into the model.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Fine-Tuning vs RAG
CONCEPT: fine_tuning_vs_rag_tradeoffs
QUESTION_ID: 8ecb8aa8-8217-4693-aa3d-b4134906a973
QUESTION_KEY: rag_q8_finetuning_vs_rag_fill
BASE_QUESTION_KEYS: rag_q8_finetuning_vs_rag
QUESTION_TEXT: When source documents change, fine-tuning requires the model to be \_\_\_\_\_\_\_ to incorporate the updated knowledge.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_finetuning_rag_tradeoffs
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 77008ecc-6470-4d73-ab36-c842d92a0308
OPTION_1: fine-tuned again
OPTION_2_ID: 851b3e54-cfda-4ba5-806b-70e96769893d
OPTION_2: re-indexed in a vector store
OPTION_3_ID: b418fbed-ef98-42f4-9740-6eaa6084a8fa
OPTION_3: prompted with new context
OPTION_4_ID: fbc0fb42-d008-4279-aad4-6bb7de593ab9
OPTION_4: connected to an external database
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct — a key disadvantage of fine-tuning is that if data changes, the model needs to be fine-tuned again. Re-indexing a vector store, injecting context into prompts, and connecting to an external database are all characteristics of RAG, not fine-tuning.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Fine-Tuning vs RAG
CONCEPT: fine_tuning_vs_rag_tradeoffs
QUESTION_ID: 0b7744f8-118b-45f6-9c29-d5280dba447b
QUESTION_KEY: rag_q8_finetuning_vs_rag_tf_true
BASE_QUESTION_KEYS: rag_q8_finetuning_vs_rag
QUESTION_TEXT: A fine-tuned model becomes an expert on specific documents, but requires no external vector store to be queried at inference time.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_finetuning_rag_tradeoffs
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 79024dd3-ee34-436c-ae5e-1954150c3fca
OPTION_1: True
OPTION_2_ID: f6c1635f-f730-4fea-bd63-19bf7ce15af3
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 (True) is correct — fine-tuning embeds knowledge directly into the model, making it an expert on the trained documents and eliminating the need for an external vector store at inference time. The external vector store is a characteristic of RAG, not fine-tuning.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Fine-Tuning vs RAG
CONCEPT: fine_tuning_vs_rag_tradeoffs
QUESTION_ID: 89c8be6b-c141-4857-a3fe-fed3af2acb7a
QUESTION_KEY: rag_q8_finetuning_vs_rag_tf_false
BASE_QUESTION_KEYS: rag_q8_finetuning_vs_rag
QUESTION_TEXT: Fine-tuning is the preferred approach when source documents are updated frequently because it does not require retraining after each update.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_finetuning_rag_tradeoffs
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: cf6b8e01-ca96-41bc-89ab-2cc77cef6dd0
OPTION_1: True
OPTION_2_ID: 61052975-00a2-4ec6-a3d7-f9836bdb5aae
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 (False) is correct — fine-tuning is explicitly described as requiring the model to be fine-tuned again whenever data changes, making it poorly suited for frequently updated documents. RAG is the approach that handles updates without retraining by simply refreshing the external knowledge base.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Fine-Tuning vs RAG
CONCEPT: fine_tuning_vs_rag_tradeoffs
QUESTION_ID: 827263b4-2243-4eef-93c0-edea6dcb3620
QUESTION_KEY: rag_q8_finetuning_vs_rag_sb_two
BASE_QUESTION_KEYS: rag_q8_finetuning_vs_rag
QUESTION_TEXT: **Statement I:** Fine-tuning produces fast responses because knowledge is built into the model and no external retrieval step is needed at inference time.\n\n**Statement II:** Fine-tuning eliminates the need to include context in the prompt because the model's knowledge is already embedded during training.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_finetuning_rag_tradeoffs
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 6e6e8467-7a92-4cc9-8250-c8e7213fe65c
OPTION_1: Only Statement I
OPTION_2_ID: 9ab11cd4-3498-45c2-b6cd-c45102f6d801
OPTION_2: Only Statement II
OPTION_3_ID: 554032a5-c8ea-4651-8e52-13d635f2ffa7
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: a1952a26-0df3-4910-bfb2-3eb36411d486
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_3
EXPLANATION: OPTION_3 is correct — both statements are true. Fine-tuning produces fast responses because knowledge is built into the model, removing the need for an external retrieval step. It also removes the need to include context in the prompt since the knowledge is already embedded in the model during training. Both advantages are explicitly stated in the material.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Fine-Tuning vs RAG
CONCEPT: fine_tuning_vs_rag_tradeoffs
QUESTION_ID: f72bdbed-3d7a-4cd0-8fc6-feb55e6032d4
QUESTION_KEY: rag_q8_finetuning_vs_rag_multi
BASE_QUESTION_KEYS: rag_q8_finetuning_vs_rag
QUESTION_TEXT: Which of the following are disadvantages of fine-tuning an LLM on specific documents?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_finetuning_rag_tradeoffs
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 0753785b-3d3f-4f33-970c-769ad345d420
OPTION_1: It is expensive and computationally intensive to perform
OPTION_2_ID: ea11fa79-c30d-4423-a6ef-f5dab0d3d926
OPTION_2: If source data changes, the model must be fine-tuned again
OPTION_3_ID: c4889746-5d4a-488d-bc80-a65a66cb69b4
OPTION_3: It requires a vector store to retrieve relevant chunks at query time
OPTION_4_ID: 84c016a2-c18f-4273-afc1-ffa64fc8322b
OPTION_4: It requires context to be injected into the prompt before every query
CORRECT_OPTION: OPTION_1, OPTION_2
EXPLANATION: OPTION_1 and OPTION_2 are correct — fine-tuning is explicitly described as expensive, computationally intensive, and requiring retraining whenever data changes. Requiring a vector store (OPTION_3) and prompt context injection (OPTION_4) are characteristics of RAG, not fine-tuning.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Fine-Tuning vs RAG
CONCEPT: fine_tuning_vs_rag_tradeoffs
QUESTION_ID: 05cbf295-c62b-4c81-80c5-1b4ee41a3102
QUESTION_KEY: rag_q8_finetuning_vs_rag_all
BASE_QUESTION_KEYS: rag_q8_finetuning_vs_rag
QUESTION_TEXT: Which of the following are stated advantages of fine-tuning an LLM on specific documents?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_finetuning_rag_tradeoffs
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 51e27d92-5b90-4d24-a99a-13f645dac101
OPTION_1: The model becomes an expert on the trained documents
OPTION_2_ID: fedfcf35-427b-4264-bae4-4564d889017e
OPTION_2: Responses are fast because knowledge is already built into the model
OPTION_3_ID: dcd8d6eb-6459-4cbc-9663-ff39dddacba0
OPTION_3: No context needs to be included in the prompt at query time
OPTION_4_ID: 08d2771d-b55b-4010-8bce-bd2675e14b37
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 (All of the given options) is correct — all three preceding options are explicitly listed as advantages of fine-tuning: the model becomes a domain expert, it produces fast responses because knowledge is built in, and there is no need to include context in the prompt.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Fine-Tuning vs RAG
CONCEPT: fine_tuning_vs_rag_tradeoffs
QUESTION_ID: b2580e19-b507-48fb-81b3-eb6457dd2565
QUESTION_KEY: rag_q8_finetuning_vs_rag_none
BASE_QUESTION_KEYS: rag_q8_finetuning_vs_rag
QUESTION_TEXT: Which of the following is a disadvantage of fine-tuning an LLM on specific documents?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_finetuning_rag_tradeoffs
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 0857b66f-349a-4a1c-80e6-caf507542425
OPTION_1: It requires a vector store to be queried at every inference step
OPTION_2_ID: c3c5af4c-1617-45f1-a4ef-40f78052db53
OPTION_2: It requires retrieved context to be injected into every prompt
OPTION_3_ID: 2cdcd7e1-248b-4ba2-bc2e-6f065987220d
OPTION_3: It cannot produce domain-specific answers without extra configuration
OPTION_4_ID: 5a5e1ac8-ad47-4023-8839-50f6c013df60
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 (None of the given options) is correct — all three preceding options describe characteristics of RAG, not fine-tuning. Requiring a vector store at inference and prompt context injection are RAG features, and fine-tuning explicitly makes the model a domain expert, so it can produce domain-specific answers without additional configuration.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Fine-Tuning vs RAG
CONCEPT: fine_tuning_vs_rag_tradeoffs
QUESTION_ID: 39a55b5f-71b5-48e7-aa85-deb38b8132ce
QUESTION_KEY: rag_q8_finetuning_vs_rag_match
BASE_QUESTION_KEYS: rag_q8_finetuning_vs_rag
QUESTION_TEXT: Match each characteristic in **List I** with the approach it describes in **List II**.\n\n**List I**\nA. Requires retraining when source documents change\nB. Updates knowledge by refreshing an external knowledge base\nC. Embeds domain knowledge directly into model weights\n\n**List II**\n1. RAG\n2. Fine-Tuning\n3. RAG
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: compare_finetuning_rag_tradeoffs
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 3316a613-db7b-4591-872a-51f97f77aac2
OPTION_1: A-2, B-1, C-2
OPTION_2_ID: 29a44014-a91f-44d4-9c30-b93492d186cb
OPTION_2: A-1, B-2, C-1
OPTION_3_ID: 80037e1c-a0bb-45b3-8eaa-6daff4dc975c
OPTION_3: A-2, B-3, C-2
OPTION_4_ID: a6cfe8a1-1597-46d9-9895-0e0ed0a8a067
OPTION_4: A-1, B-3, C-2
CORRECT_OPTION: OPTION_3
EXPLANATION: OPTION_3 (A-2, B-3, C-2) is correct — requiring retraining when documents change (A) is a disadvantage of Fine-Tuning (2); updating knowledge by refreshing an external knowledge base (B) is a characteristic of RAG (3); and embedding domain knowledge directly into model weights (C) is how Fine-Tuning (2) works.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Text Splitting Strategies
CONCEPT: recursive_splitter_boundary_logic
QUESTION_ID: a290322f-3741-41d5-a217-7ae3be1fb1e7
QUESTION_KEY: rag_q9_recursive_splitter_logic_v2
BASE_QUESTION_KEYS: rag_q9_recursive_splitter_logic
QUESTION_TEXT: Which hierarchy does `RecursiveCharacterTextSplitter` follow when splitting generic text?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_recursive_splitter_behaviour
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 8ad968f7-7f6f-4736-9e4b-65973e5378fc
OPTION_1: Paragraphs → sentences → words → characters
OPTION_2_ID: 4f6b3762-aa22-4b73-9fb8-bef0f098af71
OPTION_2: Characters → words → sentences → paragraphs
OPTION_3_ID: c9e2170f-e499-4e32-9caa-e95fcbd2f8da
OPTION_3: Tokens → sentences → paragraphs → documents
OPTION_4_ID: 3b1053ef-646f-4477-beb8-c82599320029
OPTION_4: Words → paragraphs → characters → sentences
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. `RecursiveCharacterTextSplitter` tries to split on paragraphs first, then sentences, then words, and finally individual characters — working from the largest natural boundary down to the smallest to preserve semantic coherence.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Text Splitting Strategies
CONCEPT: recursive_splitter_boundary_logic
QUESTION_ID: 673b57bf-06f2-4c4b-a11d-c38cacafaa2f
QUESTION_KEY: rag_q9_recursive_splitter_logic_fill
BASE_QUESTION_KEYS: rag_q9_recursive_splitter_logic
QUESTION_TEXT: `RecursiveCharacterTextSplitter` preserves semantic coherence by splitting on \_\_\_\_\_\_\_ before falling back to smaller boundaries like sentences or words.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_recursive_splitter_behaviour
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: b7d8509b-57c0-4a48-95bb-f646b6289dfa
OPTION_1: paragraphs
OPTION_2_ID: bdd5ee61-1e0d-4e80-aaf4-cff64a916144
OPTION_2: fixed character counts
OPTION_3_ID: c57fbb04-ceea-434c-8528-b6e888b6c9e4
OPTION_3: token limits
OPTION_4_ID: e34d2771-6d5d-4ed0-9d03-809ec0ab4f0c
OPTION_4: HTML tags
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. The splitter's hierarchy begins with paragraphs (`\n\n`) as the first boundary it attempts, then moves to sentences, words, and finally characters — so paragraphs are the outermost natural boundary it tries first.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Text Splitting Strategies
CONCEPT: recursive_splitter_boundary_logic
QUESTION_ID: 82a74461-3cde-4f6c-957d-acf90f38d5b1
QUESTION_KEY: rag_q9_recursive_splitter_logic_tf_true
BASE_QUESTION_KEYS: rag_q9_recursive_splitter_logic
QUESTION_TEXT: `RecursiveCharacterTextSplitter` tries paragraph boundaries before sentence boundaries when splitting a document.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_recursive_splitter_behaviour
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 38148015-63f6-46eb-98c5-8c9f7d4c2bdc
OPTION_1: True
OPTION_2_ID: e6323cf9-2b5f-4696-8780-03bb4a4e813d
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 (True) is correct. The splitter's hierarchy places paragraphs (`\n\n`) at the top, meaning it attempts to split on paragraph boundaries first, only moving to sentence boundaries if the paragraph split is insufficient.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Text Splitting Strategies
CONCEPT: recursive_splitter_boundary_logic
QUESTION_ID: 1b60eb1e-4a15-47de-81ef-fd53659ff42d
QUESTION_KEY: rag_q9_recursive_splitter_logic_tf_false
BASE_QUESTION_KEYS: rag_q9_recursive_splitter_logic
QUESTION_TEXT: `RecursiveCharacterTextSplitter` splits exclusively on paragraph boundaries and discards any text that does not align with a paragraph break.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_recursive_splitter_behaviour
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 9e5abb08-597b-4b12-8dd3-7980b609cb36
OPTION_1: True
OPTION_2_ID: 28e34cff-c1e1-406e-81ca-619636e70715
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 (False) is correct. `RecursiveCharacterTextSplitter` does not discard text or restrict itself to paragraphs alone; it falls back through sentences, words, and finally characters to ensure all text is retained in chunks.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Text Splitting Strategies
CONCEPT: recursive_splitter_boundary_logic
QUESTION_ID: c792fd8f-5d16-4b15-b595-36192c42ee4f
QUESTION_KEY: rag_q9_recursive_splitter_logic_sb_two
BASE_QUESTION_KEYS: rag_q9_recursive_splitter_logic
QUESTION_TEXT: Statement I: `RecursiveCharacterTextSplitter` respects natural language structure by trying paragraph, sentence, and word boundaries before splitting on characters. Statement II: `CharacterTextSplitter` splits documents using the same hierarchical boundary logic as `RecursiveCharacterTextSplitter`.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_recursive_splitter_behaviour
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 40b24358-88ec-498d-b4e0-1a9daf9f7b62
OPTION_1: Only Statement I
OPTION_2_ID: d4628618-912b-4a89-b451-e244f168cfff
OPTION_2: Only Statement II
OPTION_3_ID: f8cf4149-6f48-4e00-971f-0eede1f84118
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: 7ec99c0a-1169-47b8-93ad-1d285ec1d2cf
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Statement I accurately describes `RecursiveCharacterTextSplitter`'s hierarchical boundary logic. Statement II is false — `CharacterTextSplitter` splits on a fixed character count, not through a hierarchy of natural boundaries.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Text Splitting Strategies
CONCEPT: recursive_splitter_boundary_logic
QUESTION_ID: 7775e7eb-6863-48f4-aa23-0509e468baea
QUESTION_KEY: rag_q9_recursive_splitter_logic_multi
BASE_QUESTION_KEYS: rag_q9_recursive_splitter_logic
QUESTION_TEXT: Which of the following are advantages of using `RecursiveCharacterTextSplitter` over a fixed-length splitter? Select all that apply.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_recursive_splitter_behaviour
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: a1528f76-420a-43eb-8375-56ee4ae5fc03
OPTION_1: It avoids cutting text mid-sentence by trying natural boundaries first
OPTION_2_ID: f802419a-8252-4260-bad4-d252195dd947
OPTION_2: It preserves semantic coherence across chunk boundaries
OPTION_3_ID: ce5335df-1344-4625-a21f-0e3c0836a60c
OPTION_3: It produces perfectly uniform chunk sizes regardless of content
OPTION_4_ID: 4f6567b9-5354-4297-9812-e5bcef35ac61
OPTION_4: It splits on fixed character count without considering text structure
CORRECT_OPTION: OPTION_1, OPTION_2
EXPLANATION: OPTION_1 and OPTION_2 are correct. By working through a hierarchy of paragraphs, sentences, words, and characters, `RecursiveCharacterTextSplitter` avoids mid-sentence cuts and maintains semantic coherence. OPTION_3 and OPTION_4 describe fixed-length splitting, not recursive splitting.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Text Splitting Strategies
CONCEPT: recursive_splitter_boundary_logic
QUESTION_ID: c6f07ca1-a0fd-4cbe-b693-b2af8eec754b
QUESTION_KEY: rag_q9_recursive_splitter_logic_all
BASE_QUESTION_KEYS: rag_q9_recursive_splitter_logic
QUESTION_TEXT: Which of the following correctly describe the boundary types that `RecursiveCharacterTextSplitter` uses in its splitting hierarchy?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_recursive_splitter_behaviour
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 7a35f520-7368-4043-9a7b-101c90105448
OPTION_1: Paragraph breaks (`\n\n`) are used as the first splitting boundary
OPTION_2_ID: 5af9ee85-05ee-464d-b1c0-df5b0bddbc9d
OPTION_2: Sentence-ending punctuation (`.`, `!`, `?`) is used as a fallback boundary
OPTION_3_ID: f289052f-14b9-4d43-aeb6-23cec37df944
OPTION_3: Word spaces are used when sentence boundaries are insufficient
OPTION_4_ID: 5bf83f56-2999-4543-b625-e1c7e603bb70
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 (All of the given options) is correct. `RecursiveCharacterTextSplitter` uses exactly this hierarchy: paragraphs first, then sentence-ending punctuation, then word spaces, and finally individual characters — all three preceding options are accurate descriptions of its boundary logic.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Text Splitting Strategies
CONCEPT: recursive_splitter_boundary_logic
QUESTION_ID: f742a3c1-2fe7-4f5f-882a-4e03a67bf76f
QUESTION_KEY: rag_q9_recursive_splitter_logic_none
BASE_QUESTION_KEYS: rag_q9_recursive_splitter_logic
QUESTION_TEXT: Which of the following accurately describes the splitting behaviour of `RecursiveCharacterTextSplitter`?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_recursive_splitter_behaviour
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 85890398-187c-4898-b3ab-e5f9e4e90379
OPTION_1: It splits only on token counts and ignores all text structure
OPTION_2_ID: b8880a6f-7a4f-4be1-99fa-91f87da0236c
OPTION_2: It merges small chunks until they reach a minimum size threshold
OPTION_3_ID: f1201682-73ee-4031-b5d1-997a516c54cb
OPTION_3: It splits exclusively on HTML tags and discards non-HTML content
OPTION_4_ID: 207317c1-728b-4c94-94b2-b9c4abc2b4ac
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 (None of the given options) is correct. None of the preceding options describe `RecursiveCharacterTextSplitter`. It does not split on tokens, merge chunks, or use HTML tags — it works through a hierarchy of paragraphs, sentences, words, and characters to preserve semantic coherence.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Text Splitting Strategies
CONCEPT: recursive_splitter_boundary_logic
QUESTION_ID: b904b2c0-9dd6-4f89-a499-79e0393b5fb6
QUESTION_KEY: rag_q9_recursive_splitter_logic_match
BASE_QUESTION_KEYS: rag_q9_recursive_splitter_logic
QUESTION_TEXT: Match each text splitter in List I with its splitting approach in List II.
**List I**
A. RecursiveCharacterTextSplitter
B. CharacterTextSplitter
C. MarkdownTextSplitter
**List II**
1. Splits based on fixed character count
2. Respects markdown document structure
3. Splits on paragraphs, sentences, words, then characters
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_recursive_splitter_behaviour
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 7c370b3f-13e7-48ab-b067-f3fa79051e2e
OPTION_1: A-3, B-1, C-2
OPTION_2_ID: 198d60d8-f0be-4e45-8fd7-8c178651fe5c
OPTION_2: A-1, B-3, C-2
OPTION_3_ID: 0519ab7d-e35b-4f36-9448-e3648f43b49e
OPTION_3: A-2, B-1, C-3
OPTION_4_ID: 48d61ad1-042f-476e-af48-c1bf523c71e8
OPTION_4: A-3, B-2, C-1
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 (A-3, B-1, C-2) is correct. `RecursiveCharacterTextSplitter` uses a hierarchy of paragraphs, sentences, words, and characters (3); `CharacterTextSplitter` splits on a fixed character count (1); and `MarkdownTextSplitter` respects markdown document structure (2).
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Embeddings — Provider Selection
CONCEPT: initializing_huggingface_embeddings
QUESTION_ID: df2716b7-a9a9-408e-a1c2-6d73414bd955
QUESTION_KEY: rag_q12_hf_embeddings_init_co
BASE_QUESTION_KEYS: rag_q12_hf_embeddings_init
QUESTION_TEXT: What does the given code print to the console?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_embedding_provider_selection
CODE: from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
properties = {
    "provider": "HuggingFace",
    "free": True,
    "privacy": True,
}
selected = []
for key, value in properties.items():
    if value is True:
        selected.append(key)
print(selected)
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 0faa6a60-eb79-4383-a797-54bfb65c668c
OPTION_1: ['free', 'privacy']
OPTION_2_ID: 75ea0649-6736-40b2-a4f8-5838f7be0a75
OPTION_2: ['provider', 'free', 'privacy']
OPTION_3_ID: 68459349-5573-4b8e-920a-186513d369a5
OPTION_3: ['HuggingFace', True, True]
OPTION_4_ID: 7bd7be33-c29b-4d92-b4ce-e3ddf807617d
OPTION_4: ['free']
CORRECT_OPTION: OPTION_1
EXPLANATION: The loop iterates over the dictionary items and appends only keys whose value is exactly True. The key "provider" has the string value "HuggingFace", which is not True, so it is skipped. Only "free" and "privacy" have the boolean value True, so the output is ['free', 'privacy'].
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Embeddings — Provider Selection
CONCEPT: initializing_huggingface_embeddings
QUESTION_ID: 970cb065-f999-45f2-8716-70459da39b47
QUESTION_KEY: rag_q12_hf_embeddings_init_cotf
BASE_QUESTION_KEYS: rag_q12_hf_embeddings_init
QUESTION_TEXT: The given code prints HuggingFace to the console. True or False?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_embedding_provider_selection
CODE: providers = {
    "OpenAI": {"free": False, "privacy": False},
    "HuggingFace": {"free": True, "privacy": True},
    "Cohere": {"free": False, "privacy": False},
    "Google Vertex": {"free": False, "privacy": False},
}
chosen = None
for name, attrs in providers.items():
    if attrs["free"] is True and attrs["privacy"] is True:
        chosen = name
        break
print(chosen)
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 0ed9383d-1717-4a6b-a970-d74e4273d116
OPTION_1: True
OPTION_2_ID: 4dbc267d-0a24-48b4-a172-c6e691792438
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: The loop checks each provider's attributes for both "free" and "privacy" being True. Only "HuggingFace" satisfies both conditions, so chosen is set to "HuggingFace" and the loop breaks. The code therefore prints HuggingFace.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Embeddings — Provider Selection
CONCEPT: initializing_huggingface_embeddings
QUESTION_ID: bc578963-2258-46d6-9c4e-ca0d0fb9e8c0
QUESTION_KEY: rag_q12_hf_embeddings_init_cerr
BASE_QUESTION_KEYS: rag_q12_hf_embeddings_init
QUESTION_TEXT: The given code intends to initialize a HuggingFace embedding model using the correct model name from LangChain. What is the error in the code?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_embedding_provider_selection
CODE: from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="openai/text-embedding-3-small"
)
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 29cc1649-9d8a-4b7f-9018-1f8e56c4b484
OPTION_1: The model_name is set to an OpenAI model identifier instead of the HuggingFace model "sentence-transformers/all-mpnet-base-v2"
OPTION_2_ID: e449f2e7-5a20-4032-98cd-3b565c9391ec
OPTION_2: The import should be from langchain_community instead of langchain_huggingface
OPTION_3_ID: 5df04566-c6cd-4006-a51d-42642cab71d7
OPTION_3: HuggingFaceEmbeddings requires an api_key parameter to authenticate
OPTION_4_ID: 90a17d34-8b40-465e-8f74-72a5e14a8ce3
OPTION_4: The variable name embedding_model should be named embeddings to match LangChain conventions
CORRECT_OPTION: OPTION_1
EXPLANATION: The reading material specifies that the correct HuggingFace model to use is "sentence-transformers/all-mpnet-base-v2". Using "openai/text-embedding-3-small" as the model_name points to an OpenAI model, which contradicts the choice of HuggingFace as the free, privacy-preserving provider. The import, parameter structure, and variable name are all valid.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Embeddings — Provider Selection
CONCEPT: initializing_huggingface_embeddings
QUESTION_ID: 0a0b3a95-a759-4876-97d8-b8c372130b3e
QUESTION_KEY: rag_q12_hf_embeddings_init_cfix
BASE_QUESTION_KEYS: rag_q12_hf_embeddings_init
QUESTION_TEXT: The given code intends to initialize a free, privacy-preserving HuggingFace embedding model but contains an error. What is the minimal fix?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_embedding_provider_selection
CODE: from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="voyage-2"
)
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 03fc8e64-fc16-4061-b09a-13d7e5b53f7b
OPTION_1: Replace "voyage-2" with "sentence-transformers/all-mpnet-base-v2"
OPTION_2_ID: 4bef7ce4-7a84-414d-b8bb-d964377761f7
OPTION_2: Replace HuggingFaceEmbeddings with HuggingFaceInferenceAPIEmbeddings
OPTION_3_ID: 880eed5a-5bab-4d5d-9684-b96d91d5ee2b
OPTION_3: Replace the import source langchain_huggingface with langchain_community
OPTION_4_ID: 004dd56b-31c9-4d6c-883e-7f7381be623b
OPTION_4: Add an api_key parameter with a valid Voyage AI key
CORRECT_OPTION: OPTION_1
EXPLANATION: "voyage-2" is the model identifier for Voyage AI, not HuggingFace. The reading material states that the correct HuggingFace model name is "sentence-transformers/all-mpnet-base-v2". Replacing the model_name string is the only change needed; the class, import, and structure are all correct for HuggingFace.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Embeddings — Provider Selection
CONCEPT: initializing_huggingface_embeddings
QUESTION_ID: 8ee09c79-ca69-4250-80c0-371955979152
QUESTION_KEY: rag_q12_hf_embeddings_init_cfun
BASE_QUESTION_KEYS: rag_q12_hf_embeddings_init
QUESTION_TEXT: What does the given code accomplish as a whole?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_embedding_provider_selection
CODE: from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
sample_text = "What are the key findings of this paper?"
vector = embedding_model.embed_query(sample_text)
print(f"Provider: HuggingFace")
print(f"Vector dimensions: {len(vector)}")
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 58751e7d-2713-4f71-bd21-3357d3ec7437
OPTION_1: It initializes a free, locally-run HuggingFace embedding model and converts a sample query string into a numerical vector, then prints the provider name and the number of dimensions in that vector
OPTION_2_ID: 5f69968a-5bf8-4d07-a0bc-605343930bd9
OPTION_2: It connects to the OpenAI API to generate embeddings for a query and stores the result in a ChromaDB vector store
OPTION_3_ID: 40a2241c-2ae6-4601-b5fc-7a3c6cf0dce3
OPTION_3: It fine-tunes the sentence-transformers model on a sample query and saves the updated weights locally
OPTION_4_ID: b924b9b4-6f76-451e-89d3-15d9324f0c74
OPTION_4: It loads a PDF document, splits it into chunks, and creates embeddings for each chunk using a cloud-hosted provider
CORRECT_OPTION: OPTION_1
EXPLANATION: The code imports HuggingFaceEmbeddings from langchain_huggingface and initializes it with the "sentence-transformers/all-mpnet-base-v2" model, which runs locally at no cost. It then calls embed_query to convert a text string into a numerical vector and prints the provider name alongside the vector's dimensionality. No cloud API, fine-tuning, or document loading is involved.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Embeddings — Provider Selection
CONCEPT: initializing_huggingface_embeddings
QUESTION_ID: 3165e9f5-f0d8-4f5b-98a9-1ae0e781d059
QUESTION_KEY: rag_q12_hf_embeddings_init_clogic
BASE_QUESTION_KEYS: rag_q12_hf_embeddings_init
QUESTION_TEXT: What does the for loop in the given code accomplish?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: apply_embedding_provider_selection
CODE: provider_options = [
    {"name": "OpenAI", "free": False, "privacy": False},
    {"name": "HuggingFace", "free": True, "privacy": True},
    {"name": "Cohere", "free": False, "privacy": False},
    {"name": "Google Vertex", "free": False, "privacy": False},
]
best_fit = None
for option in provider_options:
    if option["free"] and option["privacy"]:
        best_fit = option["name"]
        break
print(f"Selected provider: {best_fit}")
CODE_LANGUAGE: PYTHON
OPTION_1_ID: c77186fa-36d7-4102-806d-345960f4364f
OPTION_1: It iterates through all provider options and selects the first one that is both free and privacy-preserving, then stops the loop immediately
OPTION_2_ID: 35c46e6f-fcb1-4749-8166-ef1e3636aabd
OPTION_2: It iterates through all provider options and collects every provider that is either free or privacy-preserving into a list
OPTION_3_ID: 5852320d-fb8a-4d47-a2bb-0b91c3ace146
OPTION_3: It iterates through all provider options and selects the last provider in the list regardless of its attributes
OPTION_4_ID: b5578004-6248-41ac-91d3-d2f7d6447c20
OPTION_4: It iterates through all provider options and removes providers that are not free from the list
CORRECT_OPTION: OPTION_1
EXPLANATION: The loop checks each provider dictionary for both "free" and "privacy" being True simultaneously. As soon as it finds the first match — HuggingFace — it assigns that provider's name to best_fit and calls break to exit the loop immediately. It does not collect multiple results, select the last item, or modify the list.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Embeddings — Provider Selection
CONCEPT: initializing_huggingface_embeddings
QUESTION_ID: aaa922db-c331-44fd-8fd6-96bcd9a860db
QUESTION_KEY: rag_q12_hf_embeddings_init_ctxt
BASE_QUESTION_KEYS: rag_q12_hf_embeddings_init
QUESTION_TEXT: What is the output of the given code snippet?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_TEXTUAL
LEARNING_OUTCOME: apply_embedding_provider_selection
CODE: providers = ["OpenAI", "Cohere", "HuggingFace", "Google Vertex", "Ollama", "Voyage AI"]
rag_provider_attributes = {
    "OpenAI": {"free": False, "privacy": False},
    "Cohere": {"free": False, "privacy": False},
    "HuggingFace": {"free": True, "privacy": True},
    "Google Vertex": {"free": False, "privacy": False},
    "Ollama": {"free": True, "privacy": True},
    "Voyage AI": {"free": False, "privacy": False},
}
suitable = []
for p in providers:
    attrs = rag_provider_attributes[p]
    if attrs["free"] and attrs["privacy"]:
        suitable.append(p)
print(suitable)
CODE_LANGUAGE: PYTHON
INPUT: 
OUTPUT: ['HuggingFace', 'Ollama']
EXPLANATION: The loop checks each provider in the list against its attributes dictionary. Only "HuggingFace" and "Ollama" have both "free" and "privacy" set to True, so they are appended to the suitable list in the order they appear. The final print outputs ['HuggingFace', 'Ollama'].
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Embeddings — Provider Selection
CONCEPT: initializing_huggingface_embeddings
QUESTION_ID: fb553f38-b6ab-454a-8415-6f454f16bafe
QUESTION_KEY: rag_q12_hf_embeddings_init_cfib
BASE_QUESTION_KEYS: rag_q12_hf_embeddings_init
QUESTION_TEXT: What value should replace the blank so that the embedding model is correctly initialized with the HuggingFace model recommended in the DocuChat application?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: FIB_CODING
LEARNING_OUTCOME: apply_embedding_provider_selection
CODE: from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name=<InlineBlank>"sentence-transformers/all-mpnet-base-v2"</InlineBlank>
)
print(f"Embedding model initialized: {embedding_model.model_name}")
CODE_LANGUAGE: PYTHON
INPUT_1: 
OUTPUT_1: Embedding model initialized: sentence-transformers/all-mpnet-base-v2
EXPLANATION: The reading material explicitly states that the HuggingFace model used in the DocuChat RAG application is "sentence-transformers/all-mpnet-base-v2". Providing this string as the model_name argument correctly initializes the free, privacy-preserving embedding model, and the print statement then outputs its name.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: configuring_chromadb_vector_store
QUESTION_ID: 00bbc76c-a083-402d-adc5-75d207c7aacd
QUESTION_KEY: rag_q13_chromadb_config_co
BASE_QUESTION_KEYS: rag_q13_chromadb_config
QUESTION_TEXT: What does the given code print?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_vector_store_configuration
CODE: from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
vector_store = Chroma(
    collection_name="research_collection",
    embedding_function=embedding_model,
    persist_directory="./chroma_langchain_db"
)
params = {
    "has_embedding_function": vector_store._embedding_function is not None,
    "collection": vector_store._collection_name,
}
print(params["has_embedding_function"])
print(params["collection"])
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 4572715d-aa81-4476-b395-fdfdd51e86d7
OPTION_1: True\nresearch_collection
OPTION_2_ID: 95054a38-524d-45f2-b5f1-207a3b930ef5
OPTION_2: False\nresearch_collection
OPTION_3_ID: 942e5548-d65d-4fab-a418-f3f6d4ae42a5
OPTION_3: True\nchroma_langchain_db
OPTION_4_ID: fcab161e-50f2-4fac-a2bc-b27c9854d5a0
OPTION_4: None\nresearch_collection
CORRECT_OPTION: OPTION_1
EXPLANATION: The `embedding_function` parameter is assigned a valid `HuggingFaceEmbeddings` object, so `_embedding_function is not None` evaluates to `True`. The `collection_name` is set to `"research_collection"`, so that string is printed on the second line.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: configuring_chromadb_vector_store
QUESTION_ID: 34b3eedd-539c-4049-b21c-3faf4c19034f
QUESTION_KEY: rag_q13_chromadb_config_cotf
BASE_QUESTION_KEYS: rag_q13_chromadb_config
QUESTION_TEXT: The given code successfully initialises a ChromaDB vector store that is capable of converting text into vectors for similarity search. True or False?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_vector_store_configuration
CODE: from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
vector_store = Chroma(
    collection_name="research_collection",
    embedding_function=embedding_model,
    persist_directory="./chroma_langchain_db"
)
print(type(vector_store).__name__)
CODE_LANGUAGE: PYTHON
OPTION_1_ID: d66ca264-2a9f-403e-86be-136ed1adf607
OPTION_1: True
OPTION_2_ID: c8240625-0b14-4495-a703-1296e5accac3
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: An `HuggingFaceEmbeddings` object is provided as the `embedding_function`, which gives the vector store the model it needs to convert text into numerical vectors. With this parameter present, the store can perform similarity search, so the statement is True.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: configuring_chromadb_vector_store
QUESTION_ID: 8dff332e-a6ae-4e5d-a88b-4cd8e8d2fdba
QUESTION_KEY: rag_q13_chromadb_config_cerr
BASE_QUESTION_KEYS: rag_q13_chromadb_config
QUESTION_TEXT: The given code contains one error related to configuring a ChromaDB vector store. What is the error?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_vector_store_configuration
CODE: from langchain_chroma import Chroma
vector_store = Chroma(
    collection_name="research_collection",
    persist_directory="./chroma_langchain_db"
)
document_ids = vector_store.add_documents(documents=all_splits)
print(document_ids[:3])
CODE_LANGUAGE: PYTHON
OPTION_1_ID: fa3a3296-95e5-4e54-915a-e8e33b0ffd9f
OPTION_1: The `collection_name` parameter is not a valid argument for `Chroma` and should be removed
OPTION_2_ID: 955bbabd-7773-44b9-ad39-90731e0493d8
OPTION_2: No `embedding_function` is provided, so the store has no model to convert text into vectors for similarity search
OPTION_3_ID: 3b0fde74-4b38-4241-a80c-0f1495b75d03
OPTION_3: The `persist_directory` path must be an absolute path, not a relative one
OPTION_4_ID: 88d0080f-60e6-46db-8617-f0dd768574ab
OPTION_4: `add_documents` requires a keyword argument named `splits` instead of `documents`
CORRECT_OPTION: OPTION_2
EXPLANATION: The `embedding_function` parameter is missing. Without it, the vector store has no model to convert text or queries into numerical vectors, making similarity search impossible. This is the sole configuration error present in the snippet.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: configuring_chromadb_vector_store
QUESTION_ID: 458957d5-2ce4-4a33-ae3a-a62ef4884c35
QUESTION_KEY: rag_q13_chromadb_config_cfix
BASE_QUESTION_KEYS: rag_q13_chromadb_config
QUESTION_TEXT: The given code has one error that prevents the vector store from performing similarity search. Which change is the minimal correct fix?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_vector_store_configuration
CODE: from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
vector_store = Chroma(
    collection_name="research_collection",
    persist_directory="./chroma_langchain_db"
)
document_ids = vector_store.add_documents(documents=all_splits)
print(document_ids[:3])
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 9676955e-6ac5-475b-8d96-a59f51932166
OPTION_1: Replace `persist_directory="./chroma_langchain_db"` with `persist_directory="./db"`
OPTION_2_ID: b6c58e27-045f-427f-8edb-ae2b50bc4dd4
OPTION_2: Add `embedding_function=embedding_model` as a parameter inside the `Chroma(...)` call
OPTION_3_ID: a3134942-30e5-407d-a23b-3462b751a32d
OPTION_3: Change `collection_name="research_collection"` to `collection_name="example_collection"`
OPTION_4_ID: a8acec19-fedf-45cf-a435-260b4dcbb077
OPTION_4: Replace `HuggingFaceEmbeddings` with `OpenAIEmbeddings` to enable vector conversion
CORRECT_OPTION: OPTION_2
EXPLANATION: The only missing piece is the `embedding_function` parameter. Adding `embedding_function=embedding_model` inside the `Chroma(...)` call supplies the model that converts text into numerical vectors, enabling similarity search. No other change is needed.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: configuring_chromadb_vector_store
QUESTION_ID: 9cb09551-63bf-49b3-8a8c-61b9cb78d011
QUESTION_KEY: rag_q13_chromadb_config_cfun
BASE_QUESTION_KEYS: rag_q13_chromadb_config
QUESTION_TEXT: What does the given code accomplish as a whole?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_vector_store_configuration
CODE: from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
vector_store = Chroma(
    collection_name="research_collection",
    embedding_function=embedding_model,
    persist_directory="./chroma_langchain_db"
)
document_ids = vector_store.add_documents(documents=all_splits)
sample = vector_store.get(limit=1, include=["embeddings", "documents"])
print(sample)
print(document_ids[:3])
CODE_LANGUAGE: PYTHON
OPTION_1_ID: ec0f5e95-47f0-4114-aa2c-c688746ebb02
OPTION_1: It fine-tunes a language model using the document chunks stored in `all_splits`
OPTION_2_ID: 74f18c50-77b6-44d8-b478-57ea455ed9ff
OPTION_2: It initialises an embedding model, creates a persistent ChromaDB vector store configured to convert text into vectors, adds document chunks to it, and prints a sample entry along with the first three document IDs
OPTION_3_ID: b9090cb4-a259-484e-bfc2-7f5c076ffcc1
OPTION_3: It splits a PDF document into chunks and saves the raw text to a local SQLite database without creating any embeddings
OPTION_4_ID: 59d2cdf2-07ae-409e-84c6-e631b0682077
OPTION_4: It queries an existing vector store for the top three most similar documents to a user question and prints the results
CORRECT_OPTION: OPTION_2
EXPLANATION: The code sets up a `HuggingFaceEmbeddings` model to handle text-to-vector conversion, passes it as `embedding_function` to a `Chroma` vector store (which also receives a collection name and a local persistence path), adds the pre-split document chunks via `add_documents`, then retrieves and prints one sample embedding and the first three generated document IDs.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: configuring_chromadb_vector_store
QUESTION_ID: e36acf2b-c7a8-4066-9044-06f010fabe45
QUESTION_KEY: rag_q13_chromadb_config_clogic
BASE_QUESTION_KEYS: rag_q13_chromadb_config
QUESTION_TEXT: In the given code, what does the `for` loop accomplish?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: explain_vector_store_configuration
CODE: from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
vector_store = Chroma(
    collection_name="research_collection",
    embedding_function=embedding_model,
    persist_directory="./chroma_langchain_db"
)
retrieved_docs = vector_store.similarity_search("What is attention mechanism?", k=3)
docs_content = ""
for doc in retrieved_docs:
    docs_content += f"Source: {doc.metadata}\n"
    docs_content += f"Content: {doc.page_content}\n\n"
print(docs_content)
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 86dfaeaf-153e-4e65-9715-c2afb0e27073
OPTION_1: It converts each retrieved document chunk into a numerical vector and stores it back in the vector store
OPTION_2_ID: 13ea8b34-2460-416c-933e-ac4de81568da
OPTION_2: It iterates over the retrieved document chunks and builds a single string that pairs each chunk's metadata with its text content
OPTION_3_ID: e76ef8c5-de49-402c-9019-89ac216610c7
OPTION_3: It counts how many document chunks were retrieved and prints the total number
OPTION_4_ID: 39b4bc28-06bb-4f71-a99c-a8597d69af0e
OPTION_4: It removes duplicate chunks from the similarity search results before displaying them
CORRECT_OPTION: OPTION_2
EXPLANATION: The loop iterates over `retrieved_docs`, which are the chunks returned by `similarity_search`. For each chunk it appends the chunk's `metadata` (source information) and `page_content` (the actual text) to `docs_content`, building one combined string that is printed after the loop completes.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: configuring_chromadb_vector_store
QUESTION_ID: f54c14eb-e181-4212-b13b-a695a7fc4ed2
QUESTION_KEY: rag_q13_chromadb_config_ctxt
BASE_QUESTION_KEYS: rag_q13_chromadb_config
QUESTION_TEXT: What is the output of the given code snippet?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_TEXTUAL
LEARNING_OUTCOME: explain_vector_store_configuration
CODE: from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
config = {
    "collection_name": "research_collection",
    "embedding_function": embedding_model,
    "persist_directory": "./chroma_langchain_db"
}
missing = [key for key in ["collection_name", "embedding_function", "persist_directory"] if config[key] is None]
print(len(missing))
CODE_LANGUAGE: PYTHON
INPUT: 
OUTPUT: 0
EXPLANATION: All three keys in `config` are assigned non-None values: `"research_collection"` is a string, `embedding_model` is a valid `HuggingFaceEmbeddings` object, and `"./chroma_langchain_db"` is a string. The list comprehension therefore finds no keys whose value is `None`, producing an empty list, and `len([])` is `0`.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: configuring_chromadb_vector_store
QUESTION_ID: c07c41eb-7598-437f-b74d-b8a20338d4fa
QUESTION_KEY: rag_q13_chromadb_config_cfib
BASE_QUESTION_KEYS: rag_q13_chromadb_config
QUESTION_TEXT: What should replace the blank so that the ChromaDB vector store is configured with a model that converts text into numerical vectors, enabling similarity search?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: FIB_CODING
LEARNING_OUTCOME: explain_vector_store_configuration
CODE: from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
vector_store = Chroma(
    collection_name="research_collection",
    <InlineBlank>embedding_function=embedding_model</InlineBlank>,
    persist_directory="./chroma_langchain_db"
)
print(vector_store._embedding_function is not None)
CODE_LANGUAGE: PYTHON
INPUT_1: 
OUTPUT_1: True
EXPLANATION: Supplying `embedding_function=embedding_model` passes the `HuggingFaceEmbeddings` instance to the vector store, giving it the model needed to convert text into numerical vectors. As a result, `_embedding_function` is not `None`, so the print statement outputs `True`.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Scoring
CONCEPT: cosine_similarity_in_retrieval
QUESTION_ID: 42f15e93-1648-4fb4-b25d-998dd5af7bb5
QUESTION_KEY: rag_q14_cosine_similarity_v2
BASE_QUESTION_KEYS: rag_q14_cosine_similarity
QUESTION_TEXT: Two embedding vectors point in exactly the same direction. What cosine similarity score does the retriever assign to this pair?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: cosine_similarity_in_retrieval
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 7483de28-34bb-4e79-841a-1f207fea79c8
OPTION_1: 1.0, indicating a perfect semantic match
OPTION_2_ID: f6a28bc7-a76d-4720-807b-4cd6cf1edbf8
OPTION_2: 0.75, indicating a strong but partial match
OPTION_3_ID: b66b4b3c-d2ac-4680-a0a7-dd9271c44452
OPTION_3: 0.0, indicating no semantic relationship
OPTION_4_ID: af2d9de3-11d0-4f88-8ca6-72be39517a88
OPTION_4: -1.0, indicating completely opposite meaning
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Vectors pointing in the same direction have a cosine similarity of 1.0, representing a 100% match and perfect semantic alignment between the two text chunks.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Scoring
CONCEPT: cosine_similarity_in_retrieval
QUESTION_ID: a2e37e62-f05a-44ab-beff-a0cc649cac87
QUESTION_KEY: rag_q14_cosine_similarity_fill
BASE_QUESTION_KEYS: rag_q14_cosine_similarity
QUESTION_TEXT: When two embedding vectors point in opposite directions, the retriever assigns a cosine similarity score of \_\_\_\_\_\_\_, indicating opposite meaning.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: cosine_similarity_in_retrieval
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 72ccc947-b567-4acc-8d0d-2ba137cccec4
OPTION_1: -1.0
OPTION_2_ID: 0a21db8e-3d44-4ec8-b1b8-7f604fdddd58
OPTION_2: 0.0
OPTION_3_ID: d66bb54c-2169-42ca-bb1c-9810cf8cd0ac
OPTION_3: 0.75
OPTION_4_ID: 4fab3d70-3717-48f8-872a-edbc12c2fc1f
OPTION_4: 1.0
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. A cosine similarity of -1.0 is assigned when two vectors point in opposite directions, representing opposite meaning between the corresponding text chunks.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Scoring
CONCEPT: cosine_similarity_in_retrieval
QUESTION_ID: eca3790c-d092-43a3-a85d-b1a7331cbfb3
QUESTION_KEY: rag_q14_cosine_similarity_tf_true
BASE_QUESTION_KEYS: rag_q14_cosine_similarity
QUESTION_TEXT: A cosine similarity score of 0.75 indicates that two embedding vectors point somewhat in the same direction, representing a partial semantic match.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: cosine_similarity_in_retrieval
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 4cef2f95-0aeb-4d42-9890-6d6c202e0a76
OPTION_1: True
OPTION_2_ID: 963bc290-404a-4522-a06d-5a404099c65f
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 (True) is correct. A cosine similarity of 0.75 corresponds to vectors pointing somewhat in the same direction, which the material describes as a 75% match indicating partial semantic similarity.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Scoring
CONCEPT: cosine_similarity_in_retrieval
QUESTION_ID: 38bfe6ff-6ec4-4287-99bb-f0b22ef5a817
QUESTION_KEY: rag_q14_cosine_similarity_tf_false
BASE_QUESTION_KEYS: rag_q14_cosine_similarity
QUESTION_TEXT: A cosine similarity score of 1.0 indicates that two embedding vectors point in opposite directions, representing opposite meaning.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: cosine_similarity_in_retrieval
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 681cbd74-14e1-4c16-b3d1-dee1e6ba53ba
OPTION_1: True
OPTION_2_ID: eaf03dd3-80b1-4935-8ace-d0d600f0bdb3
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 (False) is correct. A score of 1.0 means vectors point in the same direction, representing a perfect semantic match. Vectors pointing in opposite directions score -1.0, indicating opposite meaning.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Scoring
CONCEPT: cosine_similarity_in_retrieval
QUESTION_ID: 0efd5ae6-dab2-4a59-9997-2af3ac193187
QUESTION_KEY: rag_q14_cosine_similarity_sb_two
BASE_QUESTION_KEYS: rag_q14_cosine_similarity
QUESTION_TEXT: Statement I: A cosine similarity score of 1.0 means the two embedding vectors point in the same direction, indicating a perfect semantic match.\n\nStatement II: A cosine similarity score of -1.0 means the two embedding vectors point in opposite directions, indicating opposite meaning.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: cosine_similarity_in_retrieval
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: ba22aba8-942e-40d6-8b92-349b9d93e374
OPTION_1: Only Statement I
OPTION_2_ID: e8065864-83f8-4c26-9351-37ec812427f3
OPTION_2: Only Statement II
OPTION_3_ID: 04b6a26f-8ba6-45ce-aa74-09c97f62241b
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: 24eaf092-f664-4ccc-97f7-9a7ffe320fd8
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_3
EXPLANATION: OPTION_3 is correct. Both statements are accurate. Vectors pointing in the same direction yield a cosine similarity of 1.0 (perfect match), and vectors pointing in opposite directions yield -1.0 (opposite meaning), as described in the material.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Scoring
CONCEPT: cosine_similarity_in_retrieval
QUESTION_ID: 2def361a-8674-45e5-a5de-f3f13f105ec5
QUESTION_KEY: rag_q14_cosine_similarity_multi
BASE_QUESTION_KEYS: rag_q14_cosine_similarity
QUESTION_TEXT: Which of the following cosine similarity scores and their meanings are correctly described in the RAG retrieval process? Select all that apply.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: cosine_similarity_in_retrieval
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 80fd266f-07e9-4f8a-a2a9-71af069703c8
OPTION_1: 1.0 — vectors point in the same direction, perfect semantic match
OPTION_2_ID: c08010d9-e0ca-49b9-871f-724bec544bd3
OPTION_2: -1.0 — vectors point in opposite directions, opposite meaning
OPTION_3_ID: 715824fc-5aa8-49ec-86a3-a4b4c687a3cf
OPTION_3: 0.75 — vectors point somewhat the same way, partial match
OPTION_4_ID: b1b57d17-8fe4-46d7-9acd-3debf3aa4310
OPTION_4: 0.0 — vectors point in the same direction, indicating full overlap
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_3
EXPLANATION: OPTION_1, OPTION_2, and OPTION_3 are correct. The material explicitly defines 1.0 as a perfect match (same direction), -1.0 as opposite meaning (opposite directions), and 0.75 as a partial match (somewhat same direction). OPTION_4 is incorrect because 0.0 does not indicate full overlap.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Scoring
CONCEPT: cosine_similarity_in_retrieval
QUESTION_ID: e8208ccb-b294-4fbb-bff5-82dff3bb2314
QUESTION_KEY: rag_q14_cosine_similarity_all
BASE_QUESTION_KEYS: rag_q14_cosine_similarity
QUESTION_TEXT: Which of the following statements about cosine similarity in RAG retrieval are correct?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: cosine_similarity_in_retrieval
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: ac5ec3aa-4eea-4735-ac6d-faf0b7d2c4d0
OPTION_1: Vectors pointing in the same direction score 1.0 (perfect match)
OPTION_2_ID: a26531be-a3eb-4372-8edc-076505919e39
OPTION_2: Vectors pointing in opposite directions score -1.0 (opposite meaning)
OPTION_3_ID: 453c6c44-5317-4ac9-b474-fb10fa3da9ba
OPTION_3: Vectors pointing somewhat the same way score 0.75 (partial match)
OPTION_4_ID: c8390938-b1e5-4761-b6c1-9cb2392219e7
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 (All of the given options) is correct. The material explicitly states that same-direction vectors score 1.0, opposite-direction vectors score -1.0, and vectors pointing somewhat the same way score 0.75, making all three preceding options fully accurate.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Scoring
CONCEPT: cosine_similarity_in_retrieval
QUESTION_ID: 35cc272b-45c2-4e03-ad7c-964b1ae23018
QUESTION_KEY: rag_q14_cosine_similarity_none
BASE_QUESTION_KEYS: rag_q14_cosine_similarity
QUESTION_TEXT: Which of the following correctly describes a cosine similarity score used in RAG retrieval?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: cosine_similarity_in_retrieval
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 9b942ccc-65a1-4c05-aad0-21484aeadd84
OPTION_1: 1.0 indicates vectors point in opposite directions
OPTION_2_ID: c3619e08-6fba-4623-a147-1494914cc294
OPTION_2: -1.0 indicates a perfect semantic match between chunks
OPTION_3_ID: 512ad3f9-11cf-44cc-9e88-4ccaaf053772
OPTION_3: 0.75 indicates vectors point in completely opposite directions
OPTION_4_ID: faa055ac-57f3-4a71-8cd5-6a333b9378d6
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 (None of the given options) is correct. All three preceding options invert the definitions. The material states 1.0 means same direction (perfect match), -1.0 means opposite directions (opposite meaning), and 0.75 means somewhat the same direction (partial match).
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Scoring
CONCEPT: cosine_similarity_in_retrieval
QUESTION_ID: ce231ae6-239d-496d-9425-5b090acc713e
QUESTION_KEY: rag_q14_cosine_similarity_match
BASE_QUESTION_KEYS: rag_q14_cosine_similarity
QUESTION_TEXT: Match each cosine similarity score in List I with its correct description in List II.\n\n**List I**\nA. 1.0\nB. -1.0\nC. 0.75\n\n**List II**\n1. Vectors point in opposite directions — opposite meaning\n2. Vectors point somewhat the same way — partial match\n3. Vectors point in the same direction — perfect match
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: cosine_similarity_in_retrieval
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: d3d4cbaa-188d-4384-9a9a-e503e9130e62
OPTION_1: A-3, B-1, C-2
OPTION_2_ID: 04a94216-6699-4020-8934-9c185b151543
OPTION_2: A-1, B-3, C-2
OPTION_3_ID: ce69d108-4c78-43d8-89ab-08f2037a5890
OPTION_3: A-3, B-2, C-1
OPTION_4_ID: 7439a0ac-b3a2-4ce4-95c5-78eb0b72b6e8
OPTION_4: A-2, B-1, C-3
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 (A-3, B-1, C-2) is correct. The material defines 1.0 as vectors pointing in the same direction (perfect match), -1.0 as vectors pointing in opposite directions (opposite meaning), and 0.75 as vectors pointing somewhat the same way (partial match).
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Search
CONCEPT: implementing_similarity_search
QUESTION_ID: 451a85ed-fa29-4a94-943a-6fb2e291eaaf
QUESTION_KEY: rag_q15_similarity_search_co
BASE_QUESTION_KEYS: rag_q15_similarity_search
QUESTION_TEXT: What does the given code print?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: implementing_similarity_search
CODE: results = []
k = 3
for i in range(k):
    results.append(f"chunk_{i}")
print(f"Total chunks retrieved: {len(results)}")
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 8867b176-df7e-4e1a-ac8f-d7365d047631
OPTION_1: Total chunks retrieved: 2
OPTION_2_ID: 2e9c8198-eb94-43c1-86ac-84c72e516f17
OPTION_2: Total chunks retrieved: 3
OPTION_3_ID: 723b2523-30a6-476d-849d-91445aa70b4b
OPTION_3: Total chunks retrieved: 0
OPTION_4_ID: def38f33-da26-48e7-967f-4c85c6fc751c
OPTION_4: Total chunks retrieved: 1
CORRECT_OPTION: OPTION_2
EXPLANATION: The loop runs for range(3), appending "chunk_0", "chunk_1", and "chunk_2" to results. len(results) is therefore 3, so the printed output is "Total chunks retrieved: 3". This mirrors how k controls the exact number of chunks returned by similarity_search.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Search
CONCEPT: implementing_similarity_search
QUESTION_ID: 3a57968a-60b2-4c22-aa90-457211401416
QUESTION_KEY: rag_q15_similarity_search_cotf
BASE_QUESTION_KEYS: rag_q15_similarity_search
QUESTION_TEXT: The given code prints "Number of results: 2" to the console. True or False?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: implementing_similarity_search
CODE: def mock_similarity_search(query, k):
    return [f"doc_{i}" for i in range(k)]
retrieved = mock_similarity_search("What are transformers?", k=4)
print(f"Number of results: {len(retrieved)}")
CODE_LANGUAGE: PYTHON
OPTION_1_ID: a17e47a2-f1d7-4e1a-8333-4da7b3ecdf0a
OPTION_1: True
OPTION_2_ID: 9db78931-34ae-40e6-8516-540e75266ae6
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: mock_similarity_search returns a list of length k, and k is passed as 4. So len(retrieved) is 4, and the printed output is "Number of results: 4", not 2.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Search
CONCEPT: implementing_similarity_search
QUESTION_ID: be99317a-4c79-4b36-8192-eab399a11a2b
QUESTION_KEY: rag_q15_similarity_search_cerr
BASE_QUESTION_KEYS: rag_q15_similarity_search
QUESTION_TEXT: The given code is intended to retrieve the top 3 most semantically similar chunks from the vector store for a user query. What is the error in the code?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: implementing_similarity_search
CODE: def retrieve_context(query: str):
    retrieved_docs = vector_store.similarity_search(query)
    docs_content = ""
    for doc in retrieved_docs:
        docs_content += f"Source: {doc.metadata}\n"
        docs_content += f"Content: {doc.page_content}\n\n"
    return docs_content, retrieved_docs
CODE_LANGUAGE: PYTHON
OPTION_1_ID: f991c208-b9a2-44e7-9664-97cf503bae47
OPTION_1: The function does not pass k=3 to similarity_search, so it will not control how many chunks are returned
OPTION_2_ID: 17942666-37a7-40b2-95b9-948bb771ff20
OPTION_2: The function should use vector_store.embed_query instead of similarity_search to find relevant chunks
OPTION_3_ID: 523bdb9d-a2f7-4972-a298-7119da95f826
OPTION_3: docs_content should be a list, not a string, to hold multiple retrieved chunks
OPTION_4_ID: 92aec4fc-bc2e-450b-a15b-078f7fd810e5
OPTION_4: The for loop should iterate over range(retrieved_docs) instead of retrieved_docs directly
CORRECT_OPTION: OPTION_1
EXPLANATION: The parameter k in similarity_search controls the number of top similar chunks returned. Without passing k=3, the function does not enforce retrieving exactly 3 chunks, violating the stated intent. The correct call should be vector_store.similarity_search(query, k=3).
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Search
CONCEPT: implementing_similarity_search
QUESTION_ID: b90299e1-81da-4e12-a81f-2a7c893a6e1f
QUESTION_KEY: rag_q15_similarity_search_cfix
BASE_QUESTION_KEYS: rag_q15_similarity_search
QUESTION_TEXT: The given code is intended to retrieve exactly 5 semantically similar chunks from the vector store, but it does not behave as intended. Which is the minimal fix that corrects it?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: implementing_similarity_search
CODE: def retrieve_context(query: str):
    retrieved_docs = vector_store.similarity_search(query, k=2)
    docs_content = ""
    for doc in retrieved_docs:
        docs_content += f"Source: {doc.metadata}\n"
        docs_content += f"Content: {doc.page_content}\n\n"
    return docs_content, retrieved_docs
CODE_LANGUAGE: PYTHON
OPTION_1_ID: ef9f8471-d34b-42b8-8047-462df95c5abd
OPTION_1: Change k=2 to k=5 in the similarity_search call
OPTION_2_ID: 461e2009-aba3-4f33-a31f-9fa67baebb25
OPTION_2: Add a second similarity_search call with k=3 and merge the results
OPTION_3_ID: dde42b70-671d-4eda-b99a-2b6a5294db58
OPTION_3: Replace similarity_search with embed_query and pass k=5
OPTION_4_ID: 73592a75-3563-4bd5-80fe-49e769a90fa0
OPTION_4: Change the for loop to iterate only 5 times using range(5)
CORRECT_OPTION: OPTION_1
EXPLANATION: The parameter k in vector_store.similarity_search(query, k=...) directly controls how many top similar chunks are returned. Changing k=2 to k=5 is the single minimal change needed to retrieve exactly 5 chunks, as described in the reading material.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Search
CONCEPT: implementing_similarity_search
QUESTION_ID: 17022f5f-b5f1-4db7-8814-9b5c4a13bccf
QUESTION_KEY: rag_q15_similarity_search_cfun
BASE_QUESTION_KEYS: rag_q15_similarity_search
QUESTION_TEXT: What does the given code accomplish as a whole?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: implementing_similarity_search
CODE: def retrieve_context(query: str, k: int = 2):
    retrieved_docs = vector_store.similarity_search(query, k=k)
    docs_content = ""
    for doc in retrieved_docs:
        docs_content += f"Source: {doc.metadata}\n"
        docs_content += f"Content: {doc.page_content}\n\n"
    return docs_content, retrieved_docs
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 783096b0-5876-4625-9efc-7d61c7330040
OPTION_1: It embeds the user query and stores it permanently in the vector store for future searches
OPTION_2_ID: d85a0fdb-9c40-4f62-b127-af2961c9fa04
OPTION_2: It searches the vector store for the top k semantically similar chunks and returns their combined text content along with the document objects
OPTION_3_ID: e70f4eeb-96d4-45fb-b154-fa5ad8adbbd0
OPTION_3: It splits a document into k equal chunks and returns their metadata and page content
OPTION_4_ID: ced75560-1902-4cb9-babd-8a992298d4f9
OPTION_4: It scores every chunk in the vector store and prints the one with the highest cosine similarity to the query
CORRECT_OPTION: OPTION_2
EXPLANATION: The function calls similarity_search with the user query and k to retrieve the top k most semantically similar chunks. It then builds a combined string of each chunk's metadata and page content, returning both the combined text and the raw document objects for downstream use.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Search
CONCEPT: implementing_similarity_search
QUESTION_ID: 8ffabe5f-8e7e-43ab-8214-db84303d15d6
QUESTION_KEY: rag_q15_similarity_search_clogic
BASE_QUESTION_KEYS: rag_q15_similarity_search
QUESTION_TEXT: What does the for loop in the given code accomplish?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: implementing_similarity_search
CODE: def retrieve_context(query: str, k: int = 2):
    retrieved_docs = vector_store.similarity_search(query, k=k)
    docs_content = ""
    for doc in retrieved_docs:
        docs_content += f"Source: {doc.metadata}\n"
        docs_content += f"Content: {doc.page_content}\n\n"
    return docs_content, retrieved_docs
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 1dd621ba-2265-4b1d-be9d-7f434e0642ba
OPTION_1: It iterates over each retrieved document and appends its metadata and page content to a single combined string
OPTION_2_ID: 3262bb80-844e-4b93-8c35-7be96469ba8c
OPTION_2: It re-ranks the retrieved documents by their cosine similarity score before returning them
OPTION_3_ID: d8ddcff0-864a-4282-8346-37a13afc04b5
OPTION_3: It filters out retrieved documents whose page content is shorter than a minimum length
OPTION_4_ID: 6c0f3bf8-4722-422e-bb45-cf870439a2b2
OPTION_4: It converts each retrieved document into an embedding vector and stores it in docs_content
CORRECT_OPTION: OPTION_1
EXPLANATION: The for loop iterates over each document in retrieved_docs, which are the top k chunks returned by similarity_search. For each document it appends the source metadata and page content to the docs_content string, building a single block of text that combines all retrieved chunk information.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Search
CONCEPT: implementing_similarity_search
QUESTION_ID: 476f9601-9052-468d-958e-3ac404188699
QUESTION_KEY: rag_q15_similarity_search_ctxt
BASE_QUESTION_KEYS: rag_q15_similarity_search
QUESTION_TEXT: What is the output of the given code snippet?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_TEXTUAL
LEARNING_OUTCOME: implementing_similarity_search
CODE: def mock_similarity_search(query, k):
    return [f"chunk_{i}" for i in range(k)]
k_value = 3
results = mock_similarity_search("What is attention?", k=k_value)
print(len(results))
CODE_LANGUAGE: PYTHON
INPUT: 
OUTPUT: 3
EXPLANATION: mock_similarity_search returns a list comprehension of length k. With k=3, it produces ["chunk_0", "chunk_1", "chunk_2"]. len(results) is therefore 3, which is what gets printed. This demonstrates that k directly controls the number of chunks returned by a similarity search.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval — Similarity Search
CONCEPT: implementing_similarity_search
QUESTION_ID: 0e69864d-dfe3-4ffe-9412-24cc968d89b4
QUESTION_KEY: rag_q15_similarity_search_cfib
BASE_QUESTION_KEYS: rag_q15_similarity_search
QUESTION_TEXT: What value should replace the blank so that the similarity search retrieves exactly 4 semantically similar chunks from the vector store?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: FIB_CODING
LEARNING_OUTCOME: implementing_similarity_search
CODE: def retrieve_context(query: str):
    retrieved_docs = vector_store.similarity_search(query, <InlineBlank>k=4</InlineBlank>)
    docs_content = ""
    for doc in retrieved_docs:
        docs_content += f"Source: {doc.metadata}\n"
        docs_content += f"Content: {doc.page_content}\n\n"
    return docs_content, retrieved_docs
CODE_LANGUAGE: PYTHON
INPUT_1: 
OUTPUT_1: The function returns the content and document objects for the top 4 semantically similar chunks retrieved from the vector store.
EXPLANATION: The parameter k in similarity_search controls how many top similar chunks are returned. Passing k=4 instructs the vector store to find and return the 4 most semantically similar chunks to the query, which is the exact number required.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval and Generation
CONCEPT: building_retrieval_context_function
QUESTION_ID: 40ed7d0e-31e2-4f7f-b360-3a1fc30cbfe0
QUESTION_KEY: rag_q16_retrieval_context_fn_co
BASE_QUESTION_KEYS: rag_q16_retrieval_context_fn
QUESTION_TEXT: What does the given code print when executed?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_rag_trust_benefit
CODE: def retrieve_context(retrieved_docs):
    docs_content = ""
    for doc in retrieved_docs:
        docs_content += f"Source: {doc['metadata']}\n"
        docs_content += f"Content: {doc['page_content']}\n\n"
    return docs_content, retrieved_docs
fake_docs = [
    {"metadata": {"source": "paper.pdf", "page": 1}, "page_content": "Transformers use attention."},
    {"metadata": {"source": "paper.pdf", "page": 2}, "page_content": "Encoders process input."},
]
context, source_docs = retrieve_context(fake_docs)
print(type(source_docs).__name__)
print(len(source_docs))
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 246cdab9-ae43-4dea-9b73-6b48948b762c
OPTION_1: list\n2
OPTION_2_ID: fb0b986e-c559-43e3-9dd6-667c47d2a003
OPTION_2: tuple\n2
OPTION_3_ID: 8714ee86-f8ac-4bfe-af8f-f18cb1263398
OPTION_3: str\n2
OPTION_4_ID: 412ca27a-f58a-40ae-93c4-4d3b9c618628
OPTION_4: list\n1
CORRECT_OPTION: OPTION_1
EXPLANATION: The function returns the original retrieved_docs object unchanged as the second return value. Since fake_docs is a Python list containing two dictionaries, type(source_docs).__name__ is "list" and len(source_docs) is 2, so the output is "list" on the first line and "2" on the second.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval and Generation
CONCEPT: building_retrieval_context_function
QUESTION_ID: 92afb8fa-0cc8-412e-8dc2-31c81e206506
QUESTION_KEY: rag_q16_retrieval_context_fn_cotf
BASE_QUESTION_KEYS: rag_q16_retrieval_context_fn
QUESTION_TEXT: The given code prints exactly two lines, where the first line is the formatted context string and the second line is the number 2. True or False?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_rag_trust_benefit
CODE: def retrieve_context(retrieved_docs):
    docs_content = ""
    for doc in retrieved_docs:
        docs_content += f"Source: {doc['metadata']}\n"
        docs_content += f"Content: {doc['page_content']}\n\n"
    return docs_content, retrieved_docs
fake_docs = [
    {"metadata": {"source": "paper.pdf", "page": 1}, "page_content": "Attention is all you need."},
    {"metadata": {"source": "paper.pdf", "page": 3}, "page_content": "Multi-head attention is used."},
]
context, source_docs = retrieve_context(fake_docs)
print(len(context) > 0)
print(len(source_docs))
CODE_LANGUAGE: PYTHON
OPTION_1_ID: d17df303-db55-4535-b95d-8f99b12124a0
OPTION_1: True
OPTION_2_ID: f4febcbd-049d-4c48-af37-151c86f43410
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: The first print statement evaluates len(context) > 0. Since docs_content is built by concatenating source and content strings for two documents, it is non-empty, so len(context) > 0 is True. The second print statement prints len(source_docs), which is 2 because fake_docs contains two items. The output is therefore "True" on the first line and "2" on the second — exactly two lines.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval and Generation
CONCEPT: building_retrieval_context_function
QUESTION_ID: e3e3cb3c-1cd1-49dd-b147-37514932ad57
QUESTION_KEY: rag_q16_retrieval_context_fn_cerr
BASE_QUESTION_KEYS: rag_q16_retrieval_context_fn
QUESTION_TEXT: The given code intends to return both the formatted context string and the original source document objects so that callers can display the sources to users. What is the error in this implementation?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_rag_trust_benefit
CODE: def retrieve_context(retrieved_docs):
    docs_content = ""
    for doc in retrieved_docs:
        docs_content += f"Source: {doc['metadata']}\n"
        docs_content += f"Content: {doc['page_content']}\n\n"
    return docs_content
fake_docs = [
    {"metadata": {"source": "paper.pdf", "page": 1}, "page_content": "Attention is all you need."},
]
result = retrieve_context(fake_docs)
print(result[1])
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 92c74184-45c7-4f9d-a190-bb2404039952
OPTION_1: The function only returns the formatted context string and omits the source document objects, so callers cannot access provenance data to show users where the answer came from
OPTION_2_ID: ffc01349-2188-44ab-b0be-507e18367aa1
OPTION_2: The docs_content string is built incorrectly because it should use page_content before metadata in each iteration
OPTION_3_ID: b793d42b-7a0a-4cc2-b2b1-32affbfcd250
OPTION_3: The for loop should use enumerate to track index positions of each document
OPTION_4_ID: 806fc0d9-1d0c-4609-96a9-7b938640d499
OPTION_4: The function should convert docs_content to a list before returning it
CORRECT_OPTION: OPTION_1
EXPLANATION: The function returns only docs_content (a single string), not the original source document objects. When the caller tries to access result[1], it retrieves the second character of the string rather than a document object. Returning the raw source documents is essential so callers can display provenance information to users, which is the mechanism behind the RAG benefit of increased user trust.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval and Generation
CONCEPT: building_retrieval_context_function
QUESTION_ID: 8eecb341-8f40-4235-9717-7e2ea38c8b4c
QUESTION_KEY: rag_q16_retrieval_context_fn_cfix
BASE_QUESTION_KEYS: rag_q16_retrieval_context_fn
QUESTION_TEXT: The given code intends to allow callers to display source references to users, but the return statement prevents this. What is the minimal fix?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_rag_trust_benefit
CODE: def retrieve_context(retrieved_docs):
    docs_content = ""
    for doc in retrieved_docs:
        docs_content += f"Source: {doc['metadata']}\n"
        docs_content += f"Content: {doc['page_content']}\n\n"
    return docs_content
fake_docs = [
    {"metadata": {"source": "paper.pdf", "page": 1}, "page_content": "Attention is all you need."},
]
context, source_docs = retrieve_context(fake_docs)
print(source_docs[0]["metadata"])
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 0b22bbfe-e1f0-42c2-8e16-ed7dd7b0ce47
OPTION_1: Change the return statement to: return docs_content, retrieved_docs
OPTION_2_ID: 5e245ea8-051f-4c7b-96ca-9a065f432b47
OPTION_2: Change the return statement to: return retrieved_docs, docs_content
OPTION_3_ID: d40b9335-3dbe-490f-ac64-7a3340fc4d0a
OPTION_3: Add a second parameter to the function signature to accept a separate list for source documents
OPTION_4_ID: 1de03d34-3169-4bc1-8fa9-3cda7f596fb5
OPTION_4: Replace the for loop with a list comprehension that returns both content and metadata together
CORRECT_OPTION: OPTION_1
EXPLANATION: The only change needed is to return both the formatted context string and the original document objects together: return docs_content, retrieved_docs. This matches the intended unpacking on the caller side (context, source_docs = retrieve_context(fake_docs)) and gives callers access to the raw source documents so they can display provenance information to users, enabling the RAG trust benefit.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval and Generation
CONCEPT: building_retrieval_context_function
QUESTION_ID: f2d2ecd7-33a9-4f34-acfd-4b3726f2689f
QUESTION_KEY: rag_q16_retrieval_context_fn_cfun
BASE_QUESTION_KEYS: rag_q16_retrieval_context_fn
QUESTION_TEXT: What does the given code accomplish as a whole?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_rag_trust_benefit
CODE: def retrieve_context(retrieved_docs):
    docs_content = ""
    for doc in retrieved_docs:
        docs_content += f"Source: {doc['metadata']}\n"
        docs_content += f"Content: {doc['page_content']}\n\n"
    return docs_content, retrieved_docs
fake_docs = [
    {"metadata": {"source": "paper.pdf", "page": 1}, "page_content": "Transformers use attention."},
    {"metadata": {"source": "paper.pdf", "page": 4}, "page_content": "Encoders map input sequences."},
]
context, source_docs = retrieve_context(fake_docs)
print(type(context).__name__)
print(type(source_docs).__name__)
CODE_LANGUAGE: PYTHON
OPTION_1_ID: c7ebf72c-5a3d-45be-937c-218be2248365
OPTION_1: It builds a formatted string from retrieved document metadata and content, then returns both that string and the original document objects so callers have the context for the LLM and the provenance data for displaying sources to users
OPTION_2_ID: d22abfb3-a1a4-4c90-8aa8-36f4d863474f
OPTION_2: It searches a vector store for documents similar to a query and returns the top matching chunks ranked by similarity score
OPTION_3_ID: 3c51e3e1-5cfb-4315-b877-f95479388b77
OPTION_3: It converts each document's text into a numerical embedding and stores the embeddings alongside their metadata in a vector database
OPTION_4_ID: f2104c43-161c-46c5-b1ad-50883907d9c4
OPTION_4: It splits a large document into smaller chunks and formats each chunk with its source metadata before passing them to an LLM
CORRECT_OPTION: OPTION_1
EXPLANATION: The function iterates over already-retrieved documents, concatenates each document's metadata and page_content into a single formatted string (docs_content), and returns that string together with the original list of document objects. The formatted string is used as context for the LLM, while the returned document objects give callers the provenance data needed to show users where the answer came from.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval and Generation
CONCEPT: building_retrieval_context_function
QUESTION_ID: 2f3a6968-c5db-4a98-afd9-a328cada1fca
QUESTION_KEY: rag_q16_retrieval_context_fn_clogic
BASE_QUESTION_KEYS: rag_q16_retrieval_context_fn
QUESTION_TEXT: What does the for loop inside the given function accomplish?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_rag_trust_benefit
CODE: def retrieve_context(retrieved_docs):
    docs_content = ""
    for doc in retrieved_docs:
        docs_content += f"Source: {doc['metadata']}\n"
        docs_content += f"Content: {doc['page_content']}\n\n"
    return docs_content, retrieved_docs
fake_docs = [
    {"metadata": {"source": "paper.pdf", "page": 1}, "page_content": "Attention is all you need."},
    {"metadata": {"source": "paper.pdf", "page": 2}, "page_content": "Encoders process input tokens."},
]
context, source_docs = retrieve_context(fake_docs)
print(context.count("Source:"))
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 58aeb0ee-7516-4047-86be-c6675e98ef8d
OPTION_1: It iterates over each retrieved document and appends both its metadata and page content to a growing string, producing a single formatted block of text that combines all document sources and contents
OPTION_2_ID: 83bd8056-1802-4f3d-9786-d706e5044fbb
OPTION_2: It filters the retrieved documents to keep only those whose metadata matches a specified source file, discarding unrelated chunks
OPTION_3_ID: f0ba6453-e096-4cbf-b20d-c1b9c42061a0
OPTION_3: It ranks the retrieved documents by their similarity scores and reorders them before building the context string
OPTION_4_ID: f51ab1bc-28a5-4e3b-9cc7-9fbf5855eea6
OPTION_4: It splits each document's page_content into individual sentences and appends only the most relevant sentence per document to the context string
CORRECT_OPTION: OPTION_1
EXPLANATION: For each doc in retrieved_docs, the loop appends a "Source:" line containing the document's metadata and a "Content:" line containing its page_content to docs_content. After two iterations the string contains two "Source:" labels, which is why the print statement outputs 2. The loop performs no filtering, ranking, or sentence-level splitting — it simply accumulates all metadata and content into one formatted string.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval and Generation
CONCEPT: building_retrieval_context_function
QUESTION_ID: ec1a1579-4560-42e1-8707-bc7b2724d07e
QUESTION_KEY: rag_q16_retrieval_context_fn_ctxt
BASE_QUESTION_KEYS: rag_q16_retrieval_context_fn
QUESTION_TEXT: What is the output of the given code snippet?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_TEXTUAL
LEARNING_OUTCOME: understand_rag_trust_benefit
CODE: def retrieve_context(retrieved_docs):
    docs_content = ""
    for doc in retrieved_docs:
        docs_content += f"Source: {doc['metadata']}\n"
        docs_content += f"Content: {doc['page_content']}\n\n"
    return docs_content, retrieved_docs
fake_docs = [
    {"metadata": {"source": "paper.pdf", "page": 1}, "page_content": "Attention is all you need."},
]
context, source_docs = retrieve_context(fake_docs)
print(source_docs[0]["metadata"]["source"])
CODE_LANGUAGE: PYTHON
INPUT: 
OUTPUT: paper.pdf
EXPLANATION: The function returns the original retrieved_docs list unchanged as its second return value. source_docs therefore refers to the same list as fake_docs. Accessing source_docs[0]["metadata"]["source"] retrieves the value "paper.pdf" from the first document's metadata dictionary, which is what gets printed.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Retrieval and Generation
CONCEPT: building_retrieval_context_function
QUESTION_ID: f6b9721a-d2fc-433e-9fe4-e3330211ff29
QUESTION_KEY: rag_q16_retrieval_context_fn_cfib
BASE_QUESTION_KEYS: rag_q16_retrieval_context_fn
QUESTION_TEXT: What should replace the blank so that the function returns both the formatted context string and the original source document objects, enabling callers to display provenance information to users?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: FIB_CODING
LEARNING_OUTCOME: understand_rag_trust_benefit
CODE: def retrieve_context(retrieved_docs):
    docs_content = ""
    for doc in retrieved_docs:
        docs_content += f"Source: {doc['metadata']}\n"
        docs_content += f"Content: {doc['page_content']}\n\n"
    return docs_content, <InlineBlank>retrieved_docs</InlineBlank>
fake_docs = [
    {"metadata": {"source": "paper.pdf", "page": 1}, "page_content": "Attention is all you need."},
    {"metadata": {"source": "paper.pdf", "page": 2}, "page_content": "Encoders process input tokens."},
]
context, source_docs = retrieve_context(fake_docs)
print(len(source_docs))
CODE_LANGUAGE: PYTHON
INPUT_1: 
OUTPUT_1: 2
EXPLANATION: Filling the blank with retrieved_docs makes the function return both the formatted string and the original list of document objects. The caller unpacks them into context and source_docs. Since fake_docs contains two documents, len(source_docs) is 2. Returning the raw document objects is what allows callers to access metadata and display source references to users, supporting the RAG benefit of increased user trust.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Generation — LLM Prompt Construction
CONCEPT: constructing_llm_prompt_with_context
QUESTION_ID: 75a6cc29-6141-4dc7-84f6-0d9b07f13c3e
QUESTION_KEY: rag_q17_llm_prompt_construction_co
BASE_QUESTION_KEYS: rag_q17_llm_prompt_construction
QUESTION_TEXT: What does the given code print when executed?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: constructing_llm_prompt_with_context
CODE: context = "Transformers use attention mechanisms to process sequences."
system_message = f"""You are a helpful chatbot.
Use only the following pieces of context to answer the question. Don't makeup any new information: {context} """
messages = [
    {"role": "system", "content": system_message},
    {"role": "user", "content": "What is a transformer?"}
]
print(messages[0]["role"])
print(messages[1]["role"])
CODE_LANGUAGE: PYTHON
OPTION_1_ID: ce01276d-abc6-486e-8eac-a5398c296719
OPTION_1: system\nuser
OPTION_2_ID: 51e8b0cb-c179-4081-827a-5cf4edf8d3b5
OPTION_2: user\nsystem
OPTION_3_ID: f9445c7f-d74b-44ea-b81d-578ebe4ef02d
OPTION_3: system\nsystem
OPTION_4_ID: 22b21001-4ad2-403b-aeef-dd869bfa9cad
OPTION_4: assistant\nuser
CORRECT_OPTION: OPTION_1
EXPLANATION: The messages list is constructed with the system message at index 0 and the user message at index 1. Accessing "role" from each prints "system" first, then "user".
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Generation — LLM Prompt Construction
CONCEPT: constructing_llm_prompt_with_context
QUESTION_ID: 49a31465-e286-4cc6-9a7e-4fd8218ea123
QUESTION_KEY: rag_q17_llm_prompt_construction_cotf
BASE_QUESTION_KEYS: rag_q17_llm_prompt_construction
QUESTION_TEXT: The given code prints "user" as the first line of output. True or False?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: constructing_llm_prompt_with_context
CODE: context = "Attention mechanisms allow models to focus on relevant parts of input."
system_message = f"""You are a helpful chatbot.
Use only the following pieces of context to answer the question. Don't makeup any new information: {context} """
messages = [
    {"role": "system", "content": system_message},
    {"role": "user", "content": "What is attention?"}
]
print(messages[0]["role"])
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 95a626ac-dbbc-4a3b-85f5-d830675663b3
OPTION_1: True
OPTION_2_ID: 307c4984-bd9a-4658-b54b-196e918cefca
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: messages[0] holds the system message, so messages[0]["role"] evaluates to "system", not "user". The first line printed is "system".
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Generation — LLM Prompt Construction
CONCEPT: constructing_llm_prompt_with_context
QUESTION_ID: 9f520d3e-bf18-4830-92c6-506cdcc2a71f
QUESTION_KEY: rag_q17_llm_prompt_construction_cerr
BASE_QUESTION_KEYS: rag_q17_llm_prompt_construction
QUESTION_TEXT: The given code contains one error related to constructing the LLM prompt with context. What is the error?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: constructing_llm_prompt_with_context
CODE: context = "The encoder maps input sequences to continuous representations."
system_message = f"""You are a helpful chatbot.
Use only the following pieces of context to answer the question. Don't makeup any new information: {context} """
messages = [
    {"role": "user", "content": system_message},
    {"role": "user", "content": "What does the encoder do?"}
]
CODE_LANGUAGE: PYTHON
OPTION_1_ID: ec84ac27-910f-4f7c-b566-fae35f1131a3
OPTION_1: The context string is assigned to the wrong variable before being embedded in the f-string
OPTION_2_ID: 2b19c041-32a1-4e8f-a27f-a832ee21f482
OPTION_2: The system message is placed under the "user" role instead of the "system" role, so the LLM receives no system-level constraint
OPTION_3_ID: b1ce4320-8f3e-4c90-a2ac-095463f9995c
OPTION_3: The f-string uses curly braces around context, which causes a syntax error at runtime
OPTION_4_ID: 0a3d9559-c646-4d3a-9f89-9c179b8473f3
OPTION_4: The user query is missing from the system_message f-string, so the LLM cannot see the question
CORRECT_OPTION: OPTION_2
EXPLANATION: In the correct pattern, the message that instructs the LLM to use only the provided context must be assigned the "system" role. Placing it under "user" means the LLM treats it as a regular user turn and the system-level constraint grounding the response to the retrieved context is lost.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Generation — LLM Prompt Construction
CONCEPT: constructing_llm_prompt_with_context
QUESTION_ID: b052ffe4-4c4d-44cb-9cdd-a9271c047854
QUESTION_KEY: rag_q17_llm_prompt_construction_cfix
BASE_QUESTION_KEYS: rag_q17_llm_prompt_construction
QUESTION_TEXT: The given code has an error in how the LLM prompt is constructed with context. Which minimal change fixes the error?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: constructing_llm_prompt_with_context
CODE: context = "The decoder generates output sequences one token at a time."
system_message = f"""You are a helpful chatbot.
Use only the following pieces of context to answer the question. Don't makeup any new information: {context} """
messages = [
    {"role": "system", "content": "What does the decoder do?"},
    {"role": "user", "content": system_message}
]
CODE_LANGUAGE: PYTHON
OPTION_1_ID: a46e6a30-2497-4a45-948c-d0c920f72893
OPTION_1: Replace {"role": "system", "content": "What does the decoder do?"} with {"role": "system", "content": system_message} and replace {"role": "user", "content": system_message} with {"role": "user", "content": "What does the decoder do?"}
OPTION_2_ID: 618ffb94-3fe6-43bf-af5e-32756c09d044
OPTION_2: Remove the system message entry entirely and keep only the user message
OPTION_3_ID: 86616d9d-efc4-449a-8cb7-81ae4234a2e7
OPTION_3: Move the context variable assignment inside the messages list
OPTION_4_ID: cfab0935-1230-407c-87c5-9673896f7ee6
OPTION_4: Change the "system" role key to "assistant" and keep the content values as they are
CORRECT_OPTION: OPTION_1
EXPLANATION: The system_message (which embeds the retrieved context and the grounding instruction) must be the content of the "system" role entry, and the user's actual question must be the content of the "user" role entry. Swapping the content values between the two entries restores the correct prompt structure.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Generation — LLM Prompt Construction
CONCEPT: constructing_llm_prompt_with_context
QUESTION_ID: c5824926-72ad-4f46-9a13-4c58baed1f3b
QUESTION_KEY: rag_q17_llm_prompt_construction_cfun
BASE_QUESTION_KEYS: rag_q17_llm_prompt_construction
QUESTION_TEXT: What does the given code accomplish as a whole?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: constructing_llm_prompt_with_context
CODE: context = "Multi-head attention allows the model to jointly attend to information from different representation subspaces."
system_message = f"""You are a helpful chatbot.
Use only the following pieces of context to answer the question. Don't makeup any new information: {context} """
user_query = "What is multi-head attention?"
messages = [
    {"role": "system", "content": system_message},
    {"role": "user", "content": user_query}
]
print(len(messages))
print(messages[0]["role"])
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 18eec78d-4c83-4578-b4f0-9420f3763ff4
OPTION_1: It stores the retrieved context in a vector database and prepares it for similarity search
OPTION_2_ID: 529e4435-9f87-429d-bcda-d440c54d9e9d
OPTION_2: It constructs a two-message prompt that grounds the LLM in retrieved context via a system instruction and pairs it with the user query, then confirms the structure by printing the message count and the first role
OPTION_3_ID: 3c3d6830-1f10-4c6c-8f66-b9273e0ebbea
OPTION_3: It splits the retrieved context into chunks and assigns each chunk to a separate message in the list
OPTION_4_ID: dced599c-e8fb-463d-875a-82f0c103f72c
OPTION_4: It initialises the LLM model with the retrieved context as its training data before invoking it
CORRECT_OPTION: OPTION_2
EXPLANATION: The code builds the messages list used to invoke the LLM: the system message embeds the retrieved context with an instruction not to fabricate information, and the user message holds the query. The two print statements confirm there are 2 messages and that the first is the "system" role entry.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Generation — LLM Prompt Construction
CONCEPT: constructing_llm_prompt_with_context
QUESTION_ID: ef27989d-1e6f-4084-b041-99e633141ce1
QUESTION_KEY: rag_q17_llm_prompt_construction_clogic
BASE_QUESTION_KEYS: rag_q17_llm_prompt_construction
QUESTION_TEXT: What does the for loop in the given code accomplish?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: constructing_llm_prompt_with_context
CODE: retrieved_docs = [
    type("Doc", (), {"metadata": {"source": "paper.pdf", "page": 1}, "page_content": "Attention is a mechanism that maps queries to values."})(),
    type("Doc", (), {"metadata": {"source": "paper.pdf", "page": 3}, "page_content": "The encoder processes the full input sequence."})()
]
docs_content = ""
for doc in retrieved_docs:
    docs_content += f"Source: {doc.metadata}\n"
    docs_content += f"Content: {doc.page_content}\n\n"
system_message = f"""You are a helpful chatbot.
Use only the following pieces of context to answer the question. Don't makeup any new information: {docs_content} """
print(len(system_message) > 0)
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 9291f9cd-f898-4722-addf-848f6431fd93
OPTION_1: It filters retrieved documents to keep only those whose page number is greater than zero
OPTION_2_ID: bfa5bb19-7495-4a2e-a1b4-5f2393b7f2b1
OPTION_2: It iterates over each retrieved document and concatenates its metadata and page content into a single context string that is then embedded in the system message
OPTION_3_ID: 653ac8ca-a1cc-482a-87bb-89a42a5b4739
OPTION_3: It converts each retrieved document into a separate system message and appends all of them to the messages list
OPTION_4_ID: a8f9d1e2-dd92-4ca3-999b-e5a1005a051c
OPTION_4: It counts the total number of tokens across all retrieved documents and stores the result in docs_content
CORRECT_OPTION: OPTION_2
EXPLANATION: The loop walks through each document in retrieved_docs, appending the document's metadata and page_content to docs_content. The accumulated string is then inserted into the system_message f-string so the LLM receives all retrieved context in one grounding instruction.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Generation — LLM Prompt Construction
CONCEPT: constructing_llm_prompt_with_context
QUESTION_ID: e7aa88a9-ea0e-4a30-aaf0-f04be5d391ff
QUESTION_KEY: rag_q17_llm_prompt_construction_ctxt
BASE_QUESTION_KEYS: rag_q17_llm_prompt_construction
QUESTION_TEXT: What is the output of the given code snippet?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_TEXTUAL
LEARNING_OUTCOME: constructing_llm_prompt_with_context
CODE: context = "Positional encoding adds information about token positions to embeddings."
system_message = f"""You are a helpful chatbot.
Use only the following pieces of context to answer the question. Don't makeup any new information: {context} """
messages = [
    {"role": "system", "content": system_message},
    {"role": "user", "content": "What is positional encoding?"}
]
print(messages[1]["role"])
print(messages[1]["content"])
CODE_LANGUAGE: PYTHON
INPUT: 
OUTPUT: user
What is positional encoding?
EXPLANATION: messages[1] is the user entry in the list. Printing messages[1]["role"] outputs "user" and printing messages[1]["content"] outputs the user query string "What is positional encoding?".
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Generation — LLM Prompt Construction
CONCEPT: constructing_llm_prompt_with_context
QUESTION_ID: 68b8b3c6-f32f-4882-94fa-2f8194a4db47
QUESTION_KEY: rag_q17_llm_prompt_construction_cfib
BASE_QUESTION_KEYS: rag_q17_llm_prompt_construction
QUESTION_TEXT: Complete the given code so that the system message is placed under the correct role, grounding the LLM in the retrieved context and preventing it from fabricating new information.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: FIB_CODING
LEARNING_OUTCOME: constructing_llm_prompt_with_context
CODE: context = "The transformer architecture relies on self-attention to model dependencies."
system_message = f"""You are a helpful chatbot.
Use only the following pieces of context to answer the question. Don't makeup any new information: {context} """
messages = [
    {"role": <InlineBlank>"system"</InlineBlank>, "content": system_message},
    {"role": "user", "content": "How does the transformer model dependencies?"}
]
print(messages[0]["role"])
CODE_LANGUAGE: PYTHON
INPUT_1: 
OUTPUT_1: system
EXPLANATION: The system message that embeds the retrieved context and the no-fabrication instruction must be assigned the "system" role so the LLM treats it as a top-level constraint. Filling the blank with "system" makes messages[0]["role"] equal to "system", which is what the print statement outputs.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: End-to-End RAG Pipeline
CONCEPT: end_to_end_rag_pipeline_flow
QUESTION_ID: 88ddd830-d8aa-4fd9-bfe1-5ff274f1f924
QUESTION_KEY: rag_q18_e2e_pipeline_flow_v2
BASE_QUESTION_KEYS: rag_q18_e2e_pipeline_flow
QUESTION_TEXT: What does the retriever do with the user's question before comparing it to stored chunk embeddings?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: end_to_end_rag_pipeline_flow
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 2d26af15-b02b-4921-9e71-84bb2a9162a5
OPTION_1: Converts the question into an embedding vector
OPTION_2_ID: 6d891a61-fb5b-4373-87ea-23ecd015014f
OPTION_2: Splits the question into smaller character chunks
OPTION_3_ID: 3a073db7-a22f-4c8a-b0e2-f1dd074ae2e6
OPTION_3: Fine-tunes the LLM using the question as input
OPTION_4_ID: 4a32e443-684c-4fc0-ab49-027b695b0752
OPTION_4: Stores the question directly in the vector database
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. At query time, the user's question is first converted into an embedding vector, which is then compared against stored chunk embeddings using cosine similarity to find the most relevant chunks.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: End-to-End RAG Pipeline
CONCEPT: end_to_end_rag_pipeline_flow
QUESTION_ID: 27ea4d0f-cc3e-4917-b41c-377114684560
QUESTION_KEY: rag_q18_e2e_pipeline_flow_fill
BASE_QUESTION_KEYS: rag_q18_e2e_pipeline_flow
QUESTION_TEXT: In the DocuChat pipeline, after retrieving relevant chunks, they are used to \_\_\_\_\_\_\_ the user's prompt before the LLM generates an answer.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: end_to_end_rag_pipeline_flow
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 66ea140f-992f-4620-8cc7-e8c4b2ea7339
OPTION_1: Augment
OPTION_2_ID: bf68b1f7-7f60-453e-bc06-5907b3769db2
OPTION_2: Re-embed
OPTION_3_ID: ef016c94-64ea-4577-b620-dd7b81567c8b
OPTION_3: Split
OPTION_4_ID: 7836a41e-0bbc-42d6-bcd7-36199da30320
OPTION_4: Store
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. The "A" in RAG stands for Augment — retrieved chunks are added to the user's prompt to provide grounded context before the LLM generates its response.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: End-to-End RAG Pipeline
CONCEPT: end_to_end_rag_pipeline_flow
QUESTION_ID: faa43e45-2e9a-499c-acc3-49da9e87e2a0
QUESTION_KEY: rag_q18_e2e_pipeline_flow_tf_true
BASE_QUESTION_KEYS: rag_q18_e2e_pipeline_flow
QUESTION_TEXT: In the DocuChat pipeline, the LLM generates its final answer using both the retrieved document chunks and its own language knowledge.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: end_to_end_rag_pipeline_flow
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 99d9d566-5aaf-4fa1-8a7e-930c869c08ad
OPTION_1: True
OPTION_2_ID: a55827ed-6abd-4773-9f1a-142613e6f413
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 (True) is correct. The Generate step in RAG produces a better answer using both the retrieved information and the LLM's knowledge, combining grounded context with language generation capability.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: End-to-End RAG Pipeline
CONCEPT: end_to_end_rag_pipeline_flow
QUESTION_ID: 9636b303-5175-4231-981f-64469a80f588
QUESTION_KEY: rag_q18_e2e_pipeline_flow_tf_false
BASE_QUESTION_KEYS: rag_q18_e2e_pipeline_flow
QUESTION_TEXT: In the DocuChat pipeline, the similarity search is performed before the user's question is converted into an embedding.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: end_to_end_rag_pipeline_flow
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: c6ab1650-45e8-4c25-86d5-b7e45cb4fef2
OPTION_1: True
OPTION_2_ID: b3ef6b60-d32e-4dbe-a5d0-0084d2bb43ff
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 (False) is correct. The user's question must first be converted into an embedding vector, and only then is that vector compared against stored chunk embeddings via similarity search — embedding the query precedes the search.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: End-to-End RAG Pipeline
CONCEPT: end_to_end_rag_pipeline_flow
QUESTION_ID: fb3fbb5f-d6e9-4c3a-8834-70a442cb0556
QUESTION_KEY: rag_q18_e2e_pipeline_flow_sb_two
BASE_QUESTION_KEYS: rag_q18_e2e_pipeline_flow
QUESTION_TEXT: Statement I: At query time, cosine similarity is used to identify which stored chunk embeddings are closest in meaning to the query embedding. Statement II: The system prompt in DocuChat instructs the LLM to use only the retrieved context and not to fabricate new information.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: end_to_end_rag_pipeline_flow
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 41a5ceaa-3a46-4aba-bcba-ac440d4b8276
OPTION_1: Only Statement I
OPTION_2_ID: 6d0758d4-2b67-42ef-ac8e-0e2ed6434768
OPTION_2: Only Statement II
OPTION_3_ID: d547ed88-21cc-4161-a6cf-f1eb224d0d15
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: f508cb97-8ff8-48d3-b8f7-fd9c5d27b956
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_3
EXPLANATION: OPTION_3 is correct. Both statements are true. The retriever uses cosine similarity to rank chunk embeddings by closeness to the query vector, and the system message explicitly tells the LLM to use only the provided context and not make up new information.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: End-to-End RAG Pipeline
CONCEPT: end_to_end_rag_pipeline_flow
QUESTION_ID: 9243851d-4132-432d-976a-cb13f3d51edd
QUESTION_KEY: rag_q18_e2e_pipeline_flow_multi
BASE_QUESTION_KEYS: rag_q18_e2e_pipeline_flow
QUESTION_TEXT: Which of the following are operations that occur at query time in the DocuChat RAG pipeline?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: end_to_end_rag_pipeline_flow
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 4a125186-8a3b-4ef5-85ec-be37f81e2be4
OPTION_1: Converting the user query into an embedding vector
OPTION_2_ID: 3c2d43eb-863e-4d91-985a-b01e217c2877
OPTION_2: Running similarity search against stored chunk embeddings
OPTION_3_ID: f941fbef-d958-4744-8710-8ce51f86c628
OPTION_3: Splitting the original PDF into character-level chunks
OPTION_4_ID: 0f55dddd-8ae9-4c08-881e-e3db6608591a
OPTION_4: Augmenting the prompt with retrieved chunks before LLM generation
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_4
EXPLANATION: OPTION_1, OPTION_2, and OPTION_4 are correct. At query time, the pipeline embeds the user query, performs similarity search to find relevant chunks, and augments the prompt with those chunks before the LLM generates an answer. Splitting the PDF into chunks (OPTION_3) is an indexing-time operation, not a query-time operation.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: End-to-End RAG Pipeline
CONCEPT: end_to_end_rag_pipeline_flow
QUESTION_ID: 41b4649a-24ae-42e9-80bc-2be1402ee52b
QUESTION_KEY: rag_q18_e2e_pipeline_flow_all
BASE_QUESTION_KEYS: rag_q18_e2e_pipeline_flow
QUESTION_TEXT: Which of the following are stated benefits of the RAG approach in DocuChat?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: end_to_end_rag_pipeline_flow
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 847db32e-1e08-47fc-b912-576b75bd718e
OPTION_1: Answers are grounded in provided facts, reducing hallucinations
OPTION_2_ID: e89ad958-915e-409c-8713-1e6f3190a984
OPTION_2: Users can see the source of the information, increasing trust
OPTION_3_ID: d96d6959-96ff-4a42-a043-bc4709fdd65e
OPTION_3: Responses are based on up-to-date data from the knowledge base
OPTION_4_ID: d1356f45-a641-488b-9139-09f5dd5b6351
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 (All of the given options) is correct. RAG's listed benefits include decreased hallucinations because responses are grounded in provided facts, increased user trust because sources are visible, and current information because answers draw from an up-to-date knowledge base.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: End-to-End RAG Pipeline
CONCEPT: end_to_end_rag_pipeline_flow
QUESTION_ID: 805a85dd-ab67-498f-a3e8-57f8945e049a
QUESTION_KEY: rag_q18_e2e_pipeline_flow_none
BASE_QUESTION_KEYS: rag_q18_e2e_pipeline_flow
QUESTION_TEXT: Which of the following correctly describes an operation that occurs at query time in the DocuChat RAG pipeline?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: end_to_end_rag_pipeline_flow
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 1e2dcca2-4f79-4f30-bef6-eae21879c085
OPTION_1: The PDF document is loaded and split into chunks for the first time
OPTION_2_ID: b18e8c0b-5108-43db-b890-f164677feb75
OPTION_2: The LLM is fine-tuned using the retrieved chunks as training data
OPTION_3_ID: 0e54358b-4fdc-408d-83d2-b9f7bc748f34
OPTION_3: Chunk embeddings are deleted and re-created from the vector store
OPTION_4_ID: a03ec10a-c5cd-4a38-b31e-93cb3c6ad0f6
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 (None of the given options) is correct. Loading and splitting documents happens during indexing, not at query time. Fine-tuning the LLM is a separate approach entirely, not part of RAG. Deleting and re-creating chunk embeddings at query time is not part of the pipeline — stored embeddings are searched, not regenerated.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: End-to-End RAG Pipeline
CONCEPT: end_to_end_rag_pipeline_flow
QUESTION_ID: 45cabc7a-223a-4b0a-be1d-1a5d0f1b2b6e
QUESTION_KEY: rag_q18_e2e_pipeline_flow_match
BASE_QUESTION_KEYS: rag_q18_e2e_pipeline_flow
QUESTION_TEXT: Match each RAG pipeline step in List I with its correct description in List II.
**List I**
A. Retrieve
B. Augment
C. Generate
**List II**
1. Add retrieved chunks to the user's question as context
2. Produce a grounded answer using the LLM and provided context
3. Find the most relevant chunks via similarity search on embeddings
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: end_to_end_rag_pipeline_flow
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: dabd830a-eddc-4d43-ae0f-c1336d2fa946
OPTION_1: A-3, B-1, C-2
OPTION_2_ID: bd5b4cd4-e815-4d64-a582-9387b87b9bee
OPTION_2: A-1, B-3, C-2
OPTION_3_ID: 8cc61f15-7a52-4134-a2f6-194f5b4fa6d2
OPTION_3: A-3, B-2, C-1
OPTION_4_ID: b5451592-7740-400c-a984-1456d123fe29
OPTION_4: A-2, B-1, C-3
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 (A-3, B-1, C-2) is correct. Retrieve (A) involves finding the most relevant chunks via similarity search; Augment (B) means adding those retrieved chunks to the user's question as context; Generate (C) is the step where the LLM produces a grounded answer using both the context and its language knowledge.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: vector_store_provider_comparison
QUESTION_ID: bea9b125-b06c-46b0-beec-9a366bfb322e
QUESTION_KEY: rag_q19_vector_store_comparison_co
BASE_QUESTION_KEYS: rag_q19_vector_store_comparison
QUESTION_TEXT: What does the given code print?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_vector_store_persistence
CODE: from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
vector_store = Chroma(
    collection_name="research_collection",
    embedding_function=embedding_model
)
config = {
    "persisted": vector_store._persist_directory is not None,
    "collection": vector_store._collection.name
}
print(config["persisted"])
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 318755d5-4517-4842-afca-033467f19b04
OPTION_1: True
OPTION_2_ID: ede2efcf-779b-493f-8155-15e79b2f4d53
OPTION_2: False
OPTION_3_ID: 44c72307-8109-4259-b9ee-e7eed3e3f180
OPTION_3: research_collection
OPTION_4_ID: dd5bbbe2-9751-4a2a-8494-cede3875a7ae
OPTION_4: None
CORRECT_OPTION: OPTION_2
EXPLANATION: Because no `persist_directory` argument is passed to `Chroma`, the `_persist_directory` attribute is `None`. The expression `vector_store._persist_directory is not None` therefore evaluates to `False`, which is what gets printed.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: vector_store_provider_comparison
QUESTION_ID: faa84e9e-9f3c-40b7-a359-dd927c57cd96
QUESTION_KEY: rag_q19_vector_store_comparison_cotf
BASE_QUESTION_KEYS: rag_q19_vector_store_comparison
QUESTION_TEXT: The given code creates a ChromaDB vector store whose index will persist to disk and survive after the session ends. True or False?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_vector_store_persistence
CODE: from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
vector_store = Chroma(
    collection_name="research_collection",
    embedding_function=embedding_model
)
CODE_LANGUAGE: PYTHON
OPTION_1_ID: bd794b78-a39c-4991-b80e-249a6509be25
OPTION_1: True
OPTION_2_ID: a6661560-f666-4067-a7e9-3badfc7f9569
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: The `Chroma` initialisation here omits the `persist_directory` argument. Without it, ChromaDB stores the index only in memory. When the session ends, all embeddings are lost and must be recreated from scratch on the next run — nothing is written to disk.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: vector_store_provider_comparison
QUESTION_ID: e61cbd1b-43c7-4b5e-bef7-e1f62c1bb098
QUESTION_KEY: rag_q19_vector_store_comparison_cerr
BASE_QUESTION_KEYS: rag_q19_vector_store_comparison
QUESTION_TEXT: The given code is intended to build a persistent ChromaDB vector store so that embeddings survive across sessions. What is the error in the code?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_vector_store_persistence
CODE: from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
vector_store = Chroma(
    collection_name="research_collection",
    embedding_function=embedding_model,
    collection_metadata={"hnsw:space": "cosine"}
)
document_ids = vector_store.add_documents(documents=all_splits)
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 10130fe6-efa6-413a-b8d3-f1bc8bcb3830
OPTION_1: The `collection_metadata` argument is not a valid parameter for `Chroma` and causes an error
OPTION_2_ID: 4d837d8c-ff05-4e1c-932c-5b905aa5c1c4
OPTION_2: The `persist_directory` argument is missing, so the index is stored only in memory and will be lost when the session ends
OPTION_3_ID: 8ed95d6b-2946-45ed-9e54-535943cccb4d
OPTION_3: `add_documents` must be called before `Chroma` is initialised, otherwise documents are not indexed
OPTION_4_ID: 3d4fc964-7439-4186-9f7e-111cdafe1083
OPTION_4: The `embedding_function` must be passed as a list when using HuggingFace embeddings with ChromaDB
CORRECT_OPTION: OPTION_2
EXPLANATION: The intent is to persist embeddings across sessions, but `persist_directory` is not provided. Without it, ChromaDB keeps the index only in memory, so all stored embeddings are lost once the session terminates. Adding `persist_directory="./chroma_langchain_db"` would write the index to disk and fix the problem.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: vector_store_provider_comparison
QUESTION_ID: e0aef407-c986-4b7b-af8a-193aa6dd2e37
QUESTION_KEY: rag_q19_vector_store_comparison_cfix
BASE_QUESTION_KEYS: rag_q19_vector_store_comparison
QUESTION_TEXT: The given code is meant to create a ChromaDB vector store that saves its index to disk so embeddings are available in future sessions. What is the minimal fix to achieve this?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_vector_store_persistence
CODE: from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
vector_store = Chroma(
    collection_name="research_collection",
    embedding_function=embedding_model
)
document_ids = vector_store.add_documents(documents=all_splits)
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 2cb73b88-272e-4032-a753-8ef1e9a45393
OPTION_1: Replace `HuggingFaceEmbeddings` with `OpenAIEmbeddings` so that embeddings are stored remotely
OPTION_2_ID: 35642475-f55f-48bd-8215-9e162f1b30a7
OPTION_2: Add `persist_directory="./chroma_langchain_db"` as an argument inside the `Chroma(...)` call
OPTION_3_ID: cb00999c-cfbb-42cf-9f29-c2bea0ee081e
OPTION_3: Call `vector_store.save()` after `add_documents` to trigger disk serialisation
OPTION_4_ID: 5cafe053-bb52-4c17-abbe-2402b7d49390
OPTION_4: Set `collection_name` to a file path so ChromaDB knows where to write the collection
CORRECT_OPTION: OPTION_2
EXPLANATION: The only missing piece is the `persist_directory` argument. Adding `persist_directory="./chroma_langchain_db"` inside the `Chroma(...)` call instructs ChromaDB to write the index to that folder on disk, creating a `chroma.sqlite3` database file that persists across sessions. No other change is needed.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: vector_store_provider_comparison
QUESTION_ID: d77f8b4f-e27e-4b8a-b1d8-24745c2ccf5c
QUESTION_KEY: rag_q19_vector_store_comparison_cfun
BASE_QUESTION_KEYS: rag_q19_vector_store_comparison
QUESTION_TEXT: What does the given code accomplish as a whole?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_vector_store_persistence
CODE: from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
vector_store = Chroma(
    collection_name="research_collection",
    embedding_function=embedding_model,
    persist_directory="./chroma_langchain_db"
)
document_ids = vector_store.add_documents(documents=all_splits)
sample = vector_store.get(limit=1, include=["embeddings", "documents"])
print(document_ids[:3])
CODE_LANGUAGE: PYTHON
OPTION_1_ID: fd1900c4-85d2-453b-830a-a7af719a21bd
OPTION_1: It fine-tunes a HuggingFace language model on the document splits and saves the model weights to disk
OPTION_2_ID: 2c08799c-a1e3-4d7d-bb05-b8356ab7ca90
OPTION_2: It initialises an in-memory ChromaDB collection, adds document splits as embeddings, and prints the first three document IDs
OPTION_3_ID: 1cbc6671-1af3-4d89-8fd2-eed003ffefa2
OPTION_3: It initialises a persistent ChromaDB vector store, stores embeddings of document splits to disk, and prints the first three document IDs
OPTION_4_ID: b0cccc52-2660-4072-a533-61050637fdc3
OPTION_4: It queries an existing ChromaDB collection for the three most similar documents to a user question and prints their IDs
CORRECT_OPTION: OPTION_3
EXPLANATION: The code creates a `Chroma` vector store with a `persist_directory`, which means the index is saved to disk at `./chroma_langchain_db`. It then adds the document splits as embeddings via `add_documents`, retrieves one sample entry to confirm storage, and finally prints the first three generated document IDs.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: vector_store_provider_comparison
QUESTION_ID: 44aea3e7-0533-4b5b-a1f2-9a183dde05a4
QUESTION_KEY: rag_q19_vector_store_comparison_clogic
BASE_QUESTION_KEYS: rag_q19_vector_store_comparison
QUESTION_TEXT: What does the conditional block inside the given code determine?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_vector_store_persistence
CODE: from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
persist_path = "./chroma_langchain_db"
vector_store = Chroma(
    collection_name="research_collection",
    embedding_function=embedding_model,
    persist_directory=persist_path
)
if persist_path:
    print("Index will be saved to disk at: " + persist_path)
else:
    print("Index is in-memory only and will be lost when the session ends.")
CODE_LANGUAGE: PYTHON
OPTION_1_ID: ce50862d-0cd8-409a-bc1a-7673428c74fd
OPTION_1: It checks whether the embedding model has been successfully loaded before allowing documents to be added
OPTION_2_ID: 082ac615-ed20-4dd6-8e14-d339af03a21e
OPTION_2: It checks whether `persist_path` is a truthy value to decide whether to report that the index will be saved to disk or exist only in memory
OPTION_3_ID: cf446c75-fb22-4480-b10c-e4336dc37658
OPTION_3: It verifies that the ChromaDB collection name is non-empty before initialising the vector store
OPTION_4_ID: d2439e09-a469-435d-bcdc-d9d72a0a54b1
OPTION_4: It determines whether the similarity search method should use cosine or Euclidean distance based on the storage location
CORRECT_OPTION: OPTION_2
EXPLANATION: The `if persist_path:` condition evaluates whether `persist_path` holds a truthy (non-empty) string. If it does, the branch reports that the index will be persisted to disk at that path. If `persist_path` were `None` or an empty string, the `else` branch would warn that the index exists only in memory and will be lost when the session ends — directly illustrating the consequence of omitting `persist_directory`.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: vector_store_provider_comparison
QUESTION_ID: 3941efc9-a4ea-4744-8731-c10c3373fafa
QUESTION_KEY: rag_q19_vector_store_comparison_ctxt
BASE_QUESTION_KEYS: rag_q19_vector_store_comparison
QUESTION_TEXT: What is the output of the given code snippet?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_TEXTUAL
LEARNING_OUTCOME: understand_vector_store_persistence
CODE: persist_directory = None
if persist_directory:
    storage_mode = "persistent"
else:
    storage_mode = "in-memory"
print(storage_mode)
CODE_LANGUAGE: PYTHON
INPUT: 
OUTPUT: in-memory
EXPLANATION: `persist_directory` is set to `None`, which is falsy. The `if` condition therefore evaluates to `False`, so the `else` branch executes and assigns `"in-memory"` to `storage_mode`. That string is then printed. This mirrors the ChromaDB behaviour where omitting `persist_directory` results in a vector store that exists only in memory.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Retrieval-Augmented Generation
SUB_TOPIC: Vector Store Configuration
CONCEPT: vector_store_provider_comparison
QUESTION_ID: b22febec-97f3-4176-a98c-1ea11f02580f
QUESTION_KEY: rag_q19_vector_store_comparison_cfib
BASE_QUESTION_KEYS: rag_q19_vector_store_comparison
QUESTION_TEXT: What value should replace the blank so that the ChromaDB vector store saves its index to disk and the code prints "Storage: persistent"?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: FIB_CODING
LEARNING_OUTCOME: understand_vector_store_persistence
CODE: from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
vector_store = Chroma(
    collection_name="research_collection",
    embedding_function=embedding_model,
    persist_directory=<InlineBlank>"./chroma_langchain_db"</InlineBlank>
)
if vector_store._persist_directory:
    print("Storage: persistent")
else:
    print("Storage: in-memory")
CODE_LANGUAGE: PYTHON
INPUT_1: 
OUTPUT_1: Storage: persistent
EXPLANATION: Passing `"./chroma_langchain_db"` as the `persist_directory` argument gives `vector_store._persist_directory` a truthy non-empty string value. The `if` condition therefore evaluates to `True`, and the code prints "Storage: persistent". Without this argument, `_persist_directory` would be `None`, the `else` branch would execute, and the index would exist only in memory.
BLOOM_LEVEL: UNDERSTAND
-END-
