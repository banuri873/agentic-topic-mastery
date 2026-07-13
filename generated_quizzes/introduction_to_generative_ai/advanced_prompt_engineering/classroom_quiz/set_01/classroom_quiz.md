TOPIC: Prompting Techniques
SUB_TOPIC: Zero-shot Prompting
CONCEPT: applying_zero_shot_prompting
QUESTION_ID: 683cf34a-96f4-430a-b946-4c400b04d5f8
QUESTION_KEY: Q002_APPLY_ZEROSHOT
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: [EDITED@RUBRIC] [EDITED@GEN] Which scenario is most appropriate for using zero-shot prompting?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_zero_shot_prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 0ff8d07e-bbf4-402f-b041-86ecc571990a
OPTION_1: A task requiring a specialized domain-specific pattern that needs multiple examples to establish consistency
OPTION_2_ID: 104afdbb-fc2c-4fbd-9409-3e8943c110cb
OPTION_2: A straightforward classification task where the AI has likely seen similar examples during training and you need a quick response
OPTION_3_ID: 1bb89327-0495-4313-9ba5-87c2c43f4812
OPTION_3: A complex multi-step reasoning problem that requires the model to show its work before providing an answer
OPTION_4_ID: ca70a1a5-6f54-478b-b00a-672b29f8be1e
OPTION_4: A task where you need to establish a very specific output format that the model has never encountered before
CORRECT_OPTION: OPTION_2
EXPLANATION: Zero-shot prompting is best used when the task is straightforward, the AI has likely seen similar examples during training, and you need a quick response without providing any examples.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: One-shot Prompting
CONCEPT: applying_one_shot_prompting
QUESTION_ID: de0cd508-5e1f-4a88-945c-0de9aec27b81
QUESTION_KEY: Q003_APPLY_ONESHOT
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: When should one-shot prompting be preferred over zero-shot prompting?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_one_shot_prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: b7d1259a-05e0-4ea7-908e-423b4be85f30
OPTION_1: When you want to reduce the number of tokens used in your prompt
OPTION_2_ID: d9463a99-db4d-4f44-83ca-d7324b4f2c79
OPTION_2: When you need a specific format or when the pattern is simple but requires an example to guide the model
OPTION_3_ID: a56232aa-4971-4747-96a3-378daebe4636
OPTION_3: When the task involves highly specialized knowledge that only multiple examples can teach
OPTION_4_ID: f26fb039-83b6-4a1b-805c-05ba7a1e0ed5
OPTION_4: When you want to force the model to ignore its training data and follow only your instructions
CORRECT_OPTION: OPTION_2
EXPLANATION: One-shot prompting is used when you need a specific format or when the pattern is simple but needs an example for the model to imitate and complete the task more effectively.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Few-shot Prompting
CONCEPT: applying_few_shot_prompting
QUESTION_ID: e0004ac9-7e62-468f-acc9-906d7721544c
QUESTION_KEY: Q004_APPLY_FEWSHOT
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: How does few-shot prompting differ from one-shot prompting in terms of its effect on model performance?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_few_shot_prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: af409c26-5055-48fc-9e99-899827b2a522
OPTION_1: Few-shot prompting uses fewer tokens, making it more efficient than one-shot prompting
OPTION_2_ID: 26a3c997-0092-46f4-8433-b951e6815333
OPTION_2: Few-shot prompting provides multiple examples of the desired pattern, which increases the chance that the model follows the pattern consistently
OPTION_3_ID: be4c6b7f-3df4-4a84-ad05-1b90d9fdf24c
OPTION_3: Few-shot prompting eliminates the need for the model to understand the task context
OPTION_4_ID: 0f9c013c-6872-47f5-9e65-839cc8dea580
OPTION_4: Few-shot prompting works only for simple tasks, whereas one-shot prompting handles complex tasks
CORRECT_OPTION: OPTION_2
EXPLANATION: Few-shot prompting is similar to one-shot but provides multiple examples of the desired pattern, which increases the likelihood that the model will follow the pattern correctly.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Chain-of-Thought
CONCEPT: applying_chain_of_thought
QUESTION_ID: 50f6c30e-ef40-41ce-a203-930c10802071
QUESTION_KEY: Q005_APPLY_COT
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: For which type of task is Chain-of-Thought prompting most beneficial?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_chain_of_thought
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 64532fc3-f234-4f40-b941-b0f81677b28a
OPTION_1: Simple classification tasks where the model only needs to choose between two predefined categories
OPTION_2_ID: c72c9ab1-bbb6-4f98-bef3-ce29cc8d80ed
OPTION_2: Complex problems involving multi-step reasoning where the model must show its thinking process before providing a final answer
OPTION_3_ID: 46b0617b-df82-4687-9b81-3c99dbf7b0c8
OPTION_3: Tasks that require the model to generate creative content without any logical structure
OPTION_4_ID: d8d7c594-c59a-4b31-9eb6-e027e6b9d47e
OPTION_4: Straightforward factual recall questions where the answer is a single word or number
CORRECT_OPTION: OPTION_2
EXPLANATION: Chain-of-Thought is designed to guide the LLM to think step-by-step and produce reasoning steps before giving the final answer, enhancing output particularly for complex tasks involving multi-step reasoning.
BLOOM_LEVEL: APPLY
-END-
TOPIC: LLM Limitations
SUB_TOPIC: Knowledge Cutoff
CONCEPT: recognizing_knowledge_cutoff_limitation
QUESTION_ID: b51350a9-3a3b-46ff-a07d-819fcd815316
QUESTION_KEY: Q006_RECOGNIZE_CUTOFF
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: What does the knowledge cutoff limitation of an LLM mean?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognizing_knowledge_cutoff_limitation
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 67cca75a-064b-41c9-aaf0-e2e28bebb45d
OPTION_1: The model can only process a limited number of words in a single prompt
OPTION_2_ID: fff6982b-c94c-456f-aa17-8de5831c17a9
OPTION_2: The model has been trained on data up to a certain date and does not know anything that happened after that date by default
OPTION_3_ID: f8e5eb37-391f-4542-9f1d-1299eb224e60
OPTION_3: The model cannot generate responses longer than a specific character limit
OPTION_4_ID: e1d87b60-9b31-45d3-862b-d442c399cd4c
OPTION_4: The model loses information as it processes longer conversations
CORRECT_OPTION: OPTION_2
EXPLANATION: LLMs are trained on data up to a certain date called the knowledge cutoff, and they do not know anything that happened after that date by default.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LLM Limitations
SUB_TOPIC: Hallucination
CONCEPT: recognizing_hallucination_limitation
QUESTION_ID: 2d2faaeb-0a71-4a87-bcfd-eaeda8b6d944
QUESTION_KEY: Q007_RECOGNIZE_HALLUCINATION
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: What is hallucination in the context of large language models?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognizing_hallucination_limitation
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: a326be52-e95a-4d6b-8993-39d184d5764a
OPTION_1: The model's tendency to repeat the same response multiple times
OPTION_2_ID: f677280b-e450-439c-b0ea-ae9083179530
OPTION_2: The model generating incorrect or confusing information that does not match the facts or the given input
OPTION_3_ID: f860d3a9-44ea-4140-87f5-f289307aeef3
OPTION_3: The model's inability to process visual information alongside text
OPTION_4_ID: 1794dae5-4137-4c4b-81bd-d03d925238e1
OPTION_4: The model refusing to answer questions that are outside its training domain
CORRECT_OPTION: OPTION_2
EXPLANATION: Hallucination occurs when an AI produces wrong or confusing information that does not match the facts or the given input.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering and LLM Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: recognizing_llm_passivity
QUESTION_ID: b181efad-e019-4ca7-b913-e620b47b1296
QUESTION_KEY: Q008_RECOGNIZE_PASSIVITY
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: What does it mean that LLMs are `passive`?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognize_llm_passivity
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 05155b0f-bbdb-40cc-9d1f-79714064d3d0
OPTION_1: They cannot generate text as quickly as other AI systems
OPTION_2_ID: f18be00c-ca88-46d8-a776-12ffb02fbbef
OPTION_2: They only respond when given a prompt and do not take actions on their own
OPTION_3_ID: c936fa23-2a65-447c-81a9-5d81b5853273
OPTION_3: They are unable to learn from user interactions during a conversation
OPTION_4_ID: debdda41-9ffd-467c-b2c6-97f7e5d3db04
OPTION_4: They cannot be used for real-time applications
CORRECT_OPTION: OPTION_2
EXPLANATION: LLMs are passive because they do not take actions on their own; they only respond when given a prompt such as a question or command.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Choosing Appropriate Techniques
CONCEPT: choosing_appropriate_prompting_technique
QUESTION_ID: 87435207-2d0c-468f-b490-091e08b91645
QUESTION_KEY: Q009_CHOOSE_TECHNIQUE
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: You need to extract sentiment from customer reviews with a consistent format across many outputs, and the task involves recognizing subtle domain-specific language patterns. Which prompting technique should you use?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: choosing_appropriate_prompting_technique
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 1d8724b6-fd3f-4012-ba46-438d39812a05
OPTION_1: Zero-shot prompting, because it requires no examples and is the fastest approach
OPTION_2_ID: 43ebfe7d-1acd-4e8c-8394-fae9f3156961
OPTION_2: One-shot prompting, because a single example is sufficient for any formatting task
OPTION_3_ID: f5095994-4a00-4b39-bbc7-5a059ba65df2
OPTION_3: Few-shot prompting, because the task involves a complex pattern and requires consistent formatting across multiple outputs with specialized knowledge
OPTION_4_ID: de65b112-413c-4915-ad7f-fe918ad7161a
OPTION_4: Chain-of-Thought prompting, because it always produces the most accurate results regardless of task type
CORRECT_OPTION: OPTION_3
EXPLANATION: Few-shot prompting is best for tasks involving a more complex pattern, requiring consistent formatting across multiple outputs, and needing specialized or domain-specific knowledge.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: Zero-shot Prompting Application
QUESTION_ID: 954ff362-971c-4c41-be9c-cfedd1889601
QUESTION_KEY: Q002_APPLY_ZEROSHOT_v2
BASE_QUESTION_KEYS: Q002_APPLY_ZEROSHOT
QUESTION_TEXT: When would zero-shot prompting be the least suitable choice?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Apply understanding of zero-shot prompting to identify inappropriate use cases
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 3b67055d-6123-4a52-b788-c418d21b3dfa
OPTION_1: A task requiring consistent formatting with specialized domain knowledge
OPTION_2_ID: cf262ac8-d6e5-48bc-b172-ac13da1c7e3b
OPTION_2: A straightforward sentiment classification task needing quick results
OPTION_3_ID: 06861004-0fe7-4db6-b7a4-1a87474eab8a
OPTION_3: A simple summarization task on common topics the model has seen
OPTION_4_ID: 02a656b5-e584-43dd-9de5-6fb649af98e6
OPTION_4: A basic question answering task on frequently discussed subjects
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because zero-shot prompting is unsuitable for tasks requiring consistent formatting with specialized domain knowledge—these require few-shot prompting with multiple examples. The other options describe straightforward tasks where zero-shot prompting works well.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Zero-shot Prompting
CONCEPT: applying_zero_shot_prompting
QUESTION_ID: 60c781d9-47bc-48b7-9cf4-a97367301e63
QUESTION_KEY: Q002_APPLY_ZEROSHOT_fill
BASE_QUESTION_KEYS: Q002_APPLY_ZEROSHOT
QUESTION_TEXT: Zero-shot prompting is best used when the task is \_\_\_\_\_\_\_ and the AI has likely seen similar examples during training without needing any provided examples.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_zero_shot_prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 7c05e0f9-422a-49ef-8934-1a4a3161f158
OPTION_1: straightforward
OPTION_2_ID: d74ed7de-342c-4fc8-9cad-c88ee4af9627
OPTION_2: complex and multi-step
OPTION_3_ID: c1f88224-6557-4499-a9e7-f36b3d54a160
OPTION_3: domain-specific and specialized
OPTION_4_ID: 9eaa19c6-b9b8-456f-a970-f3c494ac10b5
OPTION_4: requiring a unique output format
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the reading material states that zero-shot prompting is best when "the task is straightforward" and "the AI likely has seen similar examples during training." Complex, domain-specific, or uniquely formatted tasks require other prompting techniques.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: Zero-shot Prompting Application
QUESTION_ID: 648b9790-0ba5-499c-a02a-ca367001e3ba
QUESTION_KEY: Q002_APPLY_ZEROSHOT_tf_true
BASE_QUESTION_KEYS: Q002_APPLY_ZEROSHOT
QUESTION_TEXT: A developer needs to classify customer feedback as positive, negative, or neutral without providing any examples. Is zero-shot prompting the appropriate technique for this task?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Apply zero-shot prompting to appropriate real-world scenarios
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: a4d4e8c3-4ba4-4b66-8213-98c552fc43f4
OPTION_1: True
OPTION_2_ID: 6ab70739-7706-4cee-a893-57e94bee825c
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Zero-shot prompting is appropriate for this task because sentiment classification is straightforward, the model has likely encountered similar examples during training, and a quick response is needed—all conditions where zero-shot prompting works well.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: Zero-shot vs. Few-shot Prompting
QUESTION_ID: fc0f1e4b-a4b7-4623-8f94-d5f2364ddf2e
QUESTION_KEY: Q002_APPLY_ZEROSHOT_tf_false
BASE_QUESTION_KEYS: Q002_APPLY_ZEROSHOT
QUESTION_TEXT: Zero-shot prompting is the best choice when you need to establish a specific output format for a specialized domain that the model has never encountered before.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Distinguish between zero-shot and few-shot prompting based on task requirements
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: cf9ac40f-1397-43da-afba-d28af00dc3b5
OPTION_1: True
OPTION_2_ID: b4e47103-6ac2-468b-bedb-1aa3c19b251d
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. Zero-shot prompting is not suitable for establishing specific formats in unfamiliar domains. Few-shot prompting, which provides multiple examples, is the appropriate technique for tasks requiring consistent formatting with specialized domain knowledge.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: Zero-shot Prompting Characteristics
QUESTION_ID: 68418751-0b12-4602-8949-51df552232e3
QUESTION_KEY: Q002_APPLY_ZEROSHOT_sb_two
BASE_QUESTION_KEYS: Q002_APPLY_ZEROSHOT
QUESTION_TEXT: Statement I: Zero-shot prompting instructs an LLM to perform a task without providing any examples. Statement II: Zero-shot prompting requires the model to have encountered similar patterns during its training data.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the defining characteristics and conditions for zero-shot prompting success
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: d1f2c0c5-8f68-42cf-84bf-706ed3c74a71
OPTION_1: Only Statement I is correct
OPTION_2_ID: cd4ff021-e98e-489d-a7ec-4f5dfa0656e5
OPTION_2: Only Statement II is correct
OPTION_3_ID: 8141a313-ebe2-45fd-8398-374d7450a221
OPTION_3: Both Statement I and Statement II are correct
OPTION_4_ID: 3acb2eaf-edb4-4bde-adbe-e0890e3bcde9
OPTION_4: Neither Statement I nor Statement II is correct
CORRECT_OPTION: OPTION_3
EXPLANATION: OPTION_3 is correct. Both statements are accurate. Statement I correctly defines zero-shot prompting as performing a task without examples. Statement II correctly identifies a key condition for zero-shot success—the model must have seen similar examples during training to perform well without explicit guidance.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Zero-shot Prompting
CONCEPT: applying_zero_shot_prompting
QUESTION_ID: 70a76f6a-5986-478d-a098-89631d5ff2e7
QUESTION_KEY: Q002_APPLY_ZEROSHOT_multi
BASE_QUESTION_KEYS: Q002_APPLY_ZEROSHOT
QUESTION_TEXT: Which of the following are appropriate use cases for zero-shot prompting? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_zero_shot_prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 43460612-6b69-426a-af25-6c4075ab13bc
OPTION_1: Classifying a review as positive or negative when you need a quick response
OPTION_2_ID: cdb2cd8e-1589-4bdf-b872-2a8982cca8ea
OPTION_2: Summarizing a paragraph on a common topic the model has seen during training
OPTION_3_ID: 4bb832f9-787f-4a49-90fa-d300901dda4c
OPTION_3: Establishing a specific output format the model has never encountered before
OPTION_4_ID: 08270c0c-bda3-4d0b-a342-da4da74d5bbd
OPTION_4: Performing a straightforward task without providing any examples
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_4
EXPLANATION: OPTION_1, OPTION_2, and OPTION_4 are correct because they describe straightforward tasks where zero-shot prompting is appropriate. OPTION_3 is incorrect because establishing a specific new format requires one-shot or few-shot prompting with examples to guide the model.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: Zero-shot Prompting Definition
QUESTION_ID: fb949d2b-89da-4b26-9738-ca2934bf2d60
QUESTION_KEY: Q002_APPLY_ZEROSHOT_all
BASE_QUESTION_KEYS: Q002_APPLY_ZEROSHOT
QUESTION_TEXT: Which of the following are characteristics of zero-shot prompting?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the defining characteristics of zero-shot prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 494822ff-bd9e-4a98-b33c-2f95d874fe2e
OPTION_1: It instructs an LLM to perform a task without providing any examples
OPTION_2_ID: 21f76fab-59e3-4637-a7fb-bd8fb86c2105
OPTION_2: It is best used when the task is straightforward and quick response is needed
OPTION_3_ID: 12236690-1a00-4fab-9e65-d7cf6ebcf619
OPTION_3: It works well when the AI has likely seen similar examples during training
OPTION_4_ID: c9d0967b-2360-4286-95e5-0c984745b0ef
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. All three statements are complete and independently accurate characteristics of zero-shot prompting. The technique performs no examples, works best for straightforward tasks, and relies on the model having encountered similar patterns during training.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: When Not to Use Zero-shot Prompting
QUESTION_ID: f3af25cf-34ef-4b8a-933e-040f9df2e0f3
QUESTION_KEY: Q002_APPLY_ZEROSHOT_none
BASE_QUESTION_KEYS: Q002_APPLY_ZEROSHOT
QUESTION_TEXT: A company needs to extract structured data from legal contracts with domain-specific terminology and consistent output formatting. Which of the following best describes why zero-shot prompting would be unsuitable?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Analyze task requirements to determine when zero-shot prompting is inappropriate
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 6015e0f8-633b-40a2-a730-4df3647e2641
OPTION_1: Zero-shot prompting cannot process text longer than a few sentences
OPTION_2_ID: 2b3c0760-e0f5-43a4-9e60-37e49525b2a7
OPTION_2: Zero-shot prompting requires the model to have prior knowledge of legal terminology
OPTION_3_ID: e498b51c-e2cf-4e4c-afd6-ffcfa85a1ae7
OPTION_3: Zero-shot prompting cannot establish consistent formatting for specialized domains
OPTION_4_ID: 13ef3e47-f0ab-48c7-82d4-851132c4e03c
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_3
EXPLANATION: OPTION_3 is correct. Zero-shot prompting is unsuitable because it cannot reliably establish consistent formatting for specialized domains like legal contracts. Few-shot prompting with multiple examples is the appropriate technique for this task.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: Matching Prompting Techniques to Scenarios
QUESTION_ID: aa42853f-81e6-42f0-8b48-da7aa3b433b2
QUESTION_KEY: Q002_APPLY_ZEROSHOT_match
BASE_QUESTION_KEYS: Q002_APPLY_ZEROSHOT
QUESTION_TEXT: [EDITED@VAR] Match each prompting scenario with the most appropriate technique.
**Scenarios**
A. A straightforward classification task needing quick results
B. A task requiring consistent formatting across multiple outputs
C. A complex problem requiring step-by-step reasoning
**Techniques**
1. Few-shot prompting
2. Zero-shot prompting
3. Chain-of-Thought prompting
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Apply prompting techniques to appropriate scenarios
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 1ae512cf-9843-45dd-b949-769ed1fc079d
OPTION_1: A-2, B-1, C-3
OPTION_2_ID: 63cfb617-7d0d-4f98-8b42-4eab63093c3d
OPTION_2: A-1, B-2, C-3
OPTION_3_ID: 1e7758c9-d935-47a3-aee1-45726f7893e1
OPTION_3: A-3, B-1, C-2
OPTION_4_ID: c6c91672-7b2e-4a3d-b13c-88d980e31dc2
OPTION_4: A-2, B-3, C-1
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Scenario A matches zero-shot prompting (2) for straightforward tasks needing quick results. Scenario B matches few-shot prompting (1) because consistent formatting requires multiple examples. Scenario C matches chain-of-thought (3) because complex problems need step-by-step reasoning.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: One-shot Prompting Application
QUESTION_ID: 218f6a78-974b-4f2f-84cb-e0a75cc13f4a
QUESTION_KEY: Q003_APPLY_ONESHOT_v2
BASE_QUESTION_KEYS: Q003_APPLY_ONESHOT
QUESTION_TEXT: In which scenario would one-shot prompting be most appropriate to use?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Apply one-shot prompting to appropriate scenarios
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 5698c206-3865-440f-afa0-4867a0c7ee4b
OPTION_1: You need the model to follow a specific format by seeing one example
OPTION_2_ID: 9783c13f-48ac-407a-b7d8-38cdb43b1fb5
OPTION_2: You want to test whether the model can perform a task without guidance
OPTION_3_ID: 8c652c34-2f96-4388-a752-1c8943323da7
OPTION_3: You need to teach the model multiple complex patterns requiring training
OPTION_4_ID: 6feb5a35-b9aa-4fd7-b8a5-204df6eb751d
OPTION_4: You want to bypass the model's knowledge cutoff limitation
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. One-shot prompting is appropriate when you need a specific format or when a simple pattern requires a single example to guide the model to imitate and complete the task effectively.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: One-shot Prompting Definition
QUESTION_ID: a9693033-b25a-4f97-bc79-775b82aa4820
QUESTION_KEY: Q003_APPLY_ONESHOT_fill
BASE_QUESTION_KEYS: Q003_APPLY_ONESHOT
QUESTION_TEXT: One-shot prompting involves providing \_\_\_\_\_\_\_ to the model so it has something to imitate in order to complete the task more effectively.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the defining characteristic of one-shot prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 3928ceb9-934a-4ede-ac06-ec3ddf681459
OPTION_1: a single example
OPTION_2_ID: aafc1d87-3ced-49e0-9cf3-13b753688977
OPTION_2: multiple examples
OPTION_3_ID: 298fc3e6-4263-47f0-b9b1-696d98a733b2
OPTION_3: detailed instructions
OPTION_4_ID: 7c256fda-ab1d-47a2-9b09-d96acb095f9c
OPTION_4: step-by-step guidance
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. One-shot prompting is defined as providing a single example to the model to help it imitate and complete the task more effectively.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: One-shot Prompting Application
QUESTION_ID: 19216d04-30ce-47b7-884d-432e8e8f5421
QUESTION_KEY: Q003_APPLY_ONESHOT_tf_true
BASE_QUESTION_KEYS: Q003_APPLY_ONESHOT
QUESTION_TEXT: A customer service team needs to generate responses in a specific friendly tone. After showing the model one example of the desired tone, the model can generate similar responses. Is one-shot prompting suitable for this task?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Apply one-shot prompting to real-world formatting scenarios
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: c39cbca9-3424-47f5-b075-4460132141e9
OPTION_1: True
OPTION_2_ID: 9610b26f-e69a-4f5c-93fe-8cb2af6ecd3d
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. One-shot prompting is suitable because the task requires a specific format (friendly tone) and a single example can effectively guide the model to imitate that pattern.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: One-shot vs. Few-shot Prompting
QUESTION_ID: d8adfc86-895f-49ca-bc8c-877b731177ae
QUESTION_KEY: Q003_APPLY_ONESHOT_tf_false
BASE_QUESTION_KEYS: Q003_APPLY_ONESHOT
QUESTION_TEXT: One-shot prompting requires providing multiple examples to the model in order to establish a reliable pattern for task completion.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Distinguish between one-shot and few-shot prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: c8fa9f80-5037-4d9f-ac8f-eea6b16e4c6f
OPTION_1: True
OPTION_2_ID: 8607540b-8e70-4f63-9aa5-bf4a98b3923c
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. One-shot prompting involves providing only a single example, not multiple examples. Providing multiple examples is the defining characteristic of few-shot prompting, not one-shot prompting.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: One-shot Prompting Characteristics
QUESTION_ID: 21c0c2d8-7ffb-40b6-9df0-0ecb55581e00
QUESTION_KEY: Q003_APPLY_ONESHOT_sb_two
BASE_QUESTION_KEYS: Q003_APPLY_ONESHOT
QUESTION_TEXT: Statement I: One-shot prompting provides a single example to help the model imitate the desired pattern. Statement II: One-shot prompting is best used when you need to establish a specific format or simple pattern with one guiding example.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the characteristics and appropriate use cases for one-shot prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 89be6ae2-ee71-482c-8cd8-42c9acec79c2
OPTION_1: Only Statement I is correct
OPTION_2_ID: 49e58c2b-d0aa-4311-aeea-aaf13703f8f8
OPTION_2: Only Statement II is correct
OPTION_3_ID: e4adbe5d-5876-42e1-a9bb-24cfd0e38cd0
OPTION_3: Both Statement I and Statement II are correct
OPTION_4_ID: 27d5d81e-a97d-4621-b158-d7c764adc987
OPTION_4: Neither Statement I nor Statement II is correct
CORRECT_OPTION: OPTION_3
EXPLANATION: OPTION_3 is correct. Both statements are accurate. Statement I correctly defines one-shot prompting as providing a single example. Statement II correctly identifies when one-shot prompting is best used—for specific formats or simple patterns that need one example to guide the model.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: One-shot Prompting
CONCEPT: applying_one_shot_prompting
QUESTION_ID: 4c0be484-e3b9-4d98-ac23-64a605feeabc
QUESTION_KEY: Q003_APPLY_ONESHOT_multi
BASE_QUESTION_KEYS: Q003_APPLY_ONESHOT
QUESTION_TEXT: Which of the following are valid use cases for one-shot prompting? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_one_shot_prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: bcb447f3-3558-45d3-b153-72fe8ea9eee2
OPTION_1: When you need the model to follow a specific format with one guiding example
OPTION_2_ID: cb1c6769-cdc8-4d66-b9e8-e5c5b1f5e106
OPTION_2: When a simple pattern requires an example to guide the model effectively
OPTION_3_ID: 6579670d-ce7d-42ed-95a1-5f9bad44c82c
OPTION_3: When the task is straightforward and requires no examples at all
OPTION_4_ID: add442a1-4c3f-4d76-be4c-ec505be51461
OPTION_4: When you want to help the model imitate a desired output style
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_4
EXPLANATION: Options 1, 2, and 4 are correct use cases for one-shot prompting as described in the material. Option 3 is incorrect because tasks that require no examples at all are best handled with zero-shot prompting, not one-shot prompting.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: One-shot Prompting Definition
QUESTION_ID: 04f1377d-d25e-4cbe-b024-34bb04b35658
QUESTION_KEY: Q003_APPLY_ONESHOT_all
BASE_QUESTION_KEYS: Q003_APPLY_ONESHOT
QUESTION_TEXT: Which of the following statements about one-shot prompting are accurate?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the defining characteristics of one-shot prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: f7123b16-8b09-41fb-8cf7-a836171f097f
OPTION_1: One-shot prompting provides a single example for the model to imitate
OPTION_2_ID: 62ee29b5-17c5-45bf-9ec8-9be8615a7e4a
OPTION_2: One-shot prompting is useful when you need a specific format or pattern
OPTION_3_ID: 4dc35abe-d60c-40ea-89cd-6b0570da1421
OPTION_3: One-shot prompting helps the model complete tasks more effectively with one guiding example
OPTION_4_ID: bb5168ae-0f73-4810-8c8b-83b54cf23767
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. All three statements are complete and independently accurate. One-shot prompting provides a single example, is useful for specific formats, and helps the model complete tasks effectively by providing one guiding example.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: When Not to Use One-shot Prompting
QUESTION_ID: b64d54c2-e89f-4521-932e-03344a71b4e0
QUESTION_KEY: Q003_APPLY_ONESHOT_none
BASE_QUESTION_KEYS: Q003_APPLY_ONESHOT
QUESTION_TEXT: Which of the following scenarios would require a different prompting technique than one-shot?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Analyze task complexity to determine when one-shot prompting is insufficient
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 77e547d0-ebff-4f9e-8e7e-65b711bb4429
OPTION_1: A task with a simple, straightforward pattern that needs one example
OPTION_2_ID: badbcb4a-7a19-409f-8094-c760ab6ff66d
OPTION_2: A complex pattern requiring multiple examples to establish consistency
OPTION_3_ID: 7e0463b1-8688-4cda-bdbf-7724bd5df84f
OPTION_3: A specific output format where one example can guide the model
OPTION_4_ID: da56645c-e8ad-40d8-ad31-3a16123a600a
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. Complex patterns requiring multiple examples to establish consistency require few-shot prompting, not one-shot. One-shot is appropriate for simple patterns with one example, while few-shot is needed for complex patterns requiring multiple examples.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: Matching Prompting Techniques to Scenarios
QUESTION_ID: a3665fd7-a34c-4b8f-b404-a9a8c8b43c41
QUESTION_KEY: Q003_APPLY_ONESHOT_match
BASE_QUESTION_KEYS: Q003_APPLY_ONESHOT
QUESTION_TEXT: Match each prompting technique with its primary use case.
**Techniques**
A. Zero-shot prompting
B. One-shot prompting
C. Few-shot prompting
**Use Cases**
1. Task is straightforward and AI has seen similar examples during training
2. Need a specific format or simple pattern with one example
3. Task involves complex pattern requiring multiple examples
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Apply prompting techniques to appropriate use cases
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: e3b1314f-7c37-46bb-9099-4fbda4aeb439
OPTION_1: A-1, B-2, C-3
OPTION_2_ID: f4d4c45d-346b-4c86-831b-85fccf72e987
OPTION_2: A-2, B-1, C-3
OPTION_3_ID: 4d17d174-85d1-49f7-b541-1d0e2a1fc6f8
OPTION_3: A-3, B-2, C-1
OPTION_4_ID: efe11d6b-9973-46c6-83f0-651f37807e2a
OPTION_4: A-1, B-3, C-2
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Zero-shot (A) matches use case 1 for straightforward tasks. One-shot (B) matches use case 2 for specific formats with one example. Few-shot (C) matches use case 3 for complex patterns requiring multiple examples.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Few-shot Prompting
CONCEPT: applying_few_shot_prompting
QUESTION_ID: 6dd7c973-f58d-44be-a35e-4c5e89508a55
QUESTION_KEY: Q004_APPLY_FEWSHOT_v2
BASE_QUESTION_KEYS: Q004_APPLY_FEWSHOT
QUESTION_TEXT: When should you choose few-shot prompting over one-shot prompting for an LLM task?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_few_shot_prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: cbfe9259-edcc-4f87-a6ab-a5b24c1fae7c
OPTION_1: When the task involves a complex pattern and you need consistent formatting across multiple outputs
OPTION_2_ID: 46c0d7bc-64e1-44ae-af10-39f5623c262f
OPTION_2: When you want to reduce the total number of tokens sent to the model
OPTION_3_ID: 11a262f7-3a61-4d34-aad7-ced60ea32736
OPTION_3: When the task is straightforward and the AI has likely seen similar examples during training
OPTION_4_ID: e0afd063-ae5c-4881-925b-396fe5f84f23
OPTION_4: When you need the model to take independent actions without waiting for user input
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because few-shot prompting is best used when the task involves a more complex pattern and you need consistent formatting across multiple outputs, as stated in the reading material's comparison table of prompting techniques.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Few-shot Prompting
CONCEPT: applying_few_shot_prompting
QUESTION_ID: da5d517d-7c49-47d0-b6f4-c04cc3a78027
QUESTION_KEY: Q004_APPLY_FEWSHOT_fill
BASE_QUESTION_KEYS: Q004_APPLY_FEWSHOT
QUESTION_TEXT: Few-shot prompting is similar to one-shot prompting, but provides \_\_\_\_\_\_\_ examples of the desired pattern to increase consistency in model responses.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_few_shot_prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 0ed7f697-62c0-459c-a503-92c90163998c
OPTION_1: multiple
OPTION_2_ID: 76001e2c-71c0-474b-bea8-f06326b4842f
OPTION_2: single
OPTION_3_ID: 25cec609-7af4-4383-a94a-a08125e9d676
OPTION_3: zero
OPTION_4_ID: d5a25568-e528-4564-a870-e5c1322b1b4d
OPTION_4: verified
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the reading material explicitly states that few-shot prompting provides multiple examples of the desired pattern, which increases the chance that the model follows the pattern.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Few-shot Prompting
CONCEPT: applying_few_shot_prompting
QUESTION_ID: 91e8d890-3c26-410f-9943-47c9e59558a7
QUESTION_KEY: Q004_APPLY_FEWSHOT_tf_true
BASE_QUESTION_KEYS: Q004_APPLY_FEWSHOT
QUESTION_TEXT: Few-shot prompting increases the likelihood that an LLM will follow a desired pattern by providing multiple examples rather than just one.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_few_shot_prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 450ed795-e6ab-45c2-a7e9-cdf80bd71a61
OPTION_1: True
OPTION_2_ID: b82541fe-2b3f-4f20-92e3-34bcc578aede
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the reading material states that few-shot prompting provides multiple examples of the desired pattern, which increases the chance that the model follows the pattern.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Few-shot Prompting
CONCEPT: applying_few_shot_prompting
QUESTION_ID: db67ebe6-4677-43bf-a857-d3e9343c5a8c
QUESTION_KEY: Q004_APPLY_FEWSHOT_tf_false
BASE_QUESTION_KEYS: Q004_APPLY_FEWSHOT
QUESTION_TEXT: Few-shot prompting is more efficient than one-shot prompting because it uses fewer tokens in the prompt.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_few_shot_prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 9589bbee-a70f-4510-9ec7-fef8deca913a
OPTION_1: True
OPTION_2_ID: bbb29e83-e868-4863-b312-e3331720cece
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct because the reading material does not state that few-shot prompting uses fewer tokens; in fact, providing multiple examples would typically use more tokens than one example.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Few-shot Prompting
CONCEPT: applying_few_shot_prompting
QUESTION_ID: a3153a51-d010-4199-9ddb-311947f53e34
QUESTION_KEY: Q004_APPLY_FEWSHOT_sb_two
BASE_QUESTION_KEYS: Q004_APPLY_FEWSHOT
QUESTION_TEXT: Statement I: Few-shot prompting requires providing multiple examples to establish a pattern for the model to follow. Statement II: Few-shot prompting is best used for simple tasks that require only a single demonstration.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_few_shot_prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: c119c8e2-b6bc-48aa-a6d1-f38f3c6f7ea6
OPTION_1: Only Statement I
OPTION_2_ID: d35b1080-77d6-4155-9733-5c3d6a3bc08e
OPTION_2: Only Statement II
OPTION_3_ID: 7c70f4b0-fdab-4ba0-aada-cad3ef4905d7
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: 8efa5d7b-4cb5-46c1-b0f0-a23f0b024c94
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because Statement I accurately reflects that few-shot prompting provides multiple examples to increase pattern consistency. Statement II is false because few-shot prompting is best for complex patterns and specialized knowledge, not simple tasks.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Few-shot Prompting
CONCEPT: applying_few_shot_prompting
QUESTION_ID: f6c99ca0-a464-4abf-88a6-04c207fd8f54
QUESTION_KEY: Q004_APPLY_FEWSHOT_multi
BASE_QUESTION_KEYS: Q004_APPLY_FEWSHOT
QUESTION_TEXT: Which of the following are advantages of using few-shot prompting over one-shot prompting? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_few_shot_prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 5609a553-f42f-4da8-ab54-5d5d730667f8
OPTION_1: It increases the chance that the model follows the desired pattern consistently
OPTION_2_ID: 086f6f9f-ea79-4321-8dbf-5647a76a9ec8
OPTION_2: It is effective for tasks involving complex patterns and specialized knowledge
OPTION_3_ID: 03f2d9e9-60f4-4c2f-affe-e3d4b8ccec22
OPTION_3: It eliminates the need for the model to understand task context entirely
OPTION_4_ID: cba0a7cd-715d-4598-b162-39f49bda1739
OPTION_4: It provides multiple examples that help establish clearer expectations for output
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_4
EXPLANATION: OPTION_1, OPTION_2, and OPTION_4 are correct because the reading material states that few-shot prompting provides multiple examples which increases pattern consistency, is best for complex patterns and specialized knowledge, and helps establish clearer expectations. OPTION_3 is incorrect because no prompting technique eliminates the need for context understanding.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: Few-shot Prompting Characteristics
QUESTION_ID: 73784658-fefb-46b0-a120-b0d796877e5d
QUESTION_KEY: Q004_APPLY_FEWSHOT_all
BASE_QUESTION_KEYS: Q004_APPLY_FEWSHOT
QUESTION_TEXT: Which of the following are key characteristics of few-shot prompting?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the defining characteristics of few-shot prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: a75c0fc6-139b-421e-bcad-48700ee35115
OPTION_1: It provides multiple examples of the desired pattern to the model
OPTION_2_ID: 1877ad62-b705-4cd8-8fae-52d2ecd0e203
OPTION_2: It is particularly useful for tasks with complex patterns or specialized knowledge
OPTION_3_ID: 596e7156-1c9b-4b56-848d-18d331a4eb0f
OPTION_3: It increases the chance that the model follows the pattern correctly
OPTION_4_ID: 4b94b01a-6c1a-407a-9abb-1b3dd28df6f9
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. All three statements are complete and independently accurate characteristics of few-shot prompting. Few-shot provides multiple examples, is useful for complex patterns and specialized knowledge, and increases the likelihood the model follows the pattern correctly.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: Few-shot vs. Other Prompting Techniques
QUESTION_ID: fc256bb4-a00f-49c2-9eba-0b343a9a0434
QUESTION_KEY: Q004_APPLY_FEWSHOT_none
BASE_QUESTION_KEYS: Q004_APPLY_FEWSHOT
QUESTION_TEXT: Which of the following best describes when few-shot prompting should be used instead of one-shot or zero-shot?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Analyze task requirements to determine when few-shot prompting is appropriate
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 5671a639-6912-4d20-bb9e-1c466be08ada
OPTION_1: When the task is straightforward and the model has seen similar examples during training
OPTION_2_ID: d674ef82-b8bf-4374-acf2-107f9e8f3c95
OPTION_2: When you need to establish a specific format with only one guiding example
OPTION_3_ID: 52b686af-7e5a-4131-be52-4c3313fe8d94
OPTION_3: When the task involves a complex pattern and you need consistent formatting across multiple outputs
OPTION_4_ID: b16f1491-5803-432c-8bf3-b1e188f87c77
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_3
EXPLANATION: OPTION_3 is correct. Few-shot prompting is best when tasks involve complex patterns and require consistent formatting across multiple outputs. Option 1 describes zero-shot prompting, and Option 2 describes one-shot prompting.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: Matching Prompting Techniques to Characteristics
QUESTION_ID: 22437b7a-16f9-4b03-b3fd-8bc9c33757eb
QUESTION_KEY: Q004_APPLY_FEWSHOT_match
BASE_QUESTION_KEYS: Q004_APPLY_FEWSHOT
QUESTION_TEXT: Match each prompting technique characteristic with its corresponding technique.
**Characteristics**
A. Provides a single example to guide model behavior
B. Offers multiple examples to establish a consistent pattern
C. Instructs the model without any examples provided
**Techniques**
1. Few-shot prompting
2. Zero-shot prompting
3. One-shot prompting
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Apply prompting techniques based on their characteristics
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 3a96f36c-d390-4528-901e-de0c1ce46f97
OPTION_1: A-3, B-1, C-2
OPTION_2_ID: 7485bdba-d485-4d06-879f-5bb555c29698
OPTION_2: A-1, B-3, C-2
OPTION_3_ID: af6b7d0c-777b-4dd0-a9a4-ea4567991145
OPTION_3: A-2, B-1, C-3
OPTION_4_ID: 90237203-a512-42b7-8818-9edc1896ab0d
OPTION_4: A-3, B-2, C-1
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. One-shot prompting provides a single example (A-3), few-shot prompting offers multiple examples (B-1), and zero-shot prompting instructs without examples (C-2).
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Chain-of-Thought
CONCEPT: applying_chain_of_thought
QUESTION_ID: d86a8d49-94a8-4a6b-b173-da489ed361f0
QUESTION_KEY: Q005_APPLY_COT_v2
BASE_QUESTION_KEYS: Q005_APPLY_COT
QUESTION_TEXT: When should you use Chain-of-Thought prompting instead of Zero-shot prompting?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_chain_of_thought
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 039725ee-5382-4e78-abe3-d08c47c46cd6
OPTION_1: When you need a quick response to a straightforward task
OPTION_2_ID: 34ed8949-2ca0-4e40-a699-4fa05a90bc5e
OPTION_2: When the task requires multi-step thinking and careful explanations
OPTION_3_ID: fd3c6a24-d277-4808-a4fb-700bbaf45a02
OPTION_3: When the AI has seen similar examples during training
OPTION_4_ID: f2cafc26-fd10-46b0-95ca-6ba5b3ff3609
OPTION_4: When you need to classify content into predefined categories
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. Chain-of-Thought is best for tasks requiring multi-step thinking and careful explanations, as it breaks complex problems into smaller logical steps and guides the LLM to produce reasoning steps before giving the final answer.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Chain-of-Thought
CONCEPT: applying_chain_of_thought
QUESTION_ID: 975f1bbf-5334-45e5-9fd9-20730ae04df9
QUESTION_KEY: Q005_APPLY_COT_fill
BASE_QUESTION_KEYS: Q005_APPLY_COT
QUESTION_TEXT: Chain-of-Thought prompting enhances LLM output particularly for \_\_\_\_\_\_\_ involving multi-step reasoning and logical problem-solving.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_chain_of_thought
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 622e0833-16a9-4ae2-be8b-f8ea26405248
OPTION_1: complex tasks
OPTION_2_ID: 5e1446cf-1767-47a9-8a72-02ccbbee2157
OPTION_2: creative content generation
OPTION_3_ID: d73c8c40-e708-44ca-9bda-040ae05fd3e4
OPTION_3: factual recall questions
OPTION_4_ID: 0b2bd8f1-8ced-4cdc-8e8c-72ce559cfeb2
OPTION_4: binary classification problems
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. The reading material states that Chain-of-Thought "enhances the output of large language models (LLMs), particularly for complex tasks involving multi-step reasoning."
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: Chain-of-Thought Prompting Application
QUESTION_ID: 6ce72ab1-8c9b-4c5f-aa1e-c1d9c9d87193
QUESTION_KEY: Q005_APPLY_COT_tf_true
BASE_QUESTION_KEYS: Q005_APPLY_COT
QUESTION_TEXT: A student needs to solve a multi-step math problem. Using Chain-of-Thought prompting, the model can show each calculation step before providing the final answer. Does this approach help prevent the model from skipping steps or guessing?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Apply Chain-of-Thought prompting to complex reasoning tasks
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: fd31adef-aa09-4385-8d23-9edfafe042bd
OPTION_1: True
OPTION_2_ID: 5e1fdb85-bb79-4b61-89e6-48c89852a8ac
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Chain-of-Thought prompting guides the model to produce reasoning steps before the final answer, which helps prevent skipping steps or guessing on complex problems.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: When to Use Chain-of-Thought Prompting
QUESTION_ID: bc803f8c-5816-48c7-a70e-e7abdf525f67
QUESTION_KEY: Q005_APPLY_COT_tf_false
BASE_QUESTION_KEYS: Q005_APPLY_COT
QUESTION_TEXT: Chain-of-Thought prompting is the most efficient technique for simple tasks like classifying a single review as positive or negative.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Distinguish appropriate use cases for Chain-of-Thought prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 9ee14a63-05db-4d91-84aa-6785292207e3
OPTION_1: True
OPTION_2_ID: 1aa143b9-acb1-429a-8053-1cdef064ad34
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. Chain-of-Thought is designed for complex tasks involving multi-step reasoning, not simple straightforward tasks. Zero-shot or one-shot prompting is more appropriate for simple classification tasks.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: Chain-of-Thought Prompting Characteristics
QUESTION_ID: c3188c24-a16f-4333-a258-b0dfb25cbd49
QUESTION_KEY: Q005_APPLY_COT_sb_two
BASE_QUESTION_KEYS: Q005_APPLY_COT
QUESTION_TEXT: Statement I: Chain-of-Thought prompting guides the model to produce reasoning steps before providing the final answer. Statement II: Chain-of-Thought prompting is designed specifically for simple factual recall tasks.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the purpose and appropriate use cases for Chain-of-Thought prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: dd2cc222-537c-4115-8ab8-57cbb7dc2eb5
OPTION_1: Only Statement I is correct
OPTION_2_ID: 46ea817f-aced-4ec1-a550-05b10f3964f1
OPTION_2: Only Statement II is correct
OPTION_3_ID: e804379c-23c6-49e6-b548-0ae3a228179a
OPTION_3: Both Statement I and Statement II are correct
OPTION_4_ID: 52f5224e-a6cb-4e23-aad6-a7f86509f44e
OPTION_4: Neither Statement I nor Statement II is correct
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Statement I is true—Chain-of-Thought guides step-by-step reasoning before the final answer. Statement II is false—Chain-of-Thought is designed for complex tasks requiring multi-step reasoning, not simple factual recall.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Chain-of-Thought
CONCEPT: applying_chain_of_thought
QUESTION_ID: 2fcf592a-de72-4c27-8061-1d006ad74f77
QUESTION_KEY: Q005_APPLY_COT_multi
BASE_QUESTION_KEYS: Q005_APPLY_COT
QUESTION_TEXT: Which of the following are valid approaches to implementing Chain-of-Thought prompting? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: applying_chain_of_thought
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 90ff7b15-fd05-4293-9545-accfab1e25ca
OPTION_1: Zero-Shot CoT, which includes a reasoning phrase without providing examples
OPTION_2_ID: bf850f4f-19e9-4857-8028-883e6c8f0e72
OPTION_2: Few-Shot CoT, which provides the model with examples of reasoning steps
OPTION_3_ID: 92abe5ea-7ea9-445a-ad65-cc0ee8b408ad
OPTION_3: Automatic CoT, which is one of the ways to do CoT prompting
OPTION_4_ID: 9bb76c24-b242-46f6-a663-b44479a5394b
OPTION_4: Providing only the final answer without showing any intermediate steps
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_3
EXPLANATION: OPTIONS 1, 2, and 3 are correct. The reading material lists "Zero Shot CoT," "Few Shot CoT," and "Automatic CoT" as valid ways to do Chain-of-Thought prompting. OPTION_4 is incorrect because Chain-of-Thought specifically requires showing reasoning steps before the final answer.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: Chain-of-Thought Prompting Definition
QUESTION_ID: 9f987341-1379-4f92-bdc6-4154dde2f441
QUESTION_KEY: Q005_APPLY_COT_all
BASE_QUESTION_KEYS: Q005_APPLY_COT
QUESTION_TEXT: Which of the following statements about Chain-of-Thought prompting are accurate?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the characteristics and implementations of Chain-of-Thought prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 6a137b17-4b4d-4052-b30c-c0056c5dae74
OPTION_1: It guides the LLM to produce reasoning steps before the final answer
OPTION_2_ID: 4c40a9bd-b9a9-4ce0-a544-36e5c7852162
OPTION_2: It is particularly effective for complex tasks involving multi-step reasoning
OPTION_3_ID: 87f82c17-a8ef-4a05-aef4-9561a494e8e5
OPTION_3: It can be implemented using Zero-Shot, Few-Shot, and Self-consistency approaches
OPTION_4_ID: 7c836896-4886-4532-9404-08220fc63a83
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. All three statements are accurate. Chain-of-Thought guides step-by-step thinking, is designed for complex multi-step tasks, and can be implemented through multiple approaches including Zero-Shot CoT, Few-Shot CoT, and Self-consistency CoT.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: When to Use Chain-of-Thought Prompting
QUESTION_ID: 19a0c555-8231-478a-b7f7-480759391431
QUESTION_KEY: Q005_APPLY_COT_none
BASE_QUESTION_KEYS: Q005_APPLY_COT
QUESTION_TEXT: A company needs to extract a single fact from a document, such as finding a customer's email address. Which of the following best explains why Chain-of-Thought prompting would be unnecessary for this task?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Analyze task complexity to determine when Chain-of-Thought prompting is appropriate
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 2021f885-c646-413c-a3e0-4fbf7bded3b7
OPTION_1: The task does not require multi-step reasoning or complex problem-solving
OPTION_2_ID: 82037c38-1a1e-4820-b621-ed07283ef218
OPTION_2: Chain-of-Thought prompting is incompatible with factual information extraction
OPTION_3_ID: b01a1091-4463-435d-b577-01dc61860587
OPTION_3: The model cannot process simple retrieval tasks with step-by-step reasoning
OPTION_4_ID: c7d46a35-9a9a-4092-b4a4-5f2eef9d8d59
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Chain-of-Thought prompting is designed for complex tasks requiring multi-step reasoning. Simple fact extraction does not require intermediate reasoning steps, making zero-shot or one-shot prompting more appropriate.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Prompting Techniques
CONCEPT: Matching Chain-of-Thought Implementations
QUESTION_ID: 69bfd606-8bb9-41cc-a7f3-87e261b5f20d
QUESTION_KEY: Q005_APPLY_COT_match
BASE_QUESTION_KEYS: Q005_APPLY_COT
QUESTION_TEXT: Match each Chain-of-Thought implementation approach with its defining characteristic.
**Approaches**
A. Zero-Shot CoT
B. Few-Shot CoT
C. Self-consistency CoT
**Characteristics**
1. Provides the model with multiple examples of reasoning steps
2. Includes a reasoning phrase without providing any examples
3. Generates multiple reasoning paths to improve answer consistency
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Apply Chain-of-Thought implementations to their characteristics
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 21df8434-2e87-4bf6-91bf-4685c79cc4dd
OPTION_1: A-2, B-1, C-3
OPTION_2_ID: b847de6d-369e-4e2b-979e-8ae92b6824ad
OPTION_2: A-1, B-2, C-3
OPTION_3_ID: 8bf54c2b-99f6-45d0-9b11-3a6f39011057
OPTION_3: A-3, B-2, C-1
OPTION_4_ID: 51432c70-6dab-420f-886f-d795a8f18dd5
OPTION_4: A-2, B-3, C-1
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Zero-Shot CoT (A) includes a reasoning phrase without examples (2), Few-Shot CoT (B) provides multiple examples of reasoning steps (1), and Self-consistency CoT (C) generates multiple reasoning paths to improve consistency (3).
BLOOM_LEVEL: APPLY
-END-
TOPIC: LLM Limitations
SUB_TOPIC: Knowledge Cutoff
CONCEPT: recognizing_knowledge_cutoff_limitation
QUESTION_ID: 22dbc65a-3711-4d16-835a-5f0d762e2e06
QUESTION_KEY: Q006_RECOGNIZE_CUTOFF_v2
BASE_QUESTION_KEYS: Q006_RECOGNIZE_CUTOFF
QUESTION_TEXT: Why might an LLM be unable to provide information about recent events without web search capabilities?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognizing_knowledge_cutoff_limitation
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: f655340f-0d57-462d-bd97-0a47e03a22d1
OPTION_1: Because the model's training data only extends to a specific date in the past
OPTION_2_ID: eec51c73-d550-4e27-814b-6e5cd85c7e9a
OPTION_2: Because the model deliberately filters out current information for security reasons
OPTION_3_ID: 14164a4d-3dbd-4d4f-ab78-3832c6e744cc
OPTION_3: Because recent events are too complex for language models to understand
OPTION_4_ID: 58ee9662-0506-45c1-b1dc-38309fe40eba
OPTION_4: Because the model requires special hardware to access real-time information
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because LLMs have a knowledge cutoff date—they are trained on data up to a certain date and do not know anything that happened after that date by default, which prevents them from providing information about recent events unless enhanced with web search.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LLM Limitations
SUB_TOPIC: Knowledge Cutoff
CONCEPT: recognizing_knowledge_cutoff_limitation
QUESTION_ID: e4aad7cd-9ac0-4d22-b08b-956e12c6199e
QUESTION_KEY: Q006_RECOGNIZE_CUTOFF_fill
BASE_QUESTION_KEYS: Q006_RECOGNIZE_CUTOFF
QUESTION_TEXT: An LLM's \_\_\_\_\_\_\_ refers to the date up to which it was trained and beyond which it has no knowledge of events or information.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognizing_knowledge_cutoff_limitation
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 89852d15-a5f8-47f0-b69a-347354bc6bf6
OPTION_1: knowledge cutoff
OPTION_2_ID: b675fceb-9473-4d6e-8f10-219ea3000faf
OPTION_2: training limit
OPTION_3_ID: f21da859-09ad-4f75-9d65-215086bab90b
OPTION_3: data boundary
OPTION_4_ID: 03b65f29-35a3-4866-b8a0-3aca00045513
OPTION_4: information threshold
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the reading material specifically uses the term "knowledge cutoff" to describe the date up to which an LLM has been trained and beyond which it does not know anything by default.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LLM Limitations
SUB_TOPIC: Knowledge Cutoff
CONCEPT: recognizing_knowledge_cutoff_limitation
QUESTION_ID: a6f474c6-ffe9-4c86-b7da-4c81bf7728b9
QUESTION_KEY: Q006_RECOGNIZE_CUTOFF_tf_true
BASE_QUESTION_KEYS: Q006_RECOGNIZE_CUTOFF
QUESTION_TEXT: LLMs are trained on data up to a certain date and do not know anything that happened after that date by default.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognizing_knowledge_cutoff_limitation
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: de08f7c4-88b1-4238-836a-c7b0b0294c5f
OPTION_1: True
OPTION_2_ID: 1607f7fe-726d-4517-8e71-c85e98f12927
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the reading material explicitly states that LLMs are trained on data up to a certain date called the knowledge cutoff and they do not know anything that happened after that date by default.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LLM Limitations
SUB_TOPIC: Knowledge Cutoff
CONCEPT: recognizing_knowledge_cutoff_limitation
QUESTION_ID: 6d8f1895-dd58-487b-abed-3272e506b817
QUESTION_KEY: Q006_RECOGNIZE_CUTOFF_tf_false
BASE_QUESTION_KEYS: Q006_RECOGNIZE_CUTOFF
QUESTION_TEXT: All recent LLMs have unlimited access to current information without any need for web search capabilities.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognizing_knowledge_cutoff_limitation
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 7c9ff9db-a374-4bb6-8d3e-a58d83e315c3
OPTION_1: True
OPTION_2_ID: b7228ce7-71d6-4c12-a97b-dcaa7efdc8a5
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct because the reading material indicates that LLMs have a knowledge cutoff limitation and do not know anything after their training date by default. The material also notes that recent LLMs are being enhanced with web search abilities, implying they do not inherently have unlimited current information access.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LLM Limitations
SUB_TOPIC: Knowledge Cutoff
CONCEPT: recognizing_knowledge_cutoff_limitation
QUESTION_ID: 9b5ff4cc-c825-4108-be79-055c823976c3
QUESTION_KEY: Q006_RECOGNIZE_CUTOFF_sb_two
BASE_QUESTION_KEYS: Q006_RECOGNIZE_CUTOFF
QUESTION_TEXT: Statement I: A knowledge cutoff is a date limit on the training data of an LLM. Statement II: Most recent LLMs are being enhanced with the ability to search the web in real-time to overcome the knowledge cutoff limitation.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognizing_knowledge_cutoff_limitation
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: d2b190ca-ada7-4c8e-b67a-279ffb30d09e
OPTION_1: Only Statement I
OPTION_2_ID: 607661c2-b843-4c13-8176-8faa6e71559d
OPTION_2: Only Statement II
OPTION_3_ID: b6cb6c97-9cfd-4d09-b091-d07bde6f7aa0
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: e63a1f29-f4a6-47bf-98a6-fcd5f24ca1cb
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_3
EXPLANATION: OPTION_3 is correct because both statements are supported by the reading material. Statement I accurately describes the knowledge cutoff as a date limit on training data, and Statement II is directly stated in the material: "Most of the recent LLMs are being enhanced with the ability to search the web in real-time."
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LLM Limitations
SUB_TOPIC: Knowledge Cutoff
CONCEPT: recognizing_knowledge_cutoff_limitation
QUESTION_ID: 8fa78a34-dfc9-4ec8-b137-baac1cc717e5
QUESTION_KEY: Q006_RECOGNIZE_CUTOFF_multi
BASE_QUESTION_KEYS: Q006_RECOGNIZE_CUTOFF
QUESTION_TEXT: Which of the following accurately describe the knowledge cutoff limitation of LLMs? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: recognizing_knowledge_cutoff_limitation
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 07bea893-73e1-483a-854b-de429f83bebb
OPTION_1: LLMs are trained on data up to a specific date
OPTION_2_ID: 42bef537-ce46-4fcc-a4d9-bdb5afbaf421
OPTION_2: LLMs cannot provide information about events after their training date by default
OPTION_3_ID: 1dcfb61f-9405-4777-8e3f-64b44951d219
OPTION_3: Web search enhancement can help overcome the knowledge cutoff limitation
OPTION_4_ID: 5907cd77-db2f-42e8-8fb9-4eeb25aeb46a
OPTION_4: Knowledge cutoff refers to the maximum number of words an LLM can process
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_3
EXPLANATION: OPTION_1, OPTION_2, and OPTION_3 are correct because the reading material states that LLMs are trained on data up to a certain date, do not know anything after that date by default, and that recent LLMs are being enhanced with web search to overcome this limitation. OPTION_4 is incorrect because knowledge cutoff refers to a date limit, not a word processing limit.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: Knowledge Cutoff Definition
QUESTION_ID: d8784569-2723-4254-b98f-1011daaca8b0
QUESTION_KEY: Q006_RECOGNIZE_CUTOFF_all
BASE_QUESTION_KEYS: Q006_RECOGNIZE_CUTOFF
QUESTION_TEXT: Which of the following correctly describes LLM knowledge cutoff?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the knowledge cutoff limitation of LLMs
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 1c408244-deff-4e1e-8f6e-b4af71625a74
OPTION_1: LLMs have a training date limit beyond which they lack knowledge
OPTION_2_ID: 13715d87-9312-4c34-b751-da7aeef54d21
OPTION_2: Knowledge cutoff prevents LLMs from knowing about events after their training date
OPTION_3_ID: 90130ca5-376a-4ef4-912b-aacf1c3fd7d9
OPTION_3: Web search enhancements can help LLMs access information beyond their knowledge cutoff
OPTION_4_ID: e5cc166a-366d-4968-99f2-bd71425038f6
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. All three statements are fully supported by the reading material. LLMs are trained up to a specific date, they lack knowledge of events after that date by default, and recent LLMs are enhanced with web search to overcome this limitation.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: Knowledge Cutoff vs. Other Limitations
QUESTION_ID: 8085e74e-54ec-486b-8ef9-80459e053b16
QUESTION_KEY: Q006_RECOGNIZE_CUTOFF_none
BASE_QUESTION_KEYS: Q006_RECOGNIZE_CUTOFF
QUESTION_TEXT: Which of the following is a characteristic of LLM knowledge cutoff?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Distinguish knowledge cutoff from other LLM limitations
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 5987e415-a3a4-4c2b-bf68-f7f8944985ce
OPTION_1: It limits the number of words an LLM can process in a single response
OPTION_2_ID: 2bc5391d-309a-461f-a376-79dffdbd7c71
OPTION_2: It refers to a date limit on the training data used to build the LLM
OPTION_3_ID: 490dd533-6530-434c-89c7-a85fc1728bf2
OPTION_3: It prevents an LLM from generating creative content
OPTION_4_ID: d0ceaffe-5a9f-4048-9e78-24123bbd4445
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. Knowledge cutoff refers to a date limit on training data, not word processing limits or creative content restrictions. The reading material defines it specifically as the date up to which an LLM was trained.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: Matching LLM Limitations
QUESTION_ID: 1ea22e16-47ce-4df2-9563-b0382860ef55
QUESTION_KEY: Q006_RECOGNIZE_CUTOFF_match
BASE_QUESTION_KEYS: Q006_RECOGNIZE_CUTOFF
QUESTION_TEXT: Match each LLM limitation with its correct description.
**Limitations**
A. Knowledge Cutoff
B. Hallucination
C. Passive Nature
**Descriptions**
1. LLM generates incorrect information not supported by facts
2. LLM only responds when given a prompt or command
3. LLM trained on data up to a specific date and lacks knowledge beyond it
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Recognize and distinguish between LLM limitations
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 7c0a6463-228d-40aa-82dc-d5d987b7148d
OPTION_1: A-3, B-1, C-2
OPTION_2_ID: 31e48e77-258e-4f45-ae19-3db73bfff3d0
OPTION_2: A-1, B-2, C-3
OPTION_3_ID: 41896b21-639a-4bfe-8484-db7c6c35b73f
OPTION_3: A-2, B-3, C-1
OPTION_4_ID: 47550ea6-c055-440f-a0b7-5db36360e94b
OPTION_4: A-3, B-2, C-1
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Knowledge Cutoff (A) matches description 3 (trained on data up to a specific date), Hallucination (B) matches description 1 (generates incorrect information), and Passive Nature (C) matches description 2 (only responds when prompted).
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LLM Limitations
SUB_TOPIC: Hallucination
CONCEPT: recognizing_hallucination_limitation
QUESTION_ID: 1621ffa6-3040-4771-b88e-b7bfee6cf298
QUESTION_KEY: Q007_RECOGNIZE_HALLUCINATION_v2
BASE_QUESTION_KEYS: Q007_RECOGNIZE_HALLUCINATION
QUESTION_TEXT: Which of the following best describes when an LLM experiences hallucination?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognizing_hallucination_limitation
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 2728479b-f5ae-4b6f-ac86-6a373815fded
OPTION_1: When the model produces information that contradicts facts or the provided input
OPTION_2_ID: 9ae5d77a-7ba4-4a90-8c48-fa3596b6bcee
OPTION_2: When the model takes independent actions without being prompted by a user
OPTION_3_ID: 5e377a33-f3de-4fd0-9e00-8310fa92fe6f
OPTION_3: When the model lacks training data beyond a specific date
OPTION_4_ID: 978b5937-427c-4e1b-8a8a-374bcb3b04f9
OPTION_4: When the model refuses to answer questions on unfamiliar topics
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Hallucination occurs when an AI generates incorrect or confusing information that does not match the facts or the given input. The other options describe different LLM limitations: passivity, knowledge cutoff, and domain restrictions respectively.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: Hallucination Definition
QUESTION_ID: cb26b99d-f461-4162-9601-a21550132eed
QUESTION_KEY: Q007_RECOGNIZE_HALLUCINATION_fill
BASE_QUESTION_KEYS: Q007_RECOGNIZE_HALLUCINATION
QUESTION_TEXT: Hallucination in large language models refers to when an AI \_\_\_\_\_\_ information that is not supported by facts or the given input.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the definition of hallucination in LLMs
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: bc03e486-051d-4a41-9772-eb08a7a46e5d
OPTION_1: produces incorrect or confusing
OPTION_2_ID: bd1741fc-dbfc-49a4-b63c-f90cc07d58f8
OPTION_2: accurately summarizes and verifies
OPTION_3_ID: 6930ee49-6c42-4695-b259-82417bcaf9ab
OPTION_3: efficiently processes and retrieves
OPTION_4_ID: acde7940-255b-4cef-878a-212617dad13f
OPTION_4: selectively filters and rejects
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. The blank should be filled with "produces incorrect or confusing" because hallucination is defined as the model generating wrong or confusing information that does not match facts or the given input.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: Hallucination Limitation
QUESTION_ID: a970094a-439e-41fd-bfd3-5d0e22cf3d5d
QUESTION_KEY: Q007_RECOGNIZE_HALLUCINATION_tf_true
BASE_QUESTION_KEYS: Q007_RECOGNIZE_HALLUCINATION
QUESTION_TEXT: An LLM generates a detailed response about a historical event, but the information contradicts well-documented facts. This is an example of hallucination. Is this statement accurate?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Recognize hallucination in LLM outputs
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 8626de59-0823-4173-85f1-fd57e3a795da
OPTION_1: True
OPTION_2_ID: 462818e6-d1df-47eb-b001-7414d15fe4cf
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. This is an accurate example of hallucination, which occurs when an LLM produces wrong or confusing information that does not match facts or the given input.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LLM Limitations
SUB_TOPIC: Hallucination
CONCEPT: recognizing_hallucination_limitation
QUESTION_ID: 627695b5-a4f1-4638-9fa6-d721b795e8a4
QUESTION_KEY: Q007_RECOGNIZE_HALLUCINATION_tf_false
BASE_QUESTION_KEYS: Q007_RECOGNIZE_HALLUCINATION
QUESTION_TEXT: Hallucination occurs when an LLM refuses to answer questions that fall outside its specialized domain or training data.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognizing_hallucination_limitation
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 26440894-c43d-4a9d-81e5-98c012ffb8a8
OPTION_1: True
OPTION_2_ID: 8875c993-1090-4256-bdca-dd903c3d1956
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. This statement is false. Hallucination is the generation of incorrect or confusing information, not the refusal to answer questions. Refusing to answer outside one's domain is a different limitation, not hallucination.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: Hallucination vs. Knowledge Cutoff
QUESTION_ID: 2f44fb65-0130-47aa-ae68-3c736fee2229
QUESTION_KEY: Q007_RECOGNIZE_HALLUCINATION_sb_two
BASE_QUESTION_KEYS: Q007_RECOGNIZE_HALLUCINATION
QUESTION_TEXT: Statement I: Hallucination is when an LLM generates incorrect information that does not match facts or given input. Statement II: Hallucination occurs when an LLM lacks information because it was trained only up to a specific date.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Distinguish hallucination from other LLM limitations
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 7b5df4ee-027f-4b16-bd34-e38706d537c9
OPTION_1: Only Statement I is correct
OPTION_2_ID: 823203eb-c3fb-4a72-b181-9b0560eb5f04
OPTION_2: Only Statement II is correct
OPTION_3_ID: 15a7e1f2-6857-43d1-9523-c3241fac3973
OPTION_3: Both Statement I and Statement II are correct
OPTION_4_ID: 82c73cc1-d751-405b-9cec-7faa68aeca0d
OPTION_4: Neither Statement I nor Statement II is correct
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Statement I accurately defines hallucination as the generation of incorrect information. Statement II describes knowledge cutoff, which is a separate LLM limitation, not hallucination.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LLM Limitations
SUB_TOPIC: Hallucination
CONCEPT: recognizing_hallucination_limitation
QUESTION_ID: 3b309f2c-3787-4226-a526-c36ad508271c
QUESTION_KEY: Q007_RECOGNIZE_HALLUCINATION_multi
BASE_QUESTION_KEYS: Q007_RECOGNIZE_HALLUCINATION
QUESTION_TEXT: Which of the following are characteristics of hallucination in large language models? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: recognizing_hallucination_limitation
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: aa7e7664-760d-46b2-a207-55fac5c4e90b
OPTION_1: The model produces information that contradicts factual accuracy
OPTION_2_ID: 3b905f99-8f39-4961-8851-59198fae2ba2
OPTION_2: The model generates content that does not match the given input
OPTION_3_ID: 5e863639-a813-46dc-a41e-3560d31c7f7d
OPTION_3: The model refuses to process questions outside its training domain
OPTION_4_ID: 8b33091d-93d3-4543-84d7-1ff21965b3bc
OPTION_4: The model generates confusing information without factual basis
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_4
EXPLANATION: OPTION_1, OPTION_2, and OPTION_4 are correct. These all describe hallucination as defined in the material: the generation of incorrect or confusing information that does not match facts or the given input. OPTION_3 describes a different limitation and is not a characteristic of hallucination.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: Hallucination Definition
QUESTION_ID: 401bc9be-f2b0-492f-9aa2-b9bc26d38af3
QUESTION_KEY: Q007_RECOGNIZE_HALLUCINATION_all
BASE_QUESTION_KEYS: Q007_RECOGNIZE_HALLUCINATION
QUESTION_TEXT: Which of the following statements correctly describe hallucination in LLMs?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand hallucination as an LLM limitation
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: ae0b30ad-289a-4456-b26e-c82e5ae79e6b
OPTION_1: Hallucination is when an AI produces wrong information that does not match facts
OPTION_2_ID: 4e8e543d-8a85-4b80-8155-ce2ec92161ef
OPTION_2: Hallucination involves generating confusing information inconsistent with given input
OPTION_3_ID: 1aa0cc48-8027-47ea-a5d5-1584458fecd3
OPTION_3: Hallucination is a limitation where the model creates inaccurate or misleading content
OPTION_4_ID: df6cd6fc-3425-4355-99b2-a619ee967298
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. All three statements are complete and independently accurate descriptions of hallucination. Each statement describes a distinct aspect of how hallucination manifests in LLM outputs.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LLM Limitations
SUB_TOPIC: Hallucination
CONCEPT: recognizing_hallucination_limitation
QUESTION_ID: 54a1dae8-c8ae-49a6-a7cf-6af1406d7f3e
QUESTION_KEY: Q007_RECOGNIZE_HALLUCINATION_none
BASE_QUESTION_KEYS: Q007_RECOGNIZE_HALLUCINATION
QUESTION_TEXT: Which of the following is a characteristic of hallucination in large language models?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognizing_hallucination_limitation
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 67be4c15-8d58-4ca7-bd97-7e0bab9381a9
OPTION_1: The model automatically performs actions without user prompts
OPTION_2_ID: a2c9232e-46c4-45ee-bb4a-4bd8fc6554c9
OPTION_2: The model lacks information about events after its training date
OPTION_3_ID: 3a6e29f0-0c1f-4ad4-aed4-1e518c1e0191
OPTION_3: The model repeats identical responses in succession
OPTION_4_ID: 0285a209-dc8c-415b-9b94-a67c6b009855
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. None of the preceding options describe hallucination. OPTION_1 describes passivity, OPTION_2 describes knowledge cutoff, and OPTION_3 describes repetition. Hallucination is specifically the generation of incorrect or confusing information that does not match facts or the given input.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: Matching LLM Limitations
QUESTION_ID: 246f96e5-4fb3-47a8-8e34-78cae34b161b
QUESTION_KEY: Q007_RECOGNIZE_HALLUCINATION_match
BASE_QUESTION_KEYS: Q007_RECOGNIZE_HALLUCINATION
QUESTION_TEXT: Match each LLM limitation with its correct description.
**Limitations**
A. Hallucination
B. Knowledge Cutoff
C. Passive Nature
**Descriptions**
1. LLM only responds when given a prompt
2. LLM generates incorrect information not supported by facts
3. LLM lacks information beyond its training date
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Recognize and distinguish between LLM limitations
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 8154b69e-1874-40be-9926-2329967fa0a4
OPTION_1: A-2, B-3, C-1
OPTION_2_ID: 73341527-7cc2-4250-bbb6-49e5c3a7c925
OPTION_2: A-1, B-2, C-3
OPTION_3_ID: c70f0956-0d4c-4121-923c-1be41a5f81af
OPTION_3: A-3, B-1, C-2
OPTION_4_ID: a0e60549-a63e-440e-b58c-05eeca4f9fb9
OPTION_4: A-2, B-1, C-3
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Hallucination (A) matches description 2 (generates incorrect information), Knowledge Cutoff (B) matches description 3 (lacks information beyond training date), and Passive Nature (C) matches description 1 (only responds when prompted).
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering and LLM Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: recognizing_llm_passivity
QUESTION_ID: 58f6aaf3-e5b2-4710-9191-7d760648cdee
QUESTION_KEY: Q008_RECOGNIZE_PASSIVITY_v2
BASE_QUESTION_KEYS: Q008_RECOGNIZE_PASSIVITY
QUESTION_TEXT: Which of the following best describes why LLMs cannot independently apply for jobs on behalf of a user?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognize_llm_passivity
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 879de9ec-8cf8-4d48-9398-ed59976ffe08
OPTION_1: Because LLMs are passive and only respond to prompts, not take actions on their own
OPTION_2_ID: 176eb8e3-cdce-41c6-b312-8b7343625693
OPTION_2: Because LLMs lack the knowledge to understand job requirements
OPTION_3_ID: bb73a165-d481-40ac-904e-82f77e12cca9
OPTION_3: Because LLMs have a knowledge cutoff and don't know current job postings
OPTION_4_ID: 9eb3c59c-71bf-4db0-aa8d-37c2c3ce1bac
OPTION_4: Because LLMs cannot generate text fast enough for real-time job applications
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. LLMs are passive systems that only respond when given a prompt and cannot take actions on their own, which means they cannot independently apply for jobs or perform tasks without user instruction.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering and LLM Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: recognizing_llm_passivity
QUESTION_ID: 7677bb1e-b6c9-44ff-ab73-9fa85c82a3e1
QUESTION_KEY: Q008_RECOGNIZE_PASSIVITY_fill
BASE_QUESTION_KEYS: Q008_RECOGNIZE_PASSIVITY
QUESTION_TEXT: LLMs are \_\_\_\_\_\_\_ systems that only respond when given a prompt and cannot perform actions without explicit user instruction.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognize_llm_passivity
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 671d14f0-60e1-4a86-9e96-c6c878342d36
OPTION_1: passive
OPTION_2_ID: 80aea89c-dbf4-40ae-be67-2a7e9e6e2dff
OPTION_2: reactive
OPTION_3_ID: 18e1ca66-f249-40ae-8fa2-cec66e16aed2
OPTION_3: independent
OPTION_4_ID: ed269ad9-2cd6-4f01-a763-ab95bb5f00c9
OPTION_4: autonomous
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. The reading material explicitly states that LLMs are passive, meaning they do not take actions on their own and only respond when given a prompt or command.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering and LLM Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: recognizing_llm_passivity
QUESTION_ID: 01ad35c2-d8cf-4494-9bc5-902cdba4b785
QUESTION_KEY: Q008_RECOGNIZE_PASSIVITY_tf_true
BASE_QUESTION_KEYS: Q008_RECOGNIZE_PASSIVITY
QUESTION_TEXT: LLMs can only respond when given a prompt and cannot take actions on their own.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognize_llm_passivity
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: fd354421-b9c9-4181-b6fc-de6136bb159e
OPTION_1: True
OPTION_2_ID: 56802ede-d1fe-49d2-9eda-def9a845fd6b
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. This statement is true according to the reading material, which defines LLM passivity as the inability to take actions independently; they only respond when prompted.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering and LLM Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: recognizing_llm_passivity
QUESTION_ID: b9d57a68-3892-4164-a6be-e3c9939656fa
QUESTION_KEY: Q008_RECOGNIZE_PASSIVITY_tf_false
BASE_QUESTION_KEYS: Q008_RECOGNIZE_PASSIVITY
QUESTION_TEXT: LLMs can independently send emails and apply to jobs without receiving any user prompt or instruction.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognize_llm_passivity
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 6ce04c94-306d-439c-b9cb-0eed5494682b
OPTION_1: True
OPTION_2_ID: 8009b62e-3995-462f-a5f6-e69aa9fe5e67
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. This statement is false. The reading material explicitly states that LLMs are passive and cannot take actions on their own; they only respond when given a prompt.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: LLM Passivity
QUESTION_ID: 0e083389-0c9b-4081-8f6c-ab0d2fe8e121
QUESTION_KEY: Q008_RECOGNIZE_PASSIVITY_sb_two
BASE_QUESTION_KEYS: Q008_RECOGNIZE_PASSIVITY
QUESTION_TEXT: Statement I: LLMs can initiate actions independently without user input. Statement II: LLMs only respond when given a prompt or command by a user.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the passive nature of LLMs
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 7e0a932d-fd1d-4be6-823a-9d491a5e48e1
OPTION_1: Only Statement I is correct
OPTION_2_ID: 277c5121-dbfd-409a-8a4d-7a851e26c4c2
OPTION_2: Only Statement II is correct
OPTION_3_ID: 24a4d1cd-0e56-4429-9e58-8b9d9966b020
OPTION_3: Both Statement I and Statement II are correct
OPTION_4_ID: bae8ebaf-84af-444e-b6fb-4df118a6a319
OPTION_4: Neither Statement I nor Statement II is correct
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. Statement I is false because LLMs cannot initiate actions independently. Statement II is true because the reading material defines LLM passivity as the characteristic that LLMs only respond when given a prompt or command.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering and LLM Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: recognizing_llm_passivity
QUESTION_ID: e442c57e-e1e2-440d-860b-4c393041d1cb
QUESTION_KEY: Q008_RECOGNIZE_PASSIVITY_multi
BASE_QUESTION_KEYS: Q008_RECOGNIZE_PASSIVITY
QUESTION_TEXT: Which of the following statements accurately describe LLM passivity? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: recognize_llm_passivity
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 27559bd3-5c99-4aee-ba41-47180b65f395
OPTION_1: LLMs do not take actions on their own
OPTION_2_ID: 84473bda-3b24-4479-b758-4c56d589a21b
OPTION_2: LLMs only respond when given a prompt or command
OPTION_3_ID: f64b91fd-b5b1-4b04-8f23-4c15af16905c
OPTION_3: LLMs cannot send emails or apply to jobs independently
OPTION_4_ID: 1acc41ae-e69e-4a64-83d7-94b2bffa1931
OPTION_4: LLMs generate text faster than other AI systems
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_3
EXPLANATION: OPTION_1, OPTION_2, and OPTION_3 are correct. All three accurately describe LLM passivity as defined in the reading material. OPTION_4 is incorrect because it relates to processing speed, not passivity.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: LLM Passivity Definition
QUESTION_ID: c361ded8-6a36-4c6b-8366-dcd748ce5a85
QUESTION_KEY: Q008_RECOGNIZE_PASSIVITY_all
BASE_QUESTION_KEYS: Q008_RECOGNIZE_PASSIVITY
QUESTION_TEXT: Which of the following correctly characterizes LLM passivity?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the passive nature of LLMs
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 0afa573c-452e-416f-8eda-8f98322db81f
OPTION_1: LLMs do not take actions on their own
OPTION_2_ID: 38d36eec-7225-41f9-b3f0-f14d11cf2f0e
OPTION_2: LLMs only respond when given a prompt or command
OPTION_3_ID: 4d09b119-718e-4da8-8491-39bf9e7665b6
OPTION_3: LLMs cannot independently perform tasks without user instruction
OPTION_4_ID: 191e08f4-db6d-4928-adae-aad9270052d4
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. All three statements are complete and independently accurate descriptions of LLM passivity. Each statement describes a distinct aspect of how LLMs are passive systems.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering and LLM Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: recognizing_llm_passivity
QUESTION_ID: 1556d4b4-a8ce-4196-9826-89b5bdfc96d5
QUESTION_KEY: Q008_RECOGNIZE_PASSIVITY_none
BASE_QUESTION_KEYS: Q008_RECOGNIZE_PASSIVITY
QUESTION_TEXT: Which of the following is a characteristic of LLM passivity?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: recognize_llm_passivity
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 6db692b4-29ee-4f1b-9bf6-8d2b57c0bc1e
OPTION_1: LLMs can perform tasks without receiving any user input
OPTION_2_ID: 56c9a681-436c-4ba1-a2d1-7b616d794369
OPTION_2: LLMs automatically monitor and respond to real-time events
OPTION_3_ID: d39df2ab-eaad-4c45-8e27-5aabcd709cd9
OPTION_3: LLMs independently execute actions on external systems
OPTION_4_ID: cdc6bf3c-a991-4f05-ab00-c1c79c976063
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. All three preceding options are false. LLMs are passive and cannot perform any of these actions. They only respond when given a prompt and do not take actions on their own.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: LLM Limitations
CONCEPT: Matching LLM Limitations
QUESTION_ID: b6536326-e487-4699-bb10-bc0aeb550917
QUESTION_KEY: Q008_RECOGNIZE_PASSIVITY_match
BASE_QUESTION_KEYS: Q008_RECOGNIZE_PASSIVITY
QUESTION_TEXT: Match each LLM characteristic with its correct description.
**Characteristics**
A. Passivity
B. Hallucination
C. Knowledge Cutoff
**Descriptions**
1. LLMs do not take actions on their own and only respond when prompted
2. LLMs produce wrong or confusing information that does not match facts
3. LLMs are trained on data only up to a certain date
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Recognize and distinguish between LLM limitations
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 134a7fa0-8315-4267-851e-f5a3342a47e9
OPTION_1: A-1, B-2, C-3
OPTION_2_ID: 3fdf5573-f051-4f64-b1d4-ef9ed3aea541
OPTION_2: A-2, B-1, C-3
OPTION_3_ID: 9478782f-ff27-4581-957b-81b63689bc9e
OPTION_3: A-3, B-2, C-1
OPTION_4_ID: 7ae45bd5-e5a2-4b33-8a88-a983c443db6b
OPTION_4: A-1, B-3, C-2
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Passivity (A) matches description 1 (only respond when prompted), Hallucination (B) matches description 2 (wrong information), and Knowledge Cutoff (C) matches description 3 (trained data has a date limit).
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Choosing Appropriate Techniques
CONCEPT: Selecting Prompting Techniques for Scenarios
QUESTION_ID: 84e24df7-a99d-43f3-8257-cb5049c73499
QUESTION_KEY: Q009_CHOOSE_TECHNIQUE_v2
BASE_QUESTION_KEYS: Q009_CHOOSE_TECHNIQUE
QUESTION_TEXT: A software team needs to classify bug reports into categories (critical, high, medium, low) with consistent labeling using technical terminology specific to their codebase. Which prompting technique is most appropriate?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Apply prompting techniques to real-world scenarios requiring consistent formatting and domain knowledge
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: d85dfe2b-2b60-4734-a57c-deb910d9698e
OPTION_1: Zero-shot prompting, since bug classification is straightforward
OPTION_2_ID: e58c290c-0538-49f2-ac90-d7b675c963b3
OPTION_2: Few-shot prompting, because consistent formatting and domain knowledge are required
OPTION_3_ID: 1b0f108e-6cfe-4e8e-9834-f582100a8aed
OPTION_3: One-shot prompting, since one example demonstrates the classification pattern
OPTION_4_ID: a7f3428a-7672-47cb-a89c-3f8f30d52896
OPTION_4: Chain-of-Thought prompting, because it guarantees the most accurate categorization
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. Few-shot prompting is best for this task because it involves consistent formatting across multiple outputs and specialized domain-specific knowledge about codebase terminology, which requires multiple examples to establish the pattern reliably.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Choosing Appropriate Techniques
CONCEPT: choosing_appropriate_prompting_technique
QUESTION_ID: b2a7d108-e2df-4019-9a7e-1e3e7c7924b7
QUESTION_KEY: Q009_CHOOSE_TECHNIQUE_fill
BASE_QUESTION_KEYS: Q009_CHOOSE_TECHNIQUE
QUESTION_TEXT: When a task involves a more complex pattern and you need consistent formatting across multiple outputs with specialized knowledge, \_\_\_\_\_\_\_ prompting is the best choice.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: choosing_appropriate_prompting_technique
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: c59e23b0-932b-49d0-89b2-ea2a68ada98e
OPTION_1: Few-shot
OPTION_2_ID: 3cd21d1f-d5d2-4904-a9dc-67c5272f1461
OPTION_2: Zero-shot
OPTION_3_ID: c879de6d-bf12-4d1b-8aa8-f727770c78a1
OPTION_3: One-shot
OPTION_4_ID: 9717b21d-c6c1-4539-b9aa-6f8e32f2a911
OPTION_4: Chain-of-Thought
CORRECT_OPTION: OPTION_1
EXPLANATION: Few-shot prompting is the correct fill-in because it is specifically designed for tasks involving complex patterns, consistent formatting requirements, and specialized or domain-specific knowledge.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Choosing Appropriate Techniques
CONCEPT: Few-shot Prompting Application
QUESTION_ID: ab5a45f0-c563-4ed6-aa58-91cce1e7b91b
QUESTION_KEY: Q009_CHOOSE_TECHNIQUE_tf_true
BASE_QUESTION_KEYS: Q009_CHOOSE_TECHNIQUE
QUESTION_TEXT: A data analyst needs to extract structured information from customer feedback with consistent formatting and domain-specific terminology. Is few-shot prompting the appropriate technique for this task?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Apply few-shot prompting to scenarios requiring consistent formatting and specialized knowledge
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: fa4793f2-d247-4dec-9a5e-94298dd24f32
OPTION_1: True
OPTION_2_ID: 9334b577-045b-44fd-82d4-d478e2bb8d86
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct. Few-shot prompting is appropriate because the task requires consistent formatting across multiple outputs and specialized domain knowledge, which benefits from multiple examples to establish the pattern.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Choosing Appropriate Techniques
CONCEPT: Zero-shot vs. Few-shot Prompting
QUESTION_ID: 41ed2454-1784-41b2-a4ed-075259ac5fb4
QUESTION_KEY: Q009_CHOOSE_TECHNIQUE_tf_false
BASE_QUESTION_KEYS: Q009_CHOOSE_TECHNIQUE
QUESTION_TEXT: Zero-shot prompting is the best technique when you need consistent formatting across multiple outputs and the task involves complex domain-specific patterns.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Distinguish between zero-shot and few-shot prompting for complex tasks
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: e021fb3a-56d9-412d-ad4a-7ee22562aa8b
OPTION_1: True
OPTION_2_ID: 1fb4736f-b5cc-4143-be34-fdb2bd86ee7d
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. Zero-shot prompting is best for straightforward tasks. Few-shot prompting is the appropriate technique for complex patterns requiring consistent formatting and domain-specific knowledge.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Choosing Appropriate Techniques
CONCEPT: One-shot vs. Few-shot Prompting
QUESTION_ID: 58ebfb26-842f-49b1-906a-455e582f9bc6
QUESTION_KEY: Q009_CHOOSE_TECHNIQUE_sb_two
BASE_QUESTION_KEYS: Q009_CHOOSE_TECHNIQUE
QUESTION_TEXT: Statement I: One-shot prompting is sufficient for any task requiring consistent formatting across multiple outputs. Statement II: Few-shot prompting provides multiple examples to establish patterns for complex domain-specific tasks.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Distinguish between one-shot and few-shot prompting for different task complexities
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 8d8b07bc-8db6-48e0-93c8-d0858780bd53
OPTION_1: Only Statement I is correct
OPTION_2_ID: d7a352ad-fcef-4903-af8b-70c896219e31
OPTION_2: Only Statement II is correct
OPTION_3_ID: 04b44be7-2b5a-4921-b592-671e360a3796
OPTION_3: Both Statement I and Statement II are correct
OPTION_4_ID: df1abddb-9e39-48f4-b000-75c93d09f212
OPTION_4: Neither Statement I nor Statement II is correct
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. Statement I is false because one-shot provides only a single example, which is insufficient for complex patterns requiring consistent formatting. Statement II is true—few-shot provides multiple examples for complex domain-specific tasks.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Choosing Appropriate Techniques
CONCEPT: choosing_appropriate_prompting_technique
QUESTION_ID: 78ff8460-8996-4923-8b0c-872f4b2c85b6
QUESTION_KEY: Q009_CHOOSE_TECHNIQUE_multi
BASE_QUESTION_KEYS: Q009_CHOOSE_TECHNIQUE
QUESTION_TEXT: Which of the following scenarios would benefit from few-shot prompting? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: choosing_appropriate_prompting_technique
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 46b6df99-12d6-40cc-96bb-f890af82e5dd
OPTION_1: A task requiring consistent formatting across multiple outputs
OPTION_2_ID: 57587db8-a863-4b6d-81e0-576215ebf9e5
OPTION_2: A task involving specialized or domain-specific knowledge
OPTION_3_ID: 1ea90381-32ce-4272-a52a-e13cfe79ab7c
OPTION_3: A task with a complex pattern that needs multiple examples
OPTION_4_ID: 121c8285-3840-47ff-b529-d0232246feb6
OPTION_4: A straightforward task where the AI has seen similar examples during training
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_3
EXPLANATION: Few-shot prompting is best for tasks requiring consistent formatting across multiple outputs, specialized or domain-specific knowledge, and complex patterns that need multiple examples to establish the desired behavior. Option 4 is incorrect because straightforward tasks are better suited for zero-shot prompting.
BLOOM_LEVEL: APPLY
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Choosing Appropriate Techniques
CONCEPT: Few-shot Prompting Characteristics
QUESTION_ID: b938a150-a7cf-41f6-8bc1-637b8bd79129
QUESTION_KEY: Q009_CHOOSE_TECHNIQUE_all
BASE_QUESTION_KEYS: Q009_CHOOSE_TECHNIQUE
QUESTION_TEXT: Which of the following are characteristics of few-shot prompting?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the characteristics of few-shot prompting
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 21ff4e75-b715-4eea-acbd-05c340a231d5
OPTION_1: It provides multiple examples to establish a pattern
OPTION_2_ID: f06e5684-8e0c-46c6-ac67-9209aa59f26f
OPTION_2: It is used for tasks involving complex patterns and specialized knowledge
OPTION_3_ID: 174a322c-e8c7-49bd-b694-8fc6c2799e8f
OPTION_3: It helps ensure consistent formatting across multiple outputs
OPTION_4_ID: 69ed56b0-ba9d-4b6c-80db-33085e17a704
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct. All three statements are complete and independently accurate characteristics of few-shot prompting. Few-shot provides multiple examples, is designed for complex patterns and specialized knowledge, and ensures consistent formatting across outputs.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: Prompt Engineering Fundamentals
SUB_TOPIC: Choosing Appropriate Techniques
CONCEPT: When to Use Few-shot Prompting
QUESTION_ID: c627c548-b474-4288-9243-fa2a8f16f16a
QUESTION_KEY: Q009_CHOOSE_TECHNIQUE_none
BASE_QUESTION_KEYS: Q009_CHOOSE_TECHNIQUE
QUESTION_TEXT: Which of the following scenarios would benefit from few-shot prompting?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Analyze task requirements to determine when few-shot prompting is appropriate
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 5e123282-4980-4ce9-9985-8763cea0f973
OPTION_1: A straightforward task where the model has seen similar examples during training
OPTION_2_ID: 1ed2da5d-e584-4d39-850c-a59a7b1b23e1
OPTION_2: A complex task requiring consistent formatting with specialized domain knowledge
OPTION_3_ID: 9d74c152-708d-42db-b38a-c3f0b2cf0eb6
OPTION_3: A simple task requiring only one example to demonstrate the desired format
OPTION_4_ID: 24165133-a5fc-4894-a372-5f16d5f58a38
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct. Few-shot prompting is appropriate for complex tasks requiring consistent formatting with specialized domain knowledge. Option 1 describes zero-shot prompting, and Option 3 describes one-shot prompting.
BLOOM_LEVEL: ANALYZE
-END-
TOPIC: Prompting Techniques
SUB_TOPIC: Choosing Appropriate Techniques
CONCEPT: choosing_appropriate_prompting_technique
QUESTION_ID: d71dfe65-2dce-482b-a505-e7619aae0f33
QUESTION_KEY: Q009_CHOOSE_TECHNIQUE_match
BASE_QUESTION_KEYS: Q009_CHOOSE_TECHNIQUE
QUESTION_TEXT: Match each prompting technique with its best use case.
**List I**
A. Zero-shot prompting
B. One-shot prompting
C. Few-shot prompting
**List II**
1. Tasks with complex patterns requiring consistent formatting and specialized knowledge
2. Straightforward tasks where the AI has seen similar examples during training
3. Tasks needing a specific format with a simple pattern that requires one example
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: choosing_appropriate_prompting_technique
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 9b8b9f2e-7c7c-4109-8d3d-f15adce885da
OPTION_1: A-2, B-3, C-1
OPTION_2_ID: b382fd3c-50f4-4f5b-8df0-6a50e4d828d5
OPTION_2: A-1, B-2, C-3
OPTION_3_ID: 0e1d61ec-d5c3-4f1b-9f0c-66ee1ade55fc
OPTION_3: A-3, B-1, C-2
OPTION_4_ID: a76e6f36-89b7-4202-a3b7-c8563348282f
OPTION_4: A-2, B-1, C-3
CORRECT_OPTION: OPTION_1
EXPLANATION: The correct matching is A-2, B-3, C-1. Zero-shot prompting is best for straightforward tasks, one-shot prompting is for simple patterns needing one example, and few-shot prompting is for complex patterns requiring consistent formatting and specialized knowledge.
BLOOM_LEVEL: APPLY
-END-
