TOPIC: Introduction to RAG Evaluation
SUB_TOPIC: RAG Evaluation Fundamentals
CONCEPT: understanding_rag_evaluation_need
QUESTION_ID: e231dc56-e3f8-4cf3-83c2-5becbbfcee7b
QUESTION_KEY: q01_v2
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Why is systematic evaluation of a RAG system critical for a Personal Finance AI Advisor?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understanding_rag_evaluation_need
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: e84001f6-bd30-4db7-b610-eee571b84685
OPTION_1: To measure how quickly the system responds to user queries
OPTION_2_ID: 90863132-8e4f-415d-b3a6-24bee3185b28
OPTION_2: Because incorrect financial advice can result in real money loss and users need reliable information
OPTION_3_ID: 80c3751c-2ba0-4036-9da5-000958225c4e
OPTION_3: To ensure the system uses the latest machine learning algorithms
OPTION_4_ID: b985f7d5-a117-44b3-82c6-da4214b085de
OPTION_4: To reduce the cost of running the application in production
CORRECT_OPTION: OPTION_2
EXPLANATION: The material emphasizes that when a financial advisor gives wrong information (like an incorrect GST rate or a non-existent tax scheme), it causes real financial harm to users, making systematic evaluation essential.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Introduction to RAG Evaluation
SUB_TOPIC: RAG Evaluation Frameworks
CONCEPT: distinguishing_llm_vs_rag_evaluation
QUESTION_ID: 80eb7b76-50c6-4407-b152-3fd16b6234e1
QUESTION_KEY: q02_fill
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: RAG systems require their own evaluation approach because there are two things to check: did the `retriever` find the right documents, and did the `LLM` use them correctly?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_rag_evaluation_components
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 57cdbc6f-d25f-4475-b526-eb696c825b00
OPTION_1: True — the retriever and LLM are the two core components evaluated in RAG systems
OPTION_2_ID: 88cac607-961a-482c-aedc-33e0f67423a6
OPTION_2: False — RAG evaluation only checks if the LLM generates correct answers
OPTION_3_ID: f6753c65-f3fb-4324-971d-6543f72a7067
OPTION_3: False — RAG evaluation only checks if documents are retrieved, not how they are used
OPTION_4_ID: 4a4d054e-f115-4444-9d99-56f0af4a613e
OPTION_4: False — RAG systems do not require separate evaluation from standard LLM evaluation
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the material explicitly states that RAG evaluation must check both retriever performance (finding the right documents) and LLM generation performance (using them correctly), distinguishing RAG evaluation from general LLM evaluation.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Introduction to RAG Evaluation
SUB_TOPIC: RAGAS Framework
CONCEPT: identifying_ragas_framework_purpose
QUESTION_ID: 953e428e-920e-4b97-bcf4-2365f4520f53
QUESTION_KEY: q03_tf_true
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: RAGAS is an open-source library that automatically evaluates RAG systems by using an LLM to judge both retrieval and generation quality.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: identifying_ragas_framework_purpose
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 5226a55b-f047-40d4-98e9-037f6999f7d7
OPTION_1: True
OPTION_2_ID: dc054781-b8e3-4268-8b68-98fef6747333
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: The material defines RAGAS as an open-source library that automatically evaluates RAG systems using an LLM as judge to assess both document retrieval and LLM usage.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Introduction to RAG Evaluation
SUB_TOPIC: RAGAS Metrics
CONCEPT: explaining_context_precision_metric
QUESTION_ID: 6ea9d1af-3117-4d8f-8536-6a32e3927765
QUESTION_KEY: q04_sb_two
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Statement I: Context Precision evaluates whether relevant chunks are ranked higher than irrelevant ones in the retrieved results. Statement II: Context Precision measures the total number of relevant documents that were successfully retrieved.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explaining_context_precision_metric
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 64f4120e-f7a9-4d01-be50-60fc50571a0d
OPTION_1: Only Statement I
OPTION_2_ID: 2ab8ed4f-174a-4ff1-9904-41bac3a38f26
OPTION_2: Only Statement II
OPTION_3_ID: 8d14ae89-e52e-489e-9f5e-e39bb3b3aae0
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: fa2ef6e9-3f42-4741-887d-f0b2c55a3a03
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_1
EXPLANATION: Context Precision assesses ranking quality (whether relevant chunks are placed at the top), not the total count of retrieved documents; measuring total count is the purpose of Context Recall.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Introduction to RAG Evaluation
SUB_TOPIC: RAGAS Metrics
CONCEPT: explaining_context_recall_metric
QUESTION_ID: a91bdfac-4273-4b87-9b55-7465f47846b5
QUESTION_KEY: q05_v2
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: What does Context Recall measure in a RAG system?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explaining_context_recall_metric
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 77c4f47e-6ca0-4f33-ae11-1db546dfc6ef
OPTION_1: How well the LLM generates responses that match the user's question
OPTION_2_ID: 2af821d7-0746-4979-97d1-d683fe163f7d
OPTION_2: How many of the relevant documents were successfully retrieved and not missed
OPTION_3_ID: 87808b28-8428-4d74-8ec5-45e46d674809
OPTION_3: How quickly the retriever returns results from the vector store
OPTION_4_ID: 6989a66f-ff67-4ad8-b8d4-92d999db5bdf
OPTION_4: How accurately the embedding model represents document semantics
CORRECT_OPTION: OPTION_2
EXPLANATION: The material defines Context Recall as a metric that measures how many relevant documents were successfully retrieved, focusing on not missing important results.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Introduction to RAG Evaluation
SUB_TOPIC: RAGAS Metrics
CONCEPT: explaining_faithfulness_metric
QUESTION_ID: 21d9007e-c913-4747-91c6-ed89831bcb5e
QUESTION_KEY: q06_fill
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: \_\_\_\_\_\_ measures how factually consistent a response is with the retrieved context, checking whether the LLM used the provided documents correctly or hallucinated extra information.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explaining_faithfulness_metric
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: dd9c2afa-a59c-46af-85b2-25f07f329ffb
OPTION_1: Answer Relevancy
OPTION_2_ID: 307e04c8-4343-41e1-8815-7998dead898c
OPTION_2: Faithfulness
OPTION_3_ID: 0fbc3863-cb22-493e-901e-47abcd86d5bd
OPTION_3: Context Precision
OPTION_4_ID: 0c3da605-6482-43d0-8b5e-a10f8b9cdb13
OPTION_4: Context Recall
CORRECT_OPTION: OPTION_2
EXPLANATION: The material explicitly defines Faithfulness as the metric that evaluates factual consistency between the response and retrieved context, detecting hallucinations.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Introduction to RAG Evaluation
SUB_TOPIC: RAGAS Metrics
CONCEPT: explaining_answer_relevancy_metric
QUESTION_ID: ff16868e-94cf-497a-a73d-24f2d47ef8e0
QUESTION_KEY: q07_tf_false
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Answer Relevancy measures how well the retriever ranked relevant documents higher than irrelevant ones.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: explaining_answer_relevancy_metric
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 8ae95ee1-a2fb-4f9c-85e1-69dd5e19817a
OPTION_1: True
OPTION_2_ID: bf334bf0-0d5f-4a5c-84fa-5a1df80c66a2
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: Answer Relevancy measures how relevant a response is to the user input, not retriever ranking; Context Precision measures retriever ranking quality.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Introduction to RAG Evaluation
SUB_TOPIC: Evaluating with RAGAS
CONCEPT: collecting_rag_outputs_for_evaluation
QUESTION_ID: 0bc1889f-3b31-4a99-a78e-8d4b58dace45
QUESTION_KEY: q08_multi
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Which of the following are the four fields that RAGAS requires when collecting RAG outputs for evaluation?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: collecting_rag_outputs_for_evaluation
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 5a77fd24-bfa1-4452-801f-16b2b36db07d
OPTION_1: user_input (the question asked)
OPTION_2_ID: 9510b019-8206-4875-855b-4fed4779039f
OPTION_2: response (the answer generated by the RAG bot)
OPTION_3_ID: 206842bf-bc12-4964-8e9a-f35151ed55cd
OPTION_3: retrieved_contexts (the document chunks that were retrieved)
OPTION_4_ID: 5e4b01d9-8f1e-4eca-ad17-9505d6a0555a
OPTION_4: reference (the ground truth expected correct answer)
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_3, OPTION_4
EXPLANATION: The material specifies that the four fields collected for each question are user_input, response, retrieved_contexts, and reference. These are the exact four fields that RAGAS expects in the evaluation dataset.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Introduction to RAG Evaluation
SUB_TOPIC: RAGAS Evaluator LLM Configuration
CONCEPT: configuring_evaluator_llm_with_gemini
QUESTION_ID: 0064c0e1-943e-49b3-ae13-f804cdb4282f
QUESTION_KEY: q09_co
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Given the code snippet below, what type of object is assigned to `evaluator_llm`?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understand_llm_factory_output
CODE: |
  import os
  from google import genai
  from google.colab import userdata
  from ragas.llms import llm_factory
  os.environ["GOOGLE_API_KEY"] = userdata.get("GEMINI_API_KEY")
  client = genai.Client(api_key=os.environ.get("GOOGLE_API_KEY"))
  evaluator_llm = llm_factory("gemini-2.5-flash", provider="google", client=client)
