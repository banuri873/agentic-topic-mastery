TOPIC: AI In The Real World
SUB_TOPIC: Enterprise-Scale RAG Systems
CONCEPT: enterprise_scale_rag_systems
QUESTION_ID: 80145c4a-65df-4d2f-8212-2f4f497461a0
QUESTION_KEY: Q002_ENTERPRISE_RAG_SCALE
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Amazon Q solves the problem of finding answers within AWS documentation by implementing which type of system architecture?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: enterprise_scale_rag_systems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 21811b19-827d-4ae8-a1e6-79916e9a389a
OPTION_1: A real-time web crawler that indexes all AWS pages every minute
OPTION_2_ID: 1997d679-a76e-4f1a-a472-fd69faf1aa68
OPTION_2: An enterprise-scale RAG system trained on 17 years of AWS content, built on Amazon Bedrock with multiple foundation models
OPTION_3_ID: 9aa31a57-18cc-4ec3-a4aa-d60f4536b6d3
OPTION_3: A distributed database that stores all AWS documentation in plain text format
OPTION_4_ID: a1f4e9ec-c67d-4a6b-8f26-ddb07c5ad6a2
OPTION_4: A rule-based system that matches user queries to predefined answer templates
CORRECT_OPTION: OPTION_2
EXPLANATION: Amazon Q is explicitly described as an enterprise-scale RAG system built on Amazon Bedrock using multiple foundation models to retrieve from documentation, blogs, and support articles—the same RAG architecture taught in the course but at larger scale.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: RAG Systems in Production
CONCEPT: rag_applications_in_real_world
QUESTION_ID: 44347f68-22a5-4b90-a3e5-cf7a8bb68f9b
QUESTION_KEY: Q003_RAG_REAL_WORLD_APPS
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Which of the following is a real-world application of RAG systems?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: identify_rag_production_examples
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 1b16946d-bdde-4b2d-97af-8b575ee31251
OPTION_1: Amazon Rufus, a shopping assistant trained on product catalogs and reviews
OPTION_2_ID: d736465d-5c21-4f22-bf63-425f8a25b03a
OPTION_2: Perplexity, an answer engine using Vespa.ai for its vector store, serving 22 million users with hybrid retrieval and semantic search
OPTION_3_ID: e5d0a1fd-c78a-464b-ae77-97376e5ea315
OPTION_3: ChatGPT's ability to identify rare diseases from symptom descriptions
OPTION_4_ID: 7358f68e-6ca9-4ffc-93d7-6a7f4ffd84b5
OPTION_4: Claude Web Search, which calls a `web_search()` tool to return results with citations
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. Perplexity is explicitly described in the material as a RAG application using Vespa.ai for its vector store with hybrid retrieval and semantic search, serving 22 million users and handling 780 million monthly queries. OPTION_1 (Rufus) is mentioned as a real-world case but is not explicitly described as a RAG system in the material. OPTION_3 describes disease identification, which is LLM pattern recognition, not RAG. OPTION_4 describes tool calling, not RAG.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Tool Calling for External Data Access
CONCEPT: tool_calling_for_external_data
QUESTION_ID: 87006b9c-15b6-4ecc-b5bd-62e7a06f7a3c
QUESTION_KEY: Q004_TOOL_CALLING_EXTERNAL
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: When a user asks Claude "What's the weather today?" and Claude returns results with citations, which mechanism enables Claude to access current weather data?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: tool_calling_for_external_data
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: b6b4f2f1-e8ab-48a3-b3ce-c390eee11c16
OPTION_1: Pre-trained knowledge of all historical weather patterns
OPTION_2_ID: a30ad282-cf67-4524-9d65-b7b82101c001
OPTION_2: Tool calling, where Claude invokes a web_search() function to retrieve real-time data
OPTION_3_ID: 98dfe676-4995-4a80-a888-ef6d619d3364
OPTION_3: Direct connection to satellite imagery processing systems
OPTION_4_ID: efe97891-b2c7-4676-ae58-4811ece5ba83
OPTION_4: Autonomous decision-making that generates weather predictions without external data
CORRECT_OPTION: OPTION_2
EXPLANATION: Claude uses tool calling to invoke the web_search() function, which retrieves external data and returns results with citations—this is the tool calling mechanism that enables LLMs to access real-time information beyond their training data.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Agents and Autonomous Decision-Making
CONCEPT: ai_agents_autonomous_decision_making
QUESTION_ID: 545cbaeb-19bc-4eab-8a22-e11523e3cd84
QUESTION_KEY: Q005_AGENTS_AUTONOMOUS_DECISION
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: What is the core architecture that enables ChatGPT agents to autonomously browse websites, fill forms, book reservations, and order food?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_agents_autonomous_decision_making
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: b2983648-200c-465e-bae5-c357dcb1b0d9
OPTION_1: A rule-based system with hardcoded instructions for each task type
OPTION_2_ID: b0be6b2f-4c64-4eb8-828b-2fda50804b99
OPTION_2: LLM + Tools + Autonomous Decision Making
OPTION_3_ID: 0580552d-21a4-4f18-b9bb-4c6b1e62a0c3
OPTION_3: Pre-programmed workflows that execute without any AI involvement
OPTION_4_ID: 810a751c-178f-4b09-94f9-c9712707552f
OPTION_4: Real-time human operators controlling each agent action remotely
CORRECT_OPTION: OPTION_2
EXPLANATION: Agents are defined as the combination of LLM + Tools + Autonomous Decision Making, which is the same architecture taught in the course and enables agents to take independent actions like browsing, filling forms, and making reservations.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Solving Real-World Problems
CONCEPT: ai_solving_real_world_problems
QUESTION_ID: aa660936-16cb-4088-a079-5d26cf4b82dc
QUESTION_KEY: Q006_AI_REAL_WORLD_PROBLEMS
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Which of the following demonstrates AI solving a real-world problem by achieving measurable business impact?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_solving_real_world_problems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: da457630-6af6-4519-9bd4-520b661019d7
OPTION_1: Zomato's agent handling order issues and achieving 2x customer satisfaction and 75% faster responses while processing over 1000 messages per minute
OPTION_2_ID: 4c50d2a7-e630-4a78-a7da-d0ee5f57dcf2
OPTION_2: A theoretical AI system designed to optimize restaurant operations but not yet deployed
OPTION_3_ID: 7bd9835a-3261-4d7a-82e7-372d9dd6712a
OPTION_3: ChatGPT identifying a rare disease in a single case study without follow-up validation
OPTION_4_ID: 8e7c6c43-3997-4fa8-850a-6c16486ddb86
OPTION_4: An AI model trained on historical data but never tested in production environments
CORRECT_OPTION: OPTION_1
EXPLANATION: Zomato's agent demonstrates AI solving real-world problems with measurable impact—2x customer satisfaction improvement, 75% faster responses, and processing 1000+ messages per minute—showing concrete business value in production.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Enterprise-Scale RAG Systems
CONCEPT: enterprise_scale_rag_systems
QUESTION_ID: 4c58f40c-280f-4b97-909a-a216a297cbab
QUESTION_KEY: Q002_ENTERPRISE_RAG_SCALE_v2
BASE_QUESTION_KEYS: Q002_ENTERPRISE_RAG_SCALE
QUESTION_TEXT: What is the primary technical foundation that Amazon Q uses to retrieve answers from AWS documentation at enterprise scale?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: enterprise_scale_rag_systems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 45297a61-5b7b-4e4d-9949-b3cac29cf13b
OPTION_1: Amazon Bedrock with multiple foundation models
OPTION_2_ID: 2a82712e-1426-4a7b-9046-3107005dfbcc
OPTION_2: A keyword-matching algorithm applied to plain text files
OPTION_3_ID: 4ec80722-a7a9-4fd8-ba0a-94ac3fe54c53
OPTION_3: Manual curation by AWS support engineers
OPTION_4_ID: add52b9a-fac3-4e02-be93-b463a250d0c9
OPTION_4: A web crawler that refreshes documentation every 24 hours
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. The reading material explicitly states that Amazon Q is built on Amazon Bedrock and uses multiple foundation models to retrieve from documentation, blogs, and support articles—this is the enterprise-scale RAG architecture that solves the problem of finding answers within over 100,000 pages of AWS documentation.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Enterprise-Scale RAG Systems
CONCEPT: enterprise_scale_rag_systems
QUESTION_ID: d971dd1a-e89d-4d52-8ba1-ada81710aaed
QUESTION_KEY: Q002_ENTERPRISE_RAG_SCALE_fill
BASE_QUESTION_KEYS: Q002_ENTERPRISE_RAG_SCALE
QUESTION_TEXT: Amazon Q is an \_\_\_\_\_\_\_ system trained on 17 years of AWS content that provides complete answers with code examples, best practices, and source links.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: enterprise_scale_rag_systems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: f54e86d1-9b8d-4209-98df-8fcd12542591
OPTION_1: enterprise-scale RAG
OPTION_2_ID: 5ac43aca-c75a-4544-a723-c0ba7cd1e3ea
OPTION_2: real-time web crawler
OPTION_3_ID: 1105354d-686d-47d1-9017-c470794f44b7
OPTION_3: rule-based template matching
OPTION_4_ID: 46611489-c410-4e77-b5c9-47641a927254
OPTION_4: distributed database storage
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. The reading material describes Amazon Q as an enterprise-scale RAG system trained on 17 years of AWS content, built on Amazon Bedrock with multiple foundation models—exactly the same RAG architecture taught in the course but at larger scale.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Enterprise-Scale RAG Systems
CONCEPT: enterprise_scale_rag_systems
QUESTION_ID: 7392f6ed-e594-4fa7-a499-6b4cc59a8f11
QUESTION_KEY: Q002_ENTERPRISE_RAG_SCALE_tf_true
BASE_QUESTION_KEYS: Q002_ENTERPRISE_RAG_SCALE
QUESTION_TEXT: Amazon Q solves the problem of lengthy documentation search times by implementing an enterprise-scale RAG system built on Amazon Bedrock.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: enterprise_scale_rag_systems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 93f6d299-80ac-403b-af78-3bf8a02eca47
OPTION_1: True
OPTION_2_ID: 0453fd30-ae83-4e99-bb97-4c5bdd1680f9
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. The reading material states that AWS has over 100,000 pages of documentation where finding exact answers can take 30+ minutes, and Amazon Q solves this by providing complete answers with code examples and best practices using an enterprise-scale RAG system built on Amazon Bedrock with multiple foundation models.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Enterprise-Scale RAG Systems
CONCEPT: enterprise_scale_rag_systems
QUESTION_ID: 363e2071-2660-4efd-9a76-4fcd4776783d
QUESTION_KEY: Q002_ENTERPRISE_RAG_SCALE_tf_false
BASE_QUESTION_KEYS: Q002_ENTERPRISE_RAG_SCALE
QUESTION_TEXT: Amazon Q uses a rule-based system with predefined answer templates to retrieve information from AWS documentation.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: enterprise_scale_rag_systems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: a721f66e-9395-40db-ac44-23460b012374
OPTION_1: True
OPTION_2_ID: 99130e19-3d58-49de-977b-e82602147ba2
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. The reading material explicitly describes Amazon Q as an enterprise-scale RAG system built on Amazon Bedrock using multiple foundation models, not a rule-based system with predefined templates. RAG systems use retrieval and generation from training data, not template matching.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Enterprise-Scale RAG Systems
CONCEPT: enterprise_scale_rag_systems
QUESTION_ID: 0b9c85e3-327e-492f-b6bb-3ac3bb84737c
QUESTION_KEY: Q002_ENTERPRISE_RAG_SCALE_sb_two
BASE_QUESTION_KEYS: Q002_ENTERPRISE_RAG_SCALE
QUESTION_TEXT: Statement I: Amazon Q retrieves answers from documentation, blogs, and support articles using a RAG architecture. Statement II: Amazon Q is built on Amazon Bedrock and uses multiple foundation models.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: enterprise_scale_rag_systems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 7c5f8d87-7900-4724-bd8b-54b9e3fbb493
OPTION_1: Only Statement I
OPTION_2_ID: 355cb9e5-7bee-4e2c-a148-51ff3cf08a3c
OPTION_2: Only Statement II
OPTION_3_ID: 2cebebfd-372b-4d17-8a8c-c3d0aa89cb1f
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: 067ea8f7-4ce3-4b31-9f8b-e3bb0f44eae5
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_3
EXPLANATION: OPTION_3 is correct. Both statements are explicitly supported by the reading material. Statement I is correct because Amazon Q retrieves from docs, blogs, and support articles using RAG. Statement II is correct because Amazon Q is built on Amazon Bedrock and uses multiple foundation models. Both statements together fully describe the enterprise-scale RAG system architecture.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Enterprise-Scale RAG Systems
CONCEPT: enterprise_scale_rag_systems
QUESTION_ID: 6780a26b-49ea-4887-8859-e492c640b669
QUESTION_KEY: Q002_ENTERPRISE_RAG_SCALE_multi
BASE_QUESTION_KEYS: Q002_ENTERPRISE_RAG_SCALE
QUESTION_TEXT: Which of the following are components or characteristics of Amazon Q's enterprise-scale RAG system? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: enterprise_scale_rag_systems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: db641997-14c1-4ad0-8141-a36305ec782b
OPTION_1: Built on Amazon Bedrock
OPTION_2_ID: fb16c393-8aab-4f31-a975-a4164d9ddb20
OPTION_2: Trained on 17 years of AWS content
OPTION_3_ID: 1a647423-c788-4602-8b1e-c807b1051c9d
OPTION_3: Uses multiple foundation models
OPTION_4_ID: 8a55f6bd-8234-4285-a356-d5f396a05b1d
OPTION_4: Operates as a rule-based template system
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_3
EXPLANATION: OPTION_1, OPTION_2, and OPTION_3 are correct. The reading material explicitly states that Amazon Q is built on Amazon Bedrock, trained on 17 years of AWS content, and uses multiple foundation models. OPTION_4 is incorrect because Amazon Q is a RAG system, not a rule-based template system.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Enterprise-Scale RAG Systems
CONCEPT: enterprise_scale_rag_systems
QUESTION_ID: cc56e849-7bc4-4c39-9922-dae52536a315
QUESTION_KEY: Q002_ENTERPRISE_RAG_SCALE_all
BASE_QUESTION_KEYS: Q002_ENTERPRISE_RAG_SCALE
QUESTION_TEXT: Which of the following accurately describes how Amazon Q functions as an enterprise-scale system?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: enterprise_scale_rag_systems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 3aef6e90-8a82-4116-844a-b7fcdcbd647b
OPTION_1: It provides complete answers with code examples and best practices from AWS documentation
OPTION_2_ID: 1affd1d7-1872-4857-bf08-f70536c100fa
OPTION_2: It is built on Amazon Bedrock and uses multiple foundation models for retrieval
OPTION_3_ID: 1318d049-0cbf-444c-8a58-19c3852197a9
OPTION_3: It retrieves information from documentation, blogs, and support articles
OPTION_4_ID: 992fbaf3-45ea-4fb0-88a3-db20a26905d0
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. All three statements are explicitly supported by the reading material. Amazon Q provides complete answers with code examples and best practices; it is built on Amazon Bedrock using multiple foundation models; and it retrieves from docs, blogs, and support articles. Together, these describe the complete enterprise-scale RAG system architecture.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Enterprise-Scale RAG Systems
CONCEPT: enterprise_scale_rag_systems
QUESTION_ID: 59514fa5-44e6-4203-90e6-6b1e45f83b0a
QUESTION_KEY: Q002_ENTERPRISE_RAG_SCALE_none
BASE_QUESTION_KEYS: Q002_ENTERPRISE_RAG_SCALE
QUESTION_TEXT: Which of the following is a method that Amazon Q uses to solve documentation search problems?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: enterprise_scale_rag_systems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: b69a40b4-87b7-428d-8620-a399d4e5a975
OPTION_1: Indexing all AWS pages with a real-time web crawler every minute
OPTION_2_ID: a198e635-3129-40b0-8858-23fcf9532156
OPTION_2: Storing all documentation in plain text format within a distributed database
OPTION_3_ID: 9ddeb389-34b2-45ee-b84d-1b8ca0dae417
OPTION_3: Matching user queries to predefined answer templates using rule-based logic
OPTION_4_ID: af031ddf-ce87-46e8-a7b2-ce1e1c89be83
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. None of the first three options accurately describe how Amazon Q works. The reading material states that Amazon Q is an enterprise-scale RAG system built on Amazon Bedrock using multiple foundation models—not a web crawler, plain text database, or rule-based template system. All three options are incorrect, making "None of the given options" the correct answer.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: RAG Systems in Production
CONCEPT: rag_applications_in_real_world
QUESTION_ID: fd5fc1b1-5bd3-42f0-b4f4-8c65919f3ffa
QUESTION_KEY: Q003_RAG_REAL_WORLD_APPS_v2
BASE_QUESTION_KEYS: Q003_RAG_REAL_WORLD_APPS
QUESTION_TEXT: Amazon Q is described as an enterprise-scale RAG system. What is its primary function?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: identify_rag_production_examples
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 7db60456-a124-4ed2-9f3f-12d28a0526fc
OPTION_1: Providing complete answers from AWS documentation with code examples and source links
OPTION_2_ID: 7cd41b60-7674-48d8-b412-187717f1450a
OPTION_2: Identifying rare diseases by analyzing patient symptoms and medical records
OPTION_3_ID: aa1cc9a9-1058-489e-bfb2-b97695d90c23
OPTION_3: Autonomously browsing websites and filling forms without user intervention
OPTION_4_ID: f7892ba6-d96a-40da-ba48-f97d89c3458a
OPTION_4: Processing customer service requests for food delivery and order cancellations
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. The material explicitly states that Amazon Q solves the problem of AWS's 100,000+ pages of documentation by giving complete answers with code examples, best practices, and source links. It is built on Amazon Bedrock and uses multiple foundation models. OPTION_2 describes LLM pattern recognition, not RAG. OPTION_3 describes agent capabilities. OPTION_4 describes customer service agents.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: RAG Systems in Production
CONCEPT: rag_applications_in_real_world
QUESTION_ID: 479937a5-b7a0-4ce0-b1b3-781090cb2a83
QUESTION_KEY: Q003_RAG_REAL_WORLD_APPS_fill
BASE_QUESTION_KEYS: Q003_RAG_REAL_WORLD_APPS
QUESTION_TEXT: \_\_\_\_\_\_ is an answer engine that uses Vespa.ai for its vector store and serves 22 million users with hybrid retrieval and semantic search.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: identify_rag_production_examples
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 26d07c2f-90b9-4daa-9e2f-9310943bb3dd
OPTION_1: Perplexity
OPTION_2_ID: 03216462-ffa7-4be0-bfbc-0ba3c0dfe52e
OPTION_2: Amazon Rufus
OPTION_3_ID: c6ed3954-9ed0-4801-b8fd-419cfa5664a9
OPTION_3: Amazon Q
OPTION_4_ID: 51551709-6776-4ceb-9d4b-a9c52584a3cc
OPTION_4: Claude Web Search
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. The material explicitly identifies Perplexity as an answer engine using Vespa.ai for its vector store, serving 22 million users and handling 780 million monthly queries using hybrid retrieval and semantic search. The other options are different AI systems not described with these specific characteristics.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: RAG Systems in Production
CONCEPT: rag_applications_in_real_world
QUESTION_ID: 7593791d-bbb1-4c70-af00-4bb3f59ca2ef
QUESTION_KEY: Q003_RAG_REAL_WORLD_APPS_tf_true
BASE_QUESTION_KEYS: Q003_RAG_REAL_WORLD_APPS
QUESTION_TEXT: Amazon Rufus is a real-world RAG application that uses a product catalog and reviews as its knowledge source.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: identify_rag_production_examples
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: e9e493c9-a147-4435-b418-dd0889ebad51
OPTION_1: True
OPTION_2_ID: 9d01b6bd-2478-4659-81d8-1166a0604365
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. The material describes Amazon Rufus as a shopping assistant trained on the product catalog and reviews, which is a real-world RAG application. It processes data using over 80,000 Trainium/Inferentia chips.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: RAG Systems in Production
CONCEPT: rag_applications_in_real_world
QUESTION_ID: e0bf35b0-c91f-46d2-b4d3-7b66ad4a1c3e
QUESTION_KEY: Q003_RAG_REAL_WORLD_APPS_tf_false
BASE_QUESTION_KEYS: Q003_RAG_REAL_WORLD_APPS
QUESTION_TEXT: ChatGPT's ability to identify rare diseases from symptom descriptions is an example of a RAG system.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: identify_rag_production_examples
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 96bae967-40c3-44bd-9604-66eca00299d2
OPTION_1: True
OPTION_2_ID: 7b357055-cb5e-42e0-8f39-77d935c77b02
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. The material explicitly states that ChatGPT's disease identification relies on LLM pattern recognition from training data, not RAG. The reading material distinguishes this as a different concept from RAG systems.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: RAG Systems in Production
CONCEPT: rag_applications_in_real_world
QUESTION_ID: 0133a7be-3d90-4da1-8805-bf434eeb510e
QUESTION_KEY: Q003_RAG_REAL_WORLD_APPS_sb_two
BASE_QUESTION_KEYS: Q003_RAG_REAL_WORLD_APPS
QUESTION_TEXT: Statement I: Perplexity handles 780 million monthly queries using hybrid retrieval and semantic search. Statement II: Amazon Q reduces documentation lookup time from 30+ minutes to instant answers with code examples.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: identify_rag_production_examples
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 09a81c74-8236-40c9-87fe-bd9aef66a243
OPTION_1: Only Statement I
OPTION_2_ID: a3a7ed22-cc9d-4a7b-ab9c-438775fd2548
OPTION_2: Only Statement II
OPTION_3_ID: cf8aaadd-822a-454d-8a92-bd13c31944e5
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: c141b7ff-0ab3-4086-8666-8df5bc1fd956
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_3
EXPLANATION: OPTION_3 is correct. Both statements are supported by the material. Statement I is explicitly stated: Perplexity handles 780 million monthly queries using hybrid retrieval and semantic search. Statement II is also explicitly stated: Amazon Q solves the problem of AWS's 100,000+ pages of documentation (which takes 30+ minutes to search) by giving complete answers with code examples and best practices.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: RAG Systems in Production
CONCEPT: rag_applications_in_real_world
QUESTION_ID: fea43136-b27a-4add-b8d5-58f827bff845
QUESTION_KEY: Q003_RAG_REAL_WORLD_APPS_multi
BASE_QUESTION_KEYS: Q003_RAG_REAL_WORLD_APPS
QUESTION_TEXT: Which of the following are real-world applications of RAG systems mentioned in the material?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: identify_rag_production_examples
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: db87619a-5023-4618-a593-6d28a4463777
OPTION_1: Amazon Rufus, a shopping assistant trained on product catalogs and reviews
OPTION_2_ID: e39103c7-2a1a-4c51-aebc-2a951808c160
OPTION_2: Perplexity, an answer engine using Vespa.ai for hybrid retrieval and semantic search
OPTION_3_ID: 651c3925-2187-4724-bb7f-217bf560e6d2
OPTION_3: Amazon Q, an enterprise system providing answers from AWS documentation with code examples
OPTION_4_ID: e1f1d8e5-708c-4d77-961c-8297509e1e2d
OPTION_4: ChatGPT's disease identification from symptom descriptions
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_3
EXPLANATION: OPTION_1, OPTION_2, and OPTION_3 are correct. All three are explicitly described as RAG applications in the material. Amazon Rufus is a shopping assistant trained on product catalogs and reviews. Perplexity is an answer engine using Vespa.ai. Amazon Q is an enterprise-scale RAG system built on Amazon Bedrock. OPTION_4 is incorrect because ChatGPT's disease identification is described as LLM pattern recognition, not RAG.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: RAG Systems in Production
CONCEPT: rag_applications_in_real_world
QUESTION_ID: d2ccd02e-b394-40e6-a4ce-2359e370cbb7
QUESTION_KEY: Q003_RAG_REAL_WORLD_APPS_all
BASE_QUESTION_KEYS: Q003_RAG_REAL_WORLD_APPS
QUESTION_TEXT: Which of the following are correctly described in the material as real-world RAG applications?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: identify_rag_production_examples
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: b556b028-1922-4f57-b3b4-7bedf685d9d1
OPTION_1: Amazon Rufus uses product catalogs and reviews as its knowledge source
OPTION_2_ID: 6da342d9-e85c-40e6-87a4-b038e2d72360
OPTION_2: Perplexity serves 22 million users with 780 million monthly queries
OPTION_3_ID: 2af3dade-850c-42f5-88b0-9eac3e496c7a
OPTION_3: Amazon Q retrieves from documentation, blogs, and support articles
OPTION_4_ID: 29105411-b3e0-40c6-9182-d02f73af4561
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. All three statements are explicitly supported by the material. OPTION_1 is correct: Amazon Rufus is trained on product catalogs and reviews. OPTION_2 is correct: Perplexity serves 22 million users and handles 780 million monthly queries. OPTION_3 is correct: Amazon Q retrieves from docs, blogs, and support articles. Therefore, all of the given options are accurate descriptions of real-world RAG applications.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: RAG Systems in Production
CONCEPT: rag_applications_in_real_world
QUESTION_ID: ca6dbf57-9825-410f-aea0-2c4c002f0b31
QUESTION_KEY: Q003_RAG_REAL_WORLD_APPS_none
BASE_QUESTION_KEYS: Q003_RAG_REAL_WORLD_APPS
QUESTION_TEXT: Which of the following is described in the material as a RAG system?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: identify_rag_production_examples
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 0a7036ed-9fa4-4a72-9d1b-c4def86ce79e
OPTION_1: Zomato's agent system for handling order issues and refunds
OPTION_2_ID: ead6ca5a-07c0-447e-87cf-0815ada2c734
OPTION_2: Claude Web Search calling a web_search() tool to return results
OPTION_3_ID: 6bff09ea-83b8-4229-89b1-fcc87b4f53d4
OPTION_3: ChatGPT identifying rare diseases through pattern recognition
OPTION_4_ID: 40e2ab3f-c17e-4967-9d88-d18ba7a7561d
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. None of the given options describe RAG systems. OPTION_1 describes an agent system for customer service. OPTION_2 describes tool calling, not RAG. OPTION_3 describes LLM pattern recognition, not RAG. The material explicitly distinguishes these as different AI concepts from RAG systems.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Tool Calling for External Data Access
CONCEPT: tool_calling_for_external_data
QUESTION_ID: c5007a34-8531-44e1-babf-0992f9cefd7b
QUESTION_KEY: Q004_TOOL_CALLING_EXTERNAL_v2
BASE_QUESTION_KEYS: Q004_TOOL_CALLING_EXTERNAL
QUESTION_TEXT: When Google Gemini is asked about current stock prices, how does it retrieve real-time financial data to display to the user?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: tool_calling_for_external_data
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: dcf4f63d-be10-47b9-bcc7-522da986d198
OPTION_1: By calling the Google Finance API through tool calling
OPTION_2_ID: fbd9f864-0cd9-430d-9adc-b64af983932b
OPTION_2: By relying solely on historical stock data in its training set
OPTION_3_ID: 3c7a1260-b8b4-4795-90f3-97ce2ee4621f
OPTION_3: By generating predictions based on pattern recognition alone
OPTION_4_ID: 6f73bdea-c04b-49b6-badc-46e8906a3e3a
OPTION_4: By connecting directly to stock exchange servers without intermediaries
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Gemini uses tool calling to invoke the Google Finance API, which retrieves real-time stock price data—this is the tool calling mechanism that enables LLMs to access current external information beyond their training data.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Tool Calling for External Data Access
CONCEPT: tool_calling_for_external_data
QUESTION_ID: 2f121dc1-9d56-4f34-865b-92137f12e53f
QUESTION_KEY: Q004_TOOL_CALLING_EXTERNAL_fill
BASE_QUESTION_KEYS: Q004_TOOL_CALLING_EXTERNAL
QUESTION_TEXT: When ChatGPT is asked for news, it uses \_\_\_\_\_\_\_ to fetch the latest articles from the web and return them with citations.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: tool_calling_for_external_data
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 519fb4a5-7b9e-4174-9743-046fb0125c95
OPTION_1: tool calling via browse_web() function
OPTION_2_ID: 743fdc28-334f-45bb-9fc9-87561e0e1e9a
OPTION_2: pre-trained knowledge of all recent events
OPTION_3_ID: 9521305c-5bd2-40ff-86f2-5ea53835e5d8
OPTION_3: autonomous decision-making without external access
OPTION_4_ID: 694a8f90-0781-4284-b057-59ef750be9e9
OPTION_4: direct satellite imagery analysis systems
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. ChatGPT uses tool calling via the browse_web() function to retrieve current news articles—this mechanism allows the LLM to access real-time external data beyond its training data.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Tool Calling for External Data Access
CONCEPT: tool_calling_for_external_data
QUESTION_ID: 1e9b427f-6962-45ba-b041-0587e2015c32
QUESTION_KEY: Q004_TOOL_CALLING_EXTERNAL_tf_true
BASE_QUESTION_KEYS: Q004_TOOL_CALLING_EXTERNAL
QUESTION_TEXT: Tool calling enables AI assistants like Claude and ChatGPT to invoke external functions and retrieve real-time data that is not available in their training data.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: tool_calling_for_external_data
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 6fd5c57f-e59f-4075-a480-dd46e9c73718
OPTION_1: True
OPTION_2_ID: 480ce109-5ec1-4cca-ba56-51bfd9b31354
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. The material explicitly describes tool calling as the mechanism that enables Claude to invoke web_search() and ChatGPT to invoke browse_web() to retrieve real-time external data with citations.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Tool Calling for External Data Access
CONCEPT: tool_calling_for_external_data
QUESTION_ID: c8e3d6ce-4c98-4c4f-b986-d14a23bb274a
QUESTION_KEY: Q004_TOOL_CALLING_EXTERNAL_tf_false
BASE_QUESTION_KEYS: Q004_TOOL_CALLING_EXTERNAL
QUESTION_TEXT: AI assistants access real-time information like weather and stock prices solely from their pre-trained knowledge without using any external tools or functions.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: tool_calling_for_external_data
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 84d376ac-d35b-4a7a-9efc-cbb3b267b273
OPTION_1: True
OPTION_2_ID: d3a575d9-29da-4f32-8fe4-58cef9e2d9be
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. The material demonstrates that Claude, ChatGPT, and Gemini use tool calling to invoke external functions (web_search(), browse_web(), Google Finance API) to retrieve real-time data—they do not rely solely on pre-trained knowledge.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Tool Calling for External Data Access
CONCEPT: tool_calling_for_external_data
QUESTION_ID: 5cf51548-78f8-41b6-97d5-3a464f9d12ee
QUESTION_KEY: Q004_TOOL_CALLING_EXTERNAL_sb_two
BASE_QUESTION_KEYS: Q004_TOOL_CALLING_EXTERNAL
QUESTION_TEXT: Statement I: Tool calling allows LLMs to invoke external functions and retrieve real-time data beyond their training data. Statement II: Claude uses tool calling to invoke web_search() when asked "What's the weather today?" and returns results with citations.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: tool_calling_for_external_data
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: ddce63a5-17ad-44a4-9d32-57006a313f6b
OPTION_1: Only Statement I
OPTION_2_ID: 94a275a6-7109-4cbe-a8f0-70d88769102b
OPTION_2: Only Statement II
OPTION_3_ID: 5642de6a-3caf-4e2a-b86e-a9aa196d6bac
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: 7fa9be81-2d5a-4cf1-a3d2-13edd51d0cc5
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_3
EXPLANATION: OPTION_3 is correct. Both statements are supported by the material. Statement I correctly describes tool calling as the mechanism for accessing external real-time data. Statement II is explicitly confirmed in the reading material as an example of Claude's tool calling implementation.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Tool Calling for External Data Access
CONCEPT: tool_calling_for_external_data
QUESTION_ID: 0bb2319f-87e7-4c7d-aa15-63fb40199d7e
QUESTION_KEY: Q004_TOOL_CALLING_EXTERNAL_multi
BASE_QUESTION_KEYS: Q004_TOOL_CALLING_EXTERNAL
QUESTION_TEXT: Which of the following are examples of AI assistants using tool calling to access external data? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: tool_calling_for_external_data
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 22fa8649-8ac7-46b2-85e5-c5c301b01d01
OPTION_1: Claude invoking web_search() to retrieve weather information with citations
OPTION_2_ID: 38a5bd9a-6327-4054-8c55-5aff7920e12f
OPTION_2: Google Gemini calling the Google Finance API for real-time stock prices
OPTION_3_ID: ceeecbd4-720a-4e5a-9ccb-52d659ee6fb0
OPTION_3: ChatGPT calling browse_web() to fetch the latest news articles
OPTION_4_ID: b4fb1002-a963-4882-89b0-4592a234951b
OPTION_4: AI systems generating weather predictions from pre-trained patterns only
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_3
EXPLANATION: OPTION_1, OPTION_2, and OPTION_3 are correct. All three are explicitly described in the material as examples of tool calling. OPTION_4 is incorrect because it describes relying solely on pre-trained knowledge without using external tools, which is not how these AI systems access real-time data.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Tool Calling for External Data Access
CONCEPT: tool_calling_for_external_data
QUESTION_ID: 05788b40-6b87-47bb-86ff-3e877cf30841
QUESTION_KEY: Q004_TOOL_CALLING_EXTERNAL_all
BASE_QUESTION_KEYS: Q004_TOOL_CALLING_EXTERNAL
QUESTION_TEXT: Which of the following correctly describes how AI assistants access real-time external data?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: tool_calling_for_external_data
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: a226f3d3-6c7d-4aa8-9257-51d8417324e2
OPTION_1: Claude uses tool calling to invoke web_search() for weather queries
OPTION_2_ID: 5c65029c-7840-4add-b5bc-4213abe39296
OPTION_2: ChatGPT uses tool calling to invoke browse_web() for news queries
OPTION_3_ID: c6117ee5-9882-4598-a7bc-32978402cd1b
OPTION_3: Gemini uses tool calling to invoke Google Finance API for stock prices
OPTION_4_ID: 5a0a5e6b-811b-467b-99c1-cf1761c163f9
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. All three preceding options are explicitly supported by the material as examples of tool calling mechanisms that enable AI assistants to retrieve real-time external data with citations.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: Tool Calling for External Data Access
CONCEPT: tool_calling_for_external_data
QUESTION_ID: adfad45f-03b8-4e1f-9647-f533bfe284a7
QUESTION_KEY: Q004_TOOL_CALLING_EXTERNAL_none
BASE_QUESTION_KEYS: Q004_TOOL_CALLING_EXTERNAL
QUESTION_TEXT: Which of the following is a mechanism that AI assistants use to access real-time external data?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: tool_calling_for_external_data
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 0fffb0d8-84b3-40d1-a0e2-f80f75ba30e0
OPTION_1: Satellite imagery processing without external function calls
OPTION_2_ID: 2194bdee-e2bc-4c9c-a6d8-e288a9e736db
OPTION_2: Autonomous weather prediction from historical patterns alone
OPTION_3_ID: f1d215a1-5660-481d-942f-156c6d5f840e
OPTION_3: Direct connection to user devices without intermediary APIs
OPTION_4_ID: 032ef9a2-7f98-411d-a17d-4c6bafe33611
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. None of the preceding options describe actual mechanisms for accessing real-time external data. The correct mechanism is tool calling, which invokes external functions like web_search(), browse_web(), or APIs—none of which are represented in options 1-3.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Agents and Autonomous Decision-Making
CONCEPT: ai_agents_autonomous_decision_making
QUESTION_ID: 9daf4a21-a3cc-42d3-a071-ff27013c4727
QUESTION_KEY: Q005_AGENTS_AUTONOMOUS_DECISION_v2
BASE_QUESTION_KEYS: Q005_AGENTS_AUTONOMOUS_DECISION
QUESTION_TEXT: Which of the following best describes how ChatGPT agents are able to autonomously perform tasks like browsing websites, filling forms, and booking reservations?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_agents_autonomous_decision_making
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: d2585399-4e24-4c2a-8af5-70b4639f0016
OPTION_1: They combine an LLM with tools and autonomous decision-making capabilities
OPTION_2_ID: 921357be-e272-4ff3-8082-d0d410e2b0e6
OPTION_2: They rely entirely on pre-written scripts that execute without AI involvement
OPTION_3_ID: a1007559-9d4c-4233-8f7d-3c92160dd8fa
OPTION_3: They require human operators to manually control each action in real-time
OPTION_4_ID: 039974e5-c8ee-49f9-982b-5c8dda68a204
OPTION_4: They use only pattern matching from historical user data without reasoning
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because agents are defined as the combination of LLM + Tools + Autonomous Decision Making, enabling them to independently browse, fill forms, and make reservations without human intervention or pre-programmed workflows.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Agents and Autonomous Decision-Making
CONCEPT: ai_agents_autonomous_decision_making
QUESTION_ID: e77e0af1-3bd2-4302-8931-d1ad7dfbe009
QUESTION_KEY: Q005_AGENTS_AUTONOMOUS_DECISION_fill
BASE_QUESTION_KEYS: Q005_AGENTS_AUTONOMOUS_DECISION
QUESTION_TEXT: The architecture that powers ChatGPT agents combines an LLM, tools, and \_\_\_\_\_\_\_ to enable autonomous task execution like ordering food and booking reservations.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_agents_autonomous_decision_making
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: c13013bf-8d3c-4c66-8fb2-402d76b7d4d5
OPTION_1: Autonomous Decision Making
OPTION_2_ID: 54f90280-138b-4344-90cc-675f314d1003
OPTION_2: Real-time human supervision
OPTION_3_ID: 4725e28f-9575-4fdd-b4f3-b7d564ba46a3
OPTION_3: Hardcoded rule systems
OPTION_4_ID: e5f56580-e679-40ab-854b-8873a943dc65
OPTION_4: Pre-recorded user instructions
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. The blank should be filled with "Autonomous Decision Making" because agents are defined as LLM + Tools + Autonomous Decision Making, which allows them to make independent choices and execute tasks without human control.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Agents and Autonomous Decision-Making
CONCEPT: ai_agents_autonomous_decision_making
QUESTION_ID: 26832d40-214d-401d-b39d-b560022dcc24
QUESTION_KEY: Q005_AGENTS_AUTONOMOUS_DECISION_tf_true
BASE_QUESTION_KEYS: Q005_AGENTS_AUTONOMOUS_DECISION
QUESTION_TEXT: ChatGPT agents can autonomously browse websites, fill forms, book reservations, and order food because they combine LLM capabilities with tools and autonomous decision-making.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_agents_autonomous_decision_making
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 8fee39df-2255-442b-a722-fc28540ddfcd
OPTION_1: True
OPTION_2_ID: 4d34f71d-19bd-45bd-b036-ef7d2af6ee24
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. The statement is true according to the material, which explicitly defines agents as LLM + Tools + Autonomous Decision Making and describes how this architecture enables them to perform autonomous actions like browsing, filling forms, and making reservations.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Agents and Autonomous Decision-Making
CONCEPT: ai_agents_autonomous_decision_making
QUESTION_ID: aebd46df-9a83-4ca4-9d58-16d83290504a
QUESTION_KEY: Q005_AGENTS_AUTONOMOUS_DECISION_tf_false
BASE_QUESTION_KEYS: Q005_AGENTS_AUTONOMOUS_DECISION
QUESTION_TEXT: ChatGPT agents rely on hardcoded instructions and real-time human operators to control each action when browsing websites, filling forms, and ordering food.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_agents_autonomous_decision_making
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 5640ce4c-d6e8-492b-8460-31f8d9aabba1
OPTION_1: True
OPTION_2_ID: 6c7b85bf-c127-400a-8bb3-e99cb69abfae
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. The statement is false because agents are defined as LLM + Tools + Autonomous Decision Making, which enables them to operate independently without hardcoded instructions or human operators controlling each action.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Agents and Autonomous Decision-Making
CONCEPT: ai_agents_autonomous_decision_making
QUESTION_ID: bc44f17f-9e87-40db-99be-a07aa83a2ff4
QUESTION_KEY: Q005_AGENTS_AUTONOMOUS_DECISION_sb_two
BASE_QUESTION_KEYS: Q005_AGENTS_AUTONOMOUS_DECISION
QUESTION_TEXT: Statement I: Agents require real-time human operators to control each action they perform. Statement II: Agents are built on the architecture of LLM + Tools + Autonomous Decision Making.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_agents_autonomous_decision_making
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: dab2cab6-f59d-46bb-b321-04d2428380a4
OPTION_1: Only Statement I is correct
OPTION_2_ID: 2c0439d4-3e5f-46c1-bd78-d719d9345a39
OPTION_2: Only Statement II is correct
OPTION_3_ID: f30602ad-7ed7-47e5-94ac-5d6de2d024c9
OPTION_3: Both Statement I and Statement II are correct
OPTION_4_ID: e6e9406f-d08f-40b8-9089-d520b49559bb
OPTION_4: Neither Statement I nor Statement II is correct
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. Statement II is true because the material explicitly defines agents as LLM + Tools + Autonomous Decision Making. Statement I is false because agents operate autonomously without requiring human operators to control each action.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Agents and Autonomous Decision-Making
CONCEPT: ai_agents_autonomous_decision_making
QUESTION_ID: d235a8a7-bd84-4190-a0b6-172cb8657625
QUESTION_KEY: Q005_AGENTS_AUTONOMOUS_DECISION_multi
BASE_QUESTION_KEYS: Q005_AGENTS_AUTONOMOUS_DECISION
QUESTION_TEXT: Which of the following are components of the agent architecture that enable autonomous task execution? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_agents_autonomous_decision_making
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 03d4aa34-3baa-455f-8240-8055f3f01956
OPTION_1: Large Language Model (LLM)
OPTION_2_ID: bd9c3659-c5f0-44d0-b833-f5280fcbd0f0
OPTION_2: Tools for task execution
OPTION_3_ID: a73dac7a-ad2f-4367-9455-9bc43b775b8f
OPTION_3: Autonomous Decision Making capability
OPTION_4_ID: 91ae0a31-5a84-41a1-bd28-b2fcf865d2f0
OPTION_4: Real-time human supervision
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_3
EXPLANATION: OPTIONS 1, 2, and 3 are correct. The material defines agents as the combination of LLM + Tools + Autonomous Decision Making. OPTION_4 is incorrect because agents operate autonomously without requiring human supervision.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Agents and Autonomous Decision-Making
CONCEPT: ai_agents_autonomous_decision_making
QUESTION_ID: d75bd205-897b-495f-9111-34368d0862c4
QUESTION_KEY: Q005_AGENTS_AUTONOMOUS_DECISION_all
BASE_QUESTION_KEYS: Q005_AGENTS_AUTONOMOUS_DECISION
QUESTION_TEXT: Which of the following accurately describes aspects of how AI agents function in real-world applications?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_agents_autonomous_decision_making
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: de185ddb-894d-4432-9a53-7e5929862ae7
OPTION_1: Agents can browse websites and fill forms autonomously
OPTION_2_ID: bdef47c1-9390-4825-a71f-eb3ce9c49ddd
OPTION_2: Agents combine LLM capabilities with tools and autonomous decision-making
OPTION_3_ID: 6bafc4df-0e74-4563-ae77-5b0698b27af4
OPTION_3: Agents like those used by Zomato handle order issues and achieve faster responses
OPTION_4_ID: 87cfa461-0fcf-4e8c-80ca-4449b3e824ef
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. All three statements are supported by the material. OPTION_1 is true as agents can perform these tasks autonomously. OPTION_2 is true as it defines the agent architecture. OPTION_3 is true as the material mentions Zomato's agent achieving 2x customer satisfaction and 75% faster responses.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Agents and Autonomous Decision-Making
CONCEPT: ai_agents_autonomous_decision_making
QUESTION_ID: 84f8c6be-c70c-4cb5-9e4a-9ec0e00939b6
QUESTION_KEY: Q005_AGENTS_AUTONOMOUS_DECISION_none
BASE_QUESTION_KEYS: Q005_AGENTS_AUTONOMOUS_DECISION
QUESTION_TEXT: Which of the following correctly describes the core architecture of ChatGPT agents?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_agents_autonomous_decision_making
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: e17c2297-310b-4e20-94be-08ebd1a28fdd
OPTION_1: Agents use only hardcoded rules without any AI involvement
OPTION_2_ID: 5fef0546-f22b-43c7-bf5f-e855bc9b0d1f
OPTION_2: Agents require human operators to manually control every action
OPTION_3_ID: 0430c779-3ef4-42ed-b47f-89f02e0ba887
OPTION_3: Agents execute pre-programmed workflows that cannot adapt to new situations
OPTION_4_ID: 6b301116-3e38-44fc-9f70-d1f3fa58310d
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. All three options are incorrect descriptions of agent architecture. The material states that agents are LLM + Tools + Autonomous Decision Making, which contradicts all three distractors that describe rigid, non-adaptive, or human-dependent systems.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Solving Real-World Problems
CONCEPT: ai_solving_real_world_problems
QUESTION_ID: 2f5660ac-9e5f-4f78-8516-3fe52496e678
QUESTION_KEY: Q006_AI_REAL_WORLD_PROBLEMS_v2
BASE_QUESTION_KEYS: Q006_AI_REAL_WORLD_PROBLEMS
QUESTION_TEXT: Which example best illustrates AI delivering measurable business value in a production environment?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_solving_real_world_problems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 3e460186-918f-418d-811f-30b0904a43fe
OPTION_1: Swiggy's multi-agent system processing millions of daily queries for order tracking and complaints
OPTION_2_ID: f79ea223-de04-4f78-8d0c-66a02a1b4246
OPTION_2: ChatGPT suggesting tethered cord syndrome in one patient case without clinical validation
OPTION_3_ID: b58b4a8f-2f84-438b-a52e-381a5aa4df50
OPTION_3: An AI model trained on restaurant data but never deployed to real customers
OPTION_4_ID: c0c369b8-8cce-4c38-b6e8-fd7ddad7b4a1
OPTION_4: A theoretical system designed to optimize delivery logistics but still in development phase
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 demonstrates AI solving real-world problems with measurable impact—Swiggy's multi-agent system actively processes millions of daily queries in production, showing concrete business value. The other options lack either deployment, scale, or measurable business outcomes.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Solving Real-World Problems
CONCEPT: ai_solving_real_world_problems
QUESTION_ID: cf7fce8e-118f-4693-bf7b-3ffb73b83c0a
QUESTION_KEY: Q006_AI_REAL_WORLD_PROBLEMS_fill
BASE_QUESTION_KEYS: Q006_AI_REAL_WORLD_PROBLEMS
QUESTION_TEXT: Perplexity serves \_\_\_\_\_\_ million users and handles 780 million monthly queries using hybrid retrieval and semantic search, demonstrating RAG at real-world scale
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_solving_real_world_problems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 97e9d0e0-fb3b-4001-9796-d62b2b06fe6a
OPTION_1: 22
OPTION_2_ID: d604d63c-58c4-4b5a-9ab8-40a70ead8474
OPTION_2: 17
OPTION_3_ID: 72cbe628-8ed6-488f-85c2-e35fdc223ebd
OPTION_3: 80,000
OPTION_4_ID: cee9943d-b384-42e7-897c-68a92acd5b9b
OPTION_4: 1000
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct—the reading material explicitly states that Perplexity serves 22 million users. The other numbers refer to different metrics: 17 is AWS years of content, 80,000 is Rufus chips, and 1000 is Zomato messages per minute.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Solving Real-World Problems
CONCEPT: ai_solving_real_world_problems
QUESTION_ID: 4e3f38f2-7e61-4097-b297-07650e1d5ba9
QUESTION_KEY: Q006_AI_REAL_WORLD_PROBLEMS_tf_true
BASE_QUESTION_KEYS: Q006_AI_REAL_WORLD_PROBLEMS
QUESTION_TEXT: Amazon Q is an enterprise-scale RAG system built on Amazon Bedrock that retrieves answers from AWS documentation, blogs, and support articles
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_solving_real_world_problems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: e787a7a6-d7cf-4afa-aa10-3812357ca46f
OPTION_1: True
OPTION_2_ID: 6374ef37-e12d-4137-a62d-df504f945a25
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct—the reading material confirms that Amazon Q is an enterprise-scale RAG system built on Amazon Bedrock that retrieves from docs, blogs, and support articles to answer questions about AWS's 100,000+ pages of documentation.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Solving Real-World Problems
CONCEPT: ai_solving_real_world_problems
QUESTION_ID: 03bee251-223e-47e6-82f7-690a44273ad8
QUESTION_KEY: Q006_AI_REAL_WORLD_PROBLEMS_tf_false
BASE_QUESTION_KEYS: Q006_AI_REAL_WORLD_PROBLEMS
QUESTION_TEXT: ChatGPT's diagnosis of tethered cord syndrome in Alex's case was immediately confirmed by all 17 doctors who had previously examined him
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_solving_real_world_problems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: b2bf2892-ab7c-4ac4-9a4f-cbcf601da5e4
OPTION_1: True
OPTION_2_ID: 4d9375ab-3f82-4e51-b318-53f82a82a310
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct—the reading material states that 17 doctors could not figure out Alex's condition over 3 years. It was a neurosurgeon (not the previous doctors) who confirmed ChatGPT's suggestion of tethered cord syndrome after the mother consulted the AI.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Solving Real-World Problems
CONCEPT: ai_solving_real_world_problems
QUESTION_ID: 07029f73-f8fc-44cb-b4a4-97ef35a15e0b
QUESTION_KEY: Q006_AI_REAL_WORLD_PROBLEMS_sb_two
BASE_QUESTION_KEYS: Q006_AI_REAL_WORLD_PROBLEMS
QUESTION_TEXT: Statement I: Tool calling allows AI systems like Claude and Gemini to autonomously fetch real-time data by calling external APIs and functions. Statement II: Agents can browse websites, fill forms, book reservations, and order food autonomously using LLM decision-making combined with tools
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_solving_real_world_problems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 4d38284e-db2f-4cca-8783-3ce5b8b1d6e7
OPTION_1: Only Statement I
OPTION_2_ID: 7318695b-56ae-45cc-bbc3-7f1a6b0ef020
OPTION_2: Only Statement II
OPTION_3_ID: 9073dde6-4b2d-4080-a008-71c6465102d4
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: b6176491-6217-4464-990b-f62cd3509c82
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_3
EXPLANATION: OPTION_3 is correct—both statements are supported by the reading material. Statement I is demonstrated by Claude Web Search, Google Gemini calling Finance API, and ChatGPT calling browse_web(). Statement II is explicitly defined in the material as what agents do: LLM + Tools + Autonomous Decision Making.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Solving Real-World Problems
CONCEPT: ai_solving_real_world_problems
QUESTION_ID: d49f3b08-d74a-4eef-8e31-8bde180e7d70
QUESTION_KEY: Q006_AI_REAL_WORLD_PROBLEMS_multi
BASE_QUESTION_KEYS: Q006_AI_REAL_WORLD_PROBLEMS
QUESTION_TEXT: Which of the following represent real-world AI applications with measurable business impact? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_solving_real_world_problems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: ae531e82-cb09-4a44-872e-59d73273482a
OPTION_1: Zomato agent achieving 2x customer satisfaction and 75% faster responses
OPTION_2_ID: e618d971-1f6a-438c-b52c-1d7fa02b321a
OPTION_2: Amazon Rufus shopping assistant using over 80,000 Trainium/Inferentia chips
OPTION_3_ID: 5ecafb28-fdd9-4cb0-a2f5-4f4634fd6901
OPTION_3: Perplexity serving 22 million users with 780 million monthly queries
OPTION_4_ID: 4e8b5684-6d3a-4d29-a698-d5285b5d3022
OPTION_4: A prototype AI system still undergoing internal testing
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_3
EXPLANATION: OPTION_1, OPTION_2, and OPTION_3 are correct—all are deployed, production-scale AI systems with measurable impact. Zomato shows customer satisfaction metrics, Rufus demonstrates infrastructure scale, and Perplexity shows user and query volume. OPTION_4 is incorrect because a prototype in testing lacks production deployment and measurable business impact.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Solving Real-World Problems
CONCEPT: ai_solving_real_world_problems
QUESTION_ID: 4488bf09-8a05-4e4c-b8ff-82ebb725e3ad
QUESTION_KEY: Q006_AI_REAL_WORLD_PROBLEMS_all
BASE_QUESTION_KEYS: Q006_AI_REAL_WORLD_PROBLEMS
QUESTION_TEXT: Which of the following are examples of AI solving real-world problems in production environments?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_solving_real_world_problems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 679ace8e-8f75-43c6-b8a8-a01ddd78565a
OPTION_1: Amazon Q providing answers from 100,000+ AWS documentation pages with source links
OPTION_2_ID: b4c9ad77-1bef-420c-a107-253948cd69d9
OPTION_2: Zomato's agent handling order issues and achieving 2x customer satisfaction
OPTION_3_ID: b861d868-7636-40fe-bd53-e1d9824c741a
OPTION_3: Perplexity serving 22 million users with hybrid retrieval and semantic search
OPTION_4_ID: 3b11d80b-e3f2-4945-b1a0-3245b6b45602
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct—all three options represent deployed, production-scale AI systems delivering measurable business value. Amazon Q solves documentation search at enterprise scale, Zomato demonstrates customer satisfaction improvements, and Perplexity shows massive user adoption and query volume.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: AI In The Real World
SUB_TOPIC: AI Solving Real-World Problems
CONCEPT: ai_solving_real_world_problems
QUESTION_ID: d1dfc9d6-ba68-4dd7-934c-16959beb1366
QUESTION_KEY: Q006_AI_REAL_WORLD_PROBLEMS_none
BASE_QUESTION_KEYS: Q006_AI_REAL_WORLD_PROBLEMS
QUESTION_TEXT: Which of the following represents a real-world AI application with measurable business impact?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: ai_solving_real_world_problems
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 42f742b7-3f50-46d1-a1e1-cbd4ae9d3e99
OPTION_1: An AI system that exists only in academic research papers
OPTION_2_ID: d4d4d068-0746-4b61-af92-44d972cbcc68
OPTION_2: A theoretical model designed but never implemented in production
OPTION_3_ID: 72671a80-a41e-49cb-89bc-c2471d615feb
OPTION_3: A prototype tested internally but not deployed to real users
OPTION_4_ID: 0fe84a71-3756-46c7-97e2-88a628dc74f3
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct—none of the other options represent real-world AI applications with measurable business impact. All three describe systems that lack production deployment, user scale, or quantifiable business outcomes. Real-world impact requires active deployment with measurable metrics, as demonstrated by Zomato, Amazon Q, and Perplexity in the reading material.
BLOOM_LEVEL: UNDERSTAND
-END-