CODE_LANGUAGE: python
OPTION_1_ID: 39650e86-07f3-4ebd-aa01-92443babddce
OPTION_1: A `Client` object from the genai library
OPTION_2_ID: 30271e94-7bff-4f7f-81b1-3934203e17f4
OPTION_2: An `LLM` object compatible with RAGAS metrics
OPTION_3_ID: 904eaf70-5b65-4901-808c-a3189ba70b3e
OPTION_3: A string containing the model name
OPTION_4_ID: 82691d3f-a3c2-4ee1-9323-17b63b7b93c3
OPTION_4: A NoneType object (the function returns nothing)
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct because the material explains that `llm_factory()` converts a model name, provider, and client into a format that RAGAS can use — specifically, it returns an LLM object that any RAGAS metric can use as a judge.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Introduction to RAG Evaluation
SUB_TOPIC: RAGAS Metrics Instantiation
CONCEPT: creating_ragas_metric_instances
QUESTION_ID: 592ba03e-8913-4ec7-8999-318fe26b469f
QUESTION_KEY: q10_all
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Which of the following correctly instantiates a RAGAS metric with an evaluator LLM?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: create_ragas_metric_instances
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: a702367b-e120-494b-8881-9c8ed47d17ed
OPTION_1: `faithfulness = Faithfulness(llm=evaluator_llm)`
OPTION_2_ID: 8c101104-8635-4cf3-928f-4d13c1b29140
OPTION_2: `context_precision = ContextPrecision(llm=evaluator_llm)`
OPTION_3_ID: 4587fc2e-4ba3-46a9-9f2e-945e37ac760c
OPTION_3: `context_recall = ContextRecall(llm=evaluator_llm)`
OPTION_4_ID: de98af36-cb02-4333-97bf-cadb6e9664ef
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct because all three options (1, 2, and 3) are valid instantiations. The material shows that each RAGAS metric — `Faithfulness`, `ContextPrecision`, and `ContextRecall` — is instantiated as a class with the evaluator LLM passed as a parameter, and all three are used together in the evaluation workflow.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Introduction to RAG Evaluation
SUB_TOPIC: RAGAS Evaluation Dataset Structure
CONCEPT: building_evaluation_dataset_structure
QUESTION_ID: 7bf43749-67e0-4a42-afc0-2c556ba1ed76
QUESTION_KEY: q11_match
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Match each RAGAS evaluation dataset field with its definition.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: map_ragas_fields_to_definitions
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: f9904227-7333-466b-b9f7-5d592613cd1c
OPTION_1: `user_input` = question asked; `retrieved_contexts` = document chunks; `reference` = ground truth answer
OPTION_2_ID: 18d93acd-f7df-4747-b98f-01df637b2662
OPTION_2: `user_input` = ground truth answer; `retrieved_contexts` = question asked; `reference` = document chunks
OPTION_3_ID: 90c59e66-15ad-4116-a3c7-44a3ded83a66
OPTION_3: `user_input` = document chunks; `retrieved_contexts` = ground truth answer; `reference` = question asked
OPTION_4_ID: d097ece0-d65c-40c9-8c8b-3f59d214f00d
OPTION_4: `user_input` = ground truth answer; `retrieved_contexts` = document chunks; `reference` = question asked
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. The material specifies that `user_input` is the question asked, `retrieved_contexts` are the document chunks returned by the retriever, and `reference` is the ground truth expected correct answer, as shown in the eval_data structure example.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Introduction to RAG Evaluation
SUB_TOPIC: Understanding Results
CONCEPT: interpreting_ragas_score_ranges
QUESTION_ID: 8230a06a-fa9f-4544-9748-a2d0caecedc9
QUESTION_KEY: q12_v2
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: According to the RAGAS score interpretation guide, what does a score between 0.5 and 0.7 indicate?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: interpreting_ragas_score_ranges
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 78d73c96-24d8-4eab-ac85-1b31c280f8c7
OPTION_1: Excellent performance with no issues to address
OPTION_2_ID: 99314bb5-27cf-46a6-8c63-3dc69e2c45da
OPTION_2: Good performance with minor issues to address
OPTION_3_ID: 41289116-bb17-4fe8-8eb4-c7c0f6e0cf54
OPTION_3: Needs improvement and investigation of weak areas
OPTION_4_ID: 6e2c8632-f939-4e91-b220-fdacb072d9cf
OPTION_4: Serious issues indicating the advisor is unreliable
CORRECT_OPTION: OPTION_3
EXPLANATION: The material's score range table shows that 0.5-0.7 means "Needs improvement — investigate the weak areas."
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Introduction to RAG Evaluation
SUB_TOPIC: RAGAS Metrics Debugging
CONCEPT: debugging_low_faithfulness_scores
QUESTION_ID: 408f4126-5366-4a2b-ac48-b724f3154db7
QUESTION_KEY: q13_sb_two
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Statement I: Low `Faithfulness` scores indicate that the LLM is hallucinating information beyond what is in the retrieved documents. Statement II: Low `Faithfulness` scores are fixed by increasing the `k` parameter to retrieve more documents.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: distinguish_ragas_metric_fixes
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 055cc9a8-15f5-425d-9360-9e2f4350fb1c
OPTION_1: Only Statement I is correct
OPTION_2_ID: 6a21ab80-5b22-4ef2-aac0-9e01ee8a86b4
OPTION_2: Only Statement II is correct
OPTION_3_ID: 9dad6f2c-3881-43dd-bda8-f5d6e76b6db8
OPTION_3: Both statements are correct
OPTION_4_ID: 29ed2bc5-1741-4dbc-b7d1-4f78a0255c43
OPTION_4: Neither statement is correct
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Statement I is accurate — the material states that low Faithfulness means the LLM is hallucinating beyond the documents. Statement II is incorrect — the material specifies that to fix low Faithfulness, you should strengthen the system prompt and lower temperature, not increase `k`. Increasing `k` addresses low `Context Recall`, not low `Faithfulness`.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Introduction to RAG Evaluation
SUB_TOPIC: RAGAS Metrics and Debugging
CONCEPT: debugging_low_context_precision_scores
QUESTION_ID: f8888abd-df9a-457b-a30b-ed4d30aa0f06
QUESTION_KEY: q14_cfun
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: Given the code snippet below, what does it accomplish?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: interpret_ragas_debugging_code
CODE: |
  from ragas import evaluate, EvaluationDataset
  eval_dataset = EvaluationDataset.from_list(eval_data)
  results = evaluate(
      dataset=eval_dataset,
      metrics=[faithfulness, context_precision, context_recall],
      llm=evaluator_llm,
  )
  print(results)
CODE_LANGUAGE: python
OPTION_1_ID: f499e7d8-f5fa-459e-85df-920ba1c951ed
OPTION_1: It retrieves documents and prints the ground truth answers
OPTION_2_ID: 647f44d5-44b7-471e-8bd2-07f0e6d0ebb4
OPTION_2: It runs all RAGAS metrics over the evaluation dataset and prints the combined scores
OPTION_3_ID: 6241585a-76ba-4cbf-a3dc-beb308861a7b
OPTION_3: It measures only the Context Precision score of the retriever
OPTION_4_ID: 6ee6990f-764f-4e04-b95c-36b246f51db5
OPTION_4: It calculates the Faithfulness metric for a single response
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. The material explains that the `evaluate()` function runs all provided metrics over the entire dataset in a single call, scoring every question against every metric and returning combined results. This code passes the dataset, three metrics (faithfulness, context_precision, context_recall), and the evaluator LLM to `evaluate()`, then prints the results.
BLOOM_LEVEL: UNDERSTAND
-END-
