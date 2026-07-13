TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Running Agents with Tracing
CONCEPT: running_agent_with_tracing
QUESTION_ID: 44c067a7-4a2e-4400-bfb8-ad4c99d180ba
QUESTION_KEY: Q001_AGENT_INVOKE
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: When running the Stock Trading Agent with LangSmith tracing enabled, what happens to the execution steps behind the scenes?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: running_agent_with_tracing
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: d958300b-673f-4412-ab93-fa2a4ac41779
OPTION_1: The agent runs normally but no data is recorded unless you manually log each step
OPTION_2_ID: 407a8f2f-b8c2-43f4-b103-e4293b66418d
OPTION_2: Every step is automatically recorded in LangSmith without requiring additional code
OPTION_3_ID: c9edc47d-b6ef-4ce0-9130-cbbbbdc75d67
OPTION_3: Only the final response is recorded; intermediate tool calls are not captured
OPTION_4_ID: a01c4ff0-25a5-404d-bc5e-87a22e47687c
OPTION_4: The agent must be rewritten to use special tracing functions before any recording occurs
CORRECT_OPTION: OPTION_2
EXPLANATION: When `LANGSMITH_TRACING` is set to "true", LangChain automatically records every step of agent execution in LangSmith without requiring manual instrumentation or code changes.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Viewing Traces in the Dashboard
CONCEPT: viewing_traces_in_dashboard
QUESTION_ID: cdfaa0a1-45a9-4e7e-8b77-7d2896c154f6
QUESTION_KEY: Q002_TRACE_DETAILS
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: In the LangSmith dashboard at smith.langchain.com, what information can you retrieve by selecting a node in the trace tree?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: viewing_traces_in_dashboard
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: ddb1b094-d131-495c-87e1-d31eb6acec13
OPTION_1: Only the final output and total execution time for the entire run
OPTION_2_ID: e22c7a2d-9fbd-4e59-bf9c-f33b38b37ebe
OPTION_2: The full input, output, and metadata for that specific step
OPTION_3_ID: dfb6db09-7378-43fd-9324-def486f2f3a3
OPTION_3: A list of all other runs in the project but not details of the current step
OPTION_4_ID: 3ccf500b-7373-44e9-9a98-3ebc678c3f14
OPTION_4: The source code of the tool that was executed at that step
CORRECT_OPTION: OPTION_2
EXPLANATION: Selecting any node in the trace tree displays the complete input, output, and metadata for that individual step, including run type, status, latency, tokens, and cost.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: The Monitoring Dashboard
CONCEPT: understanding_monitoring_dashboard
QUESTION_ID: 18da4b4c-b2e7-46a7-96ca-4727b0244ce3
QUESTION_KEY: Q003_MONITORING_PURPOSE
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: What is the primary purpose of the monitoring dashboard compared to viewing a single trace?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understanding_monitoring_dashboard
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 1dbafca2-120b-4224-a5b0-afb472c4475f
OPTION_1: To display the code used to build the agent in a visual format
OPTION_2_ID: b1f9f58c-0492-4e19-9ee4-d1cc593befb4
OPTION_2: To show the health and performance of an agent across all runs over time, not just one execution
OPTION_3_ID: d85a27af-9df2-4397-82e7-7b3a7c1c1c27
OPTION_3: To allow you to edit and rerun individual tool calls without modifying the agent
OPTION_4_ID: 0d178aed-263b-4662-82b2-5d64c7756534
OPTION_4: To convert trace data into a format that can be exported to external analytics tools
CORRECT_OPTION: OPTION_2
EXPLANATION: The monitoring dashboard tracks volume of activity (traces, LLM calls, tokens), tool usage, and latency across all runs over time, providing visibility into overall agent health rather than a single execution.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Debugging and Prompt Playground
CONCEPT: debugging_with_trace_view
QUESTION_ID: 31f2aa24-5b4b-4451-baf6-e6228dcd86a9
QUESTION_KEY: Q004_TRACE_DEBUGGING
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: How does the trace view in LangSmith help identify where a failure occurred in an agent run?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: debugging_with_trace_view
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 69fe040f-8e46-4b52-9502-89aca66ac020
OPTION_1: It automatically fixes errors by rolling back to the previous successful step
OPTION_2_ID: 6d314649-8c60-45af-ae94-951c6fb6e45b
OPTION_2: It displays errors directly in the trace, showing which tool call failed and at what point in the chain it broke
OPTION_3_ID: 345cfe7d-1b80-47d3-80b8-089e30b73639
OPTION_3: It prevents errors from occurring by validating all inputs before execution
OPTION_4_ID: d441b1e9-9cd2-40af-9f7c-2f36c3e4f59c
OPTION_4: It requires you to manually add print statements to identify where the failure happened
CORRECT_OPTION: OPTION_2
EXPLANATION: The trace view shows errors directly—such as a `ServerError (503 UNAVAILABLE)`—pinpointing which tool call caused the failure and where in the execution chain it occurred, eliminating guesswork.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Debugging and Prompt Playground
CONCEPT: using_prompt_playground
QUESTION_ID: b8655f3d-959a-45f3-95e1-30e11d5e02ee
QUESTION_KEY: Q005_PLAYGROUND_WORKFLOW
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: What is the intended workflow for using the LangSmith Prompt Playground?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: using_prompt_playground
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 9d3c5558-dbed-4e9a-899d-fa23a02390e3
OPTION_1: Write new instructions, run them in the Playground to test the response, then update the actual code only if satisfied
OPTION_2_ID: 779b5839-671b-479d-8390-547caedb043f
OPTION_2: Use the Playground to permanently replace the agent's system prompt without touching the codebase
OPTION_3_ID: f9f2cde1-1df4-4cea-baf5-44ffbb438586
OPTION_3: Test every possible prompt variation in the Playground before writing any agent code
OPTION_4_ID: 3591fd77-ee6a-4d06-a6d3-2bf2f5913927
OPTION_4: Run the Playground after every agent execution to verify the previous run was correct
CORRECT_OPTION: OPTION_1
EXPLANATION: The Prompt Playground allows you to test new instructions with sample data and see how the model responds before making any real changes to the actual code.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Tracing Custom Functions
CONCEPT: tracing_custom_functions
QUESTION_ID: 5c492319-d7b5-4700-a190-8b1f40baf90b
QUESTION_KEY: Q006_TRACEABLE_DECORATOR
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: What does the `@traceable` decorator from the `langsmith` library enable for a plain Python function?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: tracing_custom_functions
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: ac357b8f-31a8-4401-ae4c-b13fad75a37c
OPTION_1: It converts the function into a LangChain tool that can be used by agents
OPTION_2_ID: c70e2feb-ab70-4c73-af90-e03d8ad36ed4
OPTION_2: It makes the function appear as a named run in the LangSmith trace, the same way `@tool` functions do
OPTION_3_ID: a74fe82d-8e60-49fc-90f8-6b878cf7eaf2
OPTION_3: It automatically optimizes the function's performance by caching results
OPTION_4_ID: d068e8fc-b494-4884-956f-95f8b5dea180
OPTION_4: It requires the function to return structured data in JSON format
CORRECT_OPTION: OPTION_2
EXPLANATION: The `@traceable` decorator from `langsmith` makes any plain Python function appear as a named run in the trace, providing the same observability as `@tool`-decorated functions without requiring the function to be a LangChain tool.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Running Agents with Tracing
CONCEPT: running_agent_with_tracing
QUESTION_ID: 7dbf40c9-f467-4ceb-af73-765b33ca54c6
QUESTION_KEY: Q001_AGENT_INVOKE_co
BASE_QUESTION_KEYS: Q001_AGENT_INVOKE
QUESTION_TEXT: Given the code snippet that runs the Stock Trading Agent with LangSmith tracing enabled, what happens when the agent processes the user query?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: running_agent_with_tracing
CODE: import os
os.environ["LANGSMITH_TRACING"] = "true"
response = agent.invoke({
    "messages": [{"role": "user", "content": "Should I buy Nvidia today?"}]
})
print(response["messages"][-1].content)
CODE_LANGUAGE: NA
OPTION_1_ID: 2fe5f34d-e1dc-4a58-8192-d7986b4a26f7
OPTION_1: The agent runs and produces output; every execution step is automatically recorded in LangSmith without additional instrumentation
OPTION_2_ID: 29c85893-331b-4a67-a587-46779cf65f06
OPTION_2: The agent runs but nothing is recorded because LANGSMITH_TRACING only enables logging, not tracing
OPTION_3_ID: f9de6d14-4a7f-40ad-940c-50a08a0ad839
OPTION_3: The agent fails because the code does not explicitly call a trace function for each step
OPTION_4_ID: 3421b1dc-f9a2-40b5-a448-d94ebe0fabf2
OPTION_4: Only the final print statement is recorded; intermediate tool calls are ignored
CORRECT_OPTION: OPTION_1
EXPLANATION: When LANGSMITH_TRACING is set to "true", LangChain automatically records every step of the agent's execution—including all tool calls and intermediate steps—in LangSmith without requiring manual instrumentation or additional code changes.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Running Agents with Tracing
CONCEPT: running_agent_with_tracing
QUESTION_ID: 6f16c7cc-9ff6-4cf8-8353-6b3ffd270bd9
QUESTION_KEY: Q001_AGENT_INVOKE_cfun
BASE_QUESTION_KEYS: Q001_AGENT_INVOKE
QUESTION_TEXT: What is the purpose of the given code snippet?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: running_agent_with_tracing
CODE: import os
os.environ["LANGSMITH_TRACING"] = "true"
response = agent.invoke({
    "messages": [{"role": "user", "content": "Should I buy Nvidia today?"}]
})
print(response["messages"][-1].content)
CODE_LANGUAGE: NA
OPTION_1_ID: 6e4f3c9e-4c06-4fdb-a164-7f9c0bdc7ecc
OPTION_1: To configure the environment and run a query through the Stock Trading Agent while recording all execution steps in LangSmith
OPTION_2_ID: b2e18cb4-e1f5-43d7-8458-d78dfb22213e
OPTION_2: To test whether the agent can connect to the LangSmith API and validate credentials
OPTION_3_ID: f044f5dc-4db2-4faf-af54-034c7b5a566b
OPTION_3: To manually trace each tool call and log the results to a file
OPTION_4_ID: cc9cadce-b046-4b1f-8652-e9027287e40c
OPTION_4: To convert the agent's response into a format that LangSmith can display in its dashboard
CORRECT_OPTION: OPTION_1
EXPLANATION: The code enables LangSmith tracing by setting the environment variable, then invokes the agent with a user query about buying Nvidia stock. The result is printed, and behind the scenes every step is automatically recorded in LangSmith for later inspection in the dashboard.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Viewing Traces in the Dashboard
CONCEPT: viewing_traces_in_dashboard
QUESTION_ID: 966083f4-8747-4c5e-8656-1ec449228111
QUESTION_KEY: Q002_TRACE_DETAILS_v2
BASE_QUESTION_KEYS: Q002_TRACE_DETAILS
QUESTION_TEXT: When you select a specific node in the LangSmith trace tree, which of the following does the dashboard display?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: viewing_traces_in_dashboard
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: c1b32dd4-93cd-4e86-b86c-b134a92029f4
OPTION_1: Run type, status, latency, tokens, cost, input, and output for that step
OPTION_2_ID: cd0d2bf7-21e2-4148-bdfd-ec945e819d95
OPTION_2: A summary of all runs across the entire project with average metrics
OPTION_3_ID: 9b284333-f6bb-4930-b1f3-1df6256be75e
OPTION_3: Only the names of tools used but not their execution details
OPTION_4_ID: 464bc3df-c2d2-431b-8095-55e4e663493a
OPTION_4: The complete source code of the agent and all its dependencies
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because selecting a node in the trace tree shows the full input, output, and metadata including run type, status, latency, tokens, and cost for that specific step.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability
SUB_TOPIC: Trace Dashboard
CONCEPT: Trace node information
QUESTION_ID: 61715cd9-050e-4999-ae46-0e9f1246f727
QUESTION_KEY: Q002_TRACE_DETAILS_fill
BASE_QUESTION_KEYS: Q002_TRACE_DETAILS
QUESTION_TEXT: By selecting a node in the LangSmith trace tree, you can view the \_\_\_\_\_\_\_ for that individual step, including its input, output, and associated metadata.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Identify what information is displayed when inspecting a trace node
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: ff87ff1a-7f11-4d03-9107-c49de2883d22
OPTION_1: full execution details
OPTION_2_ID: 49ab5b1f-0c99-429f-a761-370636470a10
OPTION_2: latency breakdown and cost analysis for all runs
OPTION_3_ID: a82ed16a-524d-410e-81e8-ceddf90b6e67
OPTION_3: list of all tools available in the agent
OPTION_4_ID: 539ab219-1ab3-4768-a13f-92bd56ea616f
OPTION_4: historical performance trends across previous runs
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the trace node displays the full execution details—input, output, and metadata—for that specific step in the trace tree, as shown in the dashboard table with fields like Run Type, Status, Latency, Tokens, and Cost.
BLOOM_LEVEL: Understand
-END-
TOPIC: LangSmith Observability
SUB_TOPIC: Trace Dashboard
CONCEPT: Trace node metadata
QUESTION_ID: 0a06f83d-61dd-4469-9158-650f66ea426c
QUESTION_KEY: Q002_TRACE_DETAILS_tf_true
BASE_QUESTION_KEYS: Q002_TRACE_DETAILS
QUESTION_TEXT: True or False: When you select a node in the LangSmith trace tree, you can see the latency and token usage for that specific step.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand what performance metrics are visible in trace nodes
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 02dfe350-ba1f-4848-bddc-eb8f08e195a6
OPTION_1: True
OPTION_2_ID: ad84434e-eb4f-4766-899c-4de22c25f578
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the trace node displays metadata including Latency and Tokens for that individual step, as shown in the dashboard table in the reading material.
BLOOM_LEVEL: Apply
-END-
TOPIC: LangSmith Observability
SUB_TOPIC: Trace Dashboard
CONCEPT: Trace node scope
QUESTION_ID: d93babee-ef8a-4fe8-b1e6-270196c52c91
QUESTION_KEY: Q002_TRACE_DETAILS_tf_false
BASE_QUESTION_KEYS: Q002_TRACE_DETAILS
QUESTION_TEXT: True or False: Selecting a node in the trace tree shows only the final output of the entire agent run, not the details of individual steps.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the granularity of information available in trace nodes
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 2f36d452-4e5d-430b-9a07-681504e96943
OPTION_1: True
OPTION_2_ID: fe3dd68c-dd4c-47ec-8326-d3a0f40af36a
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct because selecting a node displays the full input, output, and metadata for that specific step, not just the final output of the entire run. Each node in the trace tree provides detailed information about its individual execution.
BLOOM_LEVEL: Apply
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Viewing Traces in the Dashboard
CONCEPT: viewing_traces_in_dashboard
QUESTION_ID: c8ac6da8-54e8-4560-8550-877865f9eea2
QUESTION_KEY: Q002_TRACE_DETAILS_sb_two
BASE_QUESTION_KEYS: Q002_TRACE_DETAILS
QUESTION_TEXT: Statement I: The LangSmith trace tree allows you to view the latency and token count for individual steps. Statement II: Selecting a node in the trace tree shows the source code of the tool executed at that step.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: viewing_traces_in_dashboard
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 6f27580f-e59e-4597-9b34-87d234949a32
OPTION_1: Only Statement I is correct
OPTION_2_ID: bdc9aee1-4a3f-4507-aa21-3e1d50fadf5f
OPTION_2: Only Statement II is correct
OPTION_3_ID: 05c9e6aa-1199-408d-9c94-129c83611d1c
OPTION_3: Both Statement I and Statement II are correct
OPTION_4_ID: a7f5a779-e3ea-47b4-a87c-93ca3b033258
OPTION_4: Neither Statement I nor Statement II is correct
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because Statement I is true—trace nodes display latency and token metadata—but Statement II is false; the trace shows input, output, and metadata, not source code.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Viewing Traces in the Dashboard
CONCEPT: viewing_traces_in_dashboard
QUESTION_ID: 78720d64-266a-4e73-8706-fee30351849a
QUESTION_KEY: Q002_TRACE_DETAILS_multi
BASE_QUESTION_KEYS: Q002_TRACE_DETAILS
QUESTION_TEXT: Which of the following information can be retrieved by selecting a node in the LangSmith trace tree? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: viewing_traces_in_dashboard
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: c63e0ff4-4657-4547-b1b8-91e8b32e240b
OPTION_1: The input and output for that specific step
OPTION_2_ID: 4a005aba-8bc5-40b9-b516-3a3d64830c42
OPTION_2: The execution latency and token usage for that step
OPTION_3_ID: 7ab8729d-640d-43d3-a9e0-2923cefb4865
OPTION_3: The run status and associated cost for that step
OPTION_4_ID: 5ecc4012-9eeb-4989-aa77-c9dec2bf233a
OPTION_4: The complete list of all other runs in the project
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_3
EXPLANATION: OPTION_1, OPTION_2, and OPTION_3 are correct because selecting a node displays the full input, output, and metadata including run type, status, latency, tokens, and cost. OPTION_4 is incorrect; the trace shows details for that step only, not all project runs.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Viewing Traces in the Dashboard
CONCEPT: viewing_traces_in_dashboard
QUESTION_ID: 7ce8c722-947d-4128-9ee0-6db2d8e58962
QUESTION_KEY: Q002_TRACE_DETAILS_all
BASE_QUESTION_KEYS: Q002_TRACE_DETAILS
QUESTION_TEXT: When you select a node in the LangSmith trace tree, the dashboard displays which of the following?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: viewing_traces_in_dashboard
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: bf29f0e3-dd30-425c-9098-217d94c6600b
OPTION_1: The input data provided to that step
OPTION_2_ID: 32c2679d-13db-4c25-a3f2-a5556ce2fcac
OPTION_2: The output generated by that step
OPTION_3_ID: 70c86ca0-50e2-414c-bbd5-4cc9d63e4b50
OPTION_3: Metadata such as latency, tokens, and cost for that step
OPTION_4_ID: f89a451e-c62d-4c79-a6fe-1f905f373724
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct because selecting a node displays all of these: the full input, output, and complete metadata including run type, status, latency, tokens, and cost for that individual step.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability
SUB_TOPIC: Trace Dashboard
CONCEPT: Trace node fields and their meanings
QUESTION_ID: 8c24f01f-f80d-4589-8e7d-e47f8ee3330a
QUESTION_KEY: Q002_TRACE_DETAILS_match
BASE_QUESTION_KEYS: Q002_TRACE_DETAILS
QUESTION_TEXT: Match each trace node field with its corresponding description.
| Trace Field | Description |
|---|---|
| A) Run Type | 1) The duration in seconds for that step to complete |
| B) Latency | 2) The type of execution framework used (e.g., LangGraph) |
| C) Tokens | 3) The number of tokens consumed in that step |
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the meaning of key fields in trace node metadata
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 3b49e8b5-ad39-4325-8231-997398f3c42f
OPTION_1: A-2, B-1, C-3
OPTION_2_ID: 70286289-9137-431f-b652-64a6a28e4606
OPTION_2: A-1, B-3, C-2
OPTION_3_ID: a99532c5-e394-4599-9c09-ab4baa798941
OPTION_3: A-3, B-2, C-1
OPTION_4_ID: 88d37ff7-a6d2-4608-9e3b-34fa8c969d9c
OPTION_4: A-2, B-3, C-1
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because Run Type indicates the execution framework (2), Latency is the duration in seconds (1), and Tokens is the number of tokens consumed (3), as shown in the trace dashboard table in the reading material.
BLOOM_LEVEL: Understand
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: The Monitoring Dashboard
CONCEPT: understanding_monitoring_dashboard
QUESTION_ID: 8d4306b5-cf68-46cc-a3f0-dc8457d2c376
QUESTION_KEY: Q003_MONITORING_PURPOSE_fill
BASE_QUESTION_KEYS: Q003_MONITORING_PURPOSE
QUESTION_TEXT: The \_\_\_\_\_\_\_ tracks volume of activity over time, showing which tools consume the most resources and how agent performance changes across multiple executions.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understanding_monitoring_dashboard
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 2d1d5402-576e-4eb2-a793-3c850f37b9de
OPTION_1: monitoring dashboard
OPTION_2_ID: 4477a80c-e224-45b0-b1a2-3b23f2745c01
OPTION_2: tracing system
OPTION_3_ID: 71031c67-dfd6-49db-8cd4-d111d362c050
OPTION_3: LangSmith API
OPTION_4_ID: fd5ff2f2-bde2-4531-a3fe-40ccfdac13b2
OPTION_4: agent logs
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the material explicitly states that "the monitoring dashboard" is what tracks volume of activity over time, including traces, LLM calls, tokens, latency, and tool usage across multiple runs.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: The Monitoring Dashboard
CONCEPT: understanding_monitoring_dashboard
QUESTION_ID: 4e225143-1c9c-4af3-82eb-8d8257fbec09
QUESTION_KEY: Q003_MONITORING_PURPOSE_tf_true
BASE_QUESTION_KEYS: Q003_MONITORING_PURPOSE
QUESTION_TEXT: The monitoring dashboard provides visibility into agent health across all runs, similar to how a phone's battery usage screen shows which apps drain the most power.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understanding_monitoring_dashboard
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: d63de209-71f4-486d-bceb-d9db9e47df77
OPTION_1: True
OPTION_2_ID: 8c87d0d6-ab2f-418b-bc4c-67de942283c1
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the material uses this exact analogy to explain the monitoring dashboard's purpose—showing which tools take the most time and which runs cost the most tokens.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: The Monitoring Dashboard
CONCEPT: understanding_monitoring_dashboard
QUESTION_ID: 7ddf17bd-9033-4736-b513-103c128d16b9
QUESTION_KEY: Q003_MONITORING_PURPOSE_tf_false
BASE_QUESTION_KEYS: Q003_MONITORING_PURPOSE
QUESTION_TEXT: A single trace provides the same information as the monitoring dashboard for assessing whether an agent is healthy across all its runs over time.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understanding_monitoring_dashboard
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: a7518b21-c46f-4897-bdff-5bc6c98a86a6
OPTION_1: True
OPTION_2_ID: c28d1e95-b2d0-4c11-ae62-5634d398c07c
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct because the material distinguishes that a single trace shows what happened in one run, while the monitoring dashboard is needed to know if the agent is healthy across all runs over time.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: The Monitoring Dashboard
CONCEPT: understanding_monitoring_dashboard
QUESTION_ID: 4f5716ea-e348-4b61-8e2c-d50e9c3065d5
QUESTION_KEY: Q003_MONITORING_PURPOSE_sb_two
BASE_QUESTION_KEYS: Q003_MONITORING_PURPOSE
QUESTION_TEXT: Statement I: The monitoring dashboard tracks latency and token usage across multiple runs to assess overall agent performance. Statement II: A single trace view is sufficient to determine if an agent is healthy across all runs over time.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understanding_monitoring_dashboard
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 1ca65948-eb53-476a-9013-df535ac0e9e3
OPTION_1: Only Statement I
OPTION_2_ID: 1863ee5d-36e2-4a69-85f6-ae51261644e2
OPTION_2: Only Statement II
OPTION_3_ID: a13b7aaf-9423-43e2-9a34-4051154f0e13
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: 8a0628cb-a5a2-462e-bff2-16a725e729d5
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because Statement I accurately reflects that the monitoring dashboard tracks latency and tool usage across all runs, while Statement II is false—the material explicitly states that a single trace tells us what happened in one run, but the dashboard is needed to assess health across all runs.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: The Monitoring Dashboard
CONCEPT: understanding_monitoring_dashboard
QUESTION_ID: b360949a-83cf-45a1-91b7-dd4e7b5f21b9
QUESTION_KEY: Q003_MONITORING_PURPOSE_multi
BASE_QUESTION_KEYS: Q003_MONITORING_PURPOSE
QUESTION_TEXT: Which of the following are tracked by the monitoring dashboard to assess agent health? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: understanding_monitoring_dashboard
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 97282d57-fd47-4b2a-8f78-5402a12a2b6f
OPTION_1: Latency of each step over time
OPTION_2_ID: dc264c5e-1bba-4bcf-a5ff-696727ca50db
OPTION_2: Volume of traces, LLM calls, and tokens
OPTION_3_ID: c8e8a411-d644-4472-af63-27ea95642df3
OPTION_3: Which tools are called most frequently
OPTION_4_ID: 6007f5f0-a12b-4382-8063-00e18fab0287
OPTION_4: The exact Python code used to build the agent
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_3
EXPLANATION: OPTION_1, OPTION_2, and OPTION_3 are correct because the material explicitly lists these as metrics tracked by the monitoring dashboard. OPTION_4 is incorrect because the dashboard does not display or track the source code used to build the agent.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: The Monitoring Dashboard
CONCEPT: understanding_monitoring_dashboard
QUESTION_ID: 280e1eaf-dcd4-4276-a062-3a1039676acc
QUESTION_KEY: Q003_MONITORING_PURPOSE_all
BASE_QUESTION_KEYS: Q003_MONITORING_PURPOSE
QUESTION_TEXT: Which of the following are reasons to use the monitoring dashboard rather than relying only on individual traces?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understanding_monitoring_dashboard
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 093adc02-bfc9-4f92-8478-30983055c881
OPTION_1: It shows patterns in tool usage and latency across many runs, not just one execution
OPTION_2_ID: e39eb6c0-11c4-4d63-ad91-2c5a80cc0c85
OPTION_2: It tracks volume of activity (traces, LLM calls, tokens) over time to assess overall health
OPTION_3_ID: 2301c577-4792-458a-a4f0-8fd54e422881
OPTION_3: It reveals which tools consume the most resources and how performance changes across runs
OPTION_4_ID: e4c47c87-8dc0-4c1c-b9f2-1ed708bce6cb
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct because all three statements accurately describe reasons to use the monitoring dashboard, as stated in the material's explanation of how the dashboard provides visibility into agent health across all runs over time.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: The Monitoring Dashboard
CONCEPT: understanding_monitoring_dashboard
QUESTION_ID: ded8e5e3-48d2-4bb6-a7ef-c73e55d2bef0
QUESTION_KEY: Q003_MONITORING_PURPOSE_match
BASE_QUESTION_KEYS: Q003_MONITORING_PURPOSE
QUESTION_TEXT: Match each LangSmith view or feature with its primary purpose.
**List I**
A. Single trace view
B. Monitoring dashboard
C. Playground
**List II**
1. Test new instructions without modifying production code
2. Examine input, output, and metadata for one execution
3. Track performance metrics across all runs over time
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: understanding_monitoring_dashboard
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 6b19f23f-0502-4bcb-a7d6-6ae74d205dad
OPTION_1: A-2, B-3, C-1
OPTION_2_ID: f0aadc5d-2ccc-4543-8f2a-327604e5cfb2
OPTION_2: A-1, B-2, C-3
OPTION_3_ID: c65c5bed-c747-4100-9e38-674acfef0c6c
OPTION_3: A-3, B-1, C-2
OPTION_4_ID: 9827258a-931f-4154-82fb-32a97d237466
OPTION_4: A-2, B-1, C-3
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the material describes the single trace view as showing full input, output, and metadata for one step (2), the monitoring dashboard as tracking performance across all runs over time (3), and the Playground as allowing you to test new instructions before making real changes (1).
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Debugging and Prompt Playground
CONCEPT: debugging_with_trace_view
QUESTION_ID: be22d445-39a8-4c8a-b464-cec0e7e10f87
QUESTION_KEY: Q004_TRACE_DEBUGGING_tf_true
BASE_QUESTION_KEYS: Q004_TRACE_DEBUGGING
QUESTION_TEXT: The trace view in LangSmith displays errors directly, such as `ServerError (503 UNAVAILABLE)`, showing which tool call caused the failure and where in the execution chain it broke.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: debugging_with_trace_view
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 52244060-c6e6-4edc-a5ae-6fdc0195ccb0
OPTION_1: True
OPTION_2_ID: 0251f98a-baa9-4643-8f2e-fee303ea67bd
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the reading material explicitly states that the trace view shows errors directly with examples like `ServerError (503 UNAVAILABLE)`, pinpointing which tool call caused the failure and where in the chain it broke.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Debugging and Prompt Playground
CONCEPT: debugging_with_trace_view
QUESTION_ID: 07837aaa-6296-4921-a69d-1da8b32bc1df
QUESTION_KEY: Q004_TRACE_DEBUGGING_tf_false
BASE_QUESTION_KEYS: Q004_TRACE_DEBUGGING
QUESTION_TEXT: The trace view in LangSmith automatically fixes errors by rolling back to the previous successful step without requiring any manual intervention.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: debugging_with_trace_view
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 81bccadc-0da8-49df-b014-9789639da1bc
OPTION_1: True
OPTION_2_ID: 45c69918-6f47-4a65-8df3-90f7425e6ccd
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct because the trace view displays errors and shows where they occurred, but it does not automatically fix them or roll back steps; it is a debugging and visibility tool, not an automatic error recovery mechanism.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Debugging and Prompt Playground
CONCEPT: debugging_with_trace_view
QUESTION_ID: 0a5a8c05-3883-4c74-bdfb-f8210254eb1b
QUESTION_KEY: Q004_TRACE_DEBUGGING_sb_two
BASE_QUESTION_KEYS: Q004_TRACE_DEBUGGING
QUESTION_TEXT: Statement I: The trace view shows which tool call failed and where in the execution chain the error occurred. Statement II: The trace view prevents errors from happening by validating all inputs before execution.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: debugging_with_trace_view
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 4aa2dcc1-50d7-494b-9e09-30c4b2c0c6d3
OPTION_1: Only Statement I
OPTION_2_ID: 73fcda76-4dee-40ec-8b0c-7416705431e2
OPTION_2: Only Statement II
OPTION_3_ID: 0d8ccf80-2d5f-4fea-b70d-86c330767db9
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: c54fdd6c-cc8b-46a7-b651-e84b8ed663cd
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because Statement I accurately describes the trace view's debugging capability—it shows errors directly and pinpoints which tool call failed. Statement II is false because the trace view is a debugging tool for observability, not a preventive validation mechanism.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Debugging and Prompt Playground
CONCEPT: debugging_with_trace_view
QUESTION_ID: 2c41482e-fb2c-4181-853d-369c73ea8a2e
QUESTION_KEY: Q004_TRACE_DEBUGGING_multi
BASE_QUESTION_KEYS: Q004_TRACE_DEBUGGING
QUESTION_TEXT: Which of the following are ways that LangSmith's trace view helps with debugging agent failures? (Select all that apply)
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE
LEARNING_OUTCOME: debugging_with_trace_view
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 2e1226cf-eaef-4b18-bf0a-209d5ed90cf6
OPTION_1: It displays errors directly, such as `ServerError (503 UNAVAILABLE)`
OPTION_2_ID: 8a8c1736-67a4-4263-b3c3-0b01c75694f0
OPTION_2: It shows which tool call caused the failure
OPTION_3_ID: 3921fdd0-9e8f-436e-bcf7-c7f5230f82bb
OPTION_3: It identifies where in the execution chain the error occurred
OPTION_4_ID: 2c65d7fc-72b5-4510-975a-a047e3335402
OPTION_4: It automatically corrects the error without user intervention
CORRECT_OPTION: OPTION_1, OPTION_2, OPTION_3
EXPLANATION: OPTION_1, OPTION_2, and OPTION_3 are correct because the trace view provides direct error visibility, shows which tool call failed, and pinpoints where in the chain the error broke. OPTION_4 is incorrect because the trace view is a debugging tool for visibility, not an automatic error correction mechanism.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability
SUB_TOPIC: Debugging with Traces
CONCEPT: Trace view for error diagnosis
QUESTION_ID: e74626f7-b40a-4839-a902-33c46a100aa6
QUESTION_KEY: Q004_TRACE_DEBUGGING_all
BASE_QUESTION_KEYS: Q004_TRACE_DEBUGGING
QUESTION_TEXT: Which of the following describes how LangSmith's trace view helps with debugging?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand how trace views enable effective debugging of agent failures
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: a45bec71-5aa9-4ba3-830f-833a5addeee0
OPTION_1: It displays specific error codes and messages directly in the trace
OPTION_2_ID: 4f8e15fd-dbc6-4a24-8fc8-a2b60bc6eae1
OPTION_2: It identifies which tool call caused the failure in the execution chain
OPTION_3_ID: 3ed2cb79-6a40-43e8-bb91-b0b726f7563d
OPTION_3: It pinpoints the exact step where the error occurred in the agent run
OPTION_4_ID: ec37e008-e6e9-4688-ab81-d1a98fe92eb4
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct because all three statements accurately describe distinct debugging capabilities of the trace view: displaying error codes (e.g., ServerError 503), showing which tool failed, and revealing the exact point in the execution chain where the error broke.
BLOOM_LEVEL: Understand
-END-
TOPIC: LangSmith Observability
SUB_TOPIC: Debugging with Traces
CONCEPT: Trace view limitations and capabilities
QUESTION_ID: 9296310b-7fbe-48c7-96ac-2c3cd4375c39
QUESTION_KEY: Q004_TRACE_DEBUGGING_none
BASE_QUESTION_KEYS: Q004_TRACE_DEBUGGING
QUESTION_TEXT: Which of the following is NOT a capability of LangSmith's trace view?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand what trace views can and cannot do for debugging
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: a4884bb2-9012-4953-b794-894bd9ba8c43
OPTION_1: Showing the exact error code and which tool call failed
OPTION_2_ID: 6b4a1e13-c857-4966-b21b-1c4cc41a70f4
OPTION_2: Automatically fixing errors without requiring code changes
OPTION_3_ID: 5fa5e1de-b1e4-4431-a19e-b39116526c6d
OPTION_3: Revealing the exact point in the execution chain where an error occurred
OPTION_4_ID: f6d864f9-4022-4615-890a-3cae359a6caf
OPTION_4: None of the given options
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct because the trace view is a diagnostic tool—it shows what went wrong and where, but it does not automatically fix errors. Developers must use the trace information to understand the failure and then modify their code or configuration to resolve it.
BLOOM_LEVEL: Understand
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Debugging and Prompt Playground
CONCEPT: debugging_with_trace_view
QUESTION_ID: d2b9d9ea-1e7d-4f24-91c0-ff414356b593
QUESTION_KEY: Q004_TRACE_DEBUGGING_match
BASE_QUESTION_KEYS: Q004_TRACE_DEBUGGING
QUESTION_TEXT: Match each debugging scenario from List I with the corresponding capability from List II that LangSmith's trace view provides.
**List I**
A. An agent run fails with a `ServerError (503 UNAVAILABLE)`
B. You need to know which step in the execution chain caused the failure
C. You want to understand what input was sent to a failed tool call
**List II**
1. Shows the exact point in the chain where the error occurred
2. Displays the error directly in the trace view
3. Reveals the full input data for that tool call
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: debugging_with_trace_view
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 4345e6c0-b32a-4ccc-8ad4-da1a25d0d49d
OPTION_1: A-2, B-1, C-3
OPTION_2_ID: ff953017-7615-4acb-b82a-90831fa66493
OPTION_2: A-1, B-2, C-3
OPTION_3_ID: c83899aa-f699-487f-8453-3238c99819bf
OPTION_3: A-3, B-1, C-2
OPTION_4_ID: 2ecd596e-bafc-4f06-a5a3-239d9bbb9bfd
OPTION_4: A-2, B-3, C-1
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the trace view displays errors directly (A-2), shows which tool call failed and where in the chain it broke (B-1), and reveals the full input and output metadata for each step (C-3), providing complete debugging visibility.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Debugging and Prompt Playground
CONCEPT: using_prompt_playground
QUESTION_ID: c3376340-a0d1-40eb-87b2-2c3f79be31a3
QUESTION_KEY: Q005_PLAYGROUND_WORKFLOW_v2
BASE_QUESTION_KEYS: Q005_PLAYGROUND_WORKFLOW
QUESTION_TEXT: Why would you use the LangSmith Prompt Playground before updating your agent's code?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: using_prompt_playground
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 2a101035-ddf7-41fa-9b60-926fa90855cf
OPTION_1: To test new instructions with sample data and verify the response before making real changes
OPTION_2_ID: e5d55998-c8a7-4cbd-89ca-b3adcf2181b7
OPTION_2: To permanently replace the system prompt without needing to modify the codebase
OPTION_3_ID: dc0c84c1-1110-4ace-b2f6-8050b98d768c
OPTION_3: To run a complete trace of every possible prompt variation automatically
OPTION_4_ID: 7fd5eca5-e640-417b-b8b8-d924be9f4370
OPTION_4: To debug errors that occurred during the previous agent execution
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the Prompt Playground allows you to test new instructions and see how the model responds before committing any changes to the actual code.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Debugging and Prompt Playground
CONCEPT: using_prompt_playground
QUESTION_ID: 7f3df5f3-8438-4385-aed2-35b17ceb762d
QUESTION_KEY: Q005_PLAYGROUND_WORKFLOW_fill
BASE_QUESTION_KEYS: Q005_PLAYGROUND_WORKFLOW
QUESTION_TEXT: The \_\_\_\_\_\_\_ lets you test a different instruction to see if it fixes a problem without updating the actual code yet.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: using_prompt_playground
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 349de6d6-8d29-418d-aded-96c10ed86a96
OPTION_1: Prompt Playground
OPTION_2_ID: 6d56a341-71ce-4013-bb98-79d9e7b8ce26
OPTION_2: Monitoring Dashboard
OPTION_3_ID: 1338b292-f879-4906-98b1-d1131401e47a
OPTION_3: Trace View
OPTION_4_ID: 8146d7d6-234f-497f-bd05-5bb516969f92
OPTION_4: Debugging Console
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the Prompt Playground is the LangSmith feature that allows you to test new instructions with sample data before making any real changes to the actual code.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Debugging and Prompt Playground
CONCEPT: using_prompt_playground
QUESTION_ID: 84a1ab68-0978-4c6f-be19-c44da9d5990a
QUESTION_KEY: Q005_PLAYGROUND_WORKFLOW_tf_true
BASE_QUESTION_KEYS: Q005_PLAYGROUND_WORKFLOW
QUESTION_TEXT: You can use the LangSmith Prompt Playground to try a new instruction with sample data before updating your actual agent code.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: using_prompt_playground
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: dab6a115-55c4-4972-8600-6e378ecfb7a3
OPTION_1: True
OPTION_2_ID: 46e09ccc-f553-40f5-ac09-b90295b02251
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because the material explicitly states that the Playground allows you to test new instructions with sample data and hit Run to see how it responds before making any real changes.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Debugging and Prompt Playground
CONCEPT: using_prompt_playground
QUESTION_ID: 447391b4-6763-4782-a8f5-3db7d3526e12
QUESTION_KEY: Q005_PLAYGROUND_WORKFLOW_tf_false
BASE_QUESTION_KEYS: Q005_PLAYGROUND_WORKFLOW
QUESTION_TEXT: The Prompt Playground is designed to permanently replace the agent's system prompt without touching the codebase.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: using_prompt_playground
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: a8d9f847-f73b-48e7-a54e-4e2923fb3874
OPTION_1: True
OPTION_2_ID: a875ae5f-bcee-47be-a365-a6a2559b6ca4
OPTION_2: False
CORRECT_OPTION: OPTION_2
EXPLANATION: OPTION_2 is correct because the Playground is used to test instructions first before deciding whether to update the actual code, not to permanently replace the prompt without code changes.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Debugging and Prompt Playground
CONCEPT: using_prompt_playground
QUESTION_ID: 0bba962e-a1b6-4d19-ada3-3445f851efcc
QUESTION_KEY: Q005_PLAYGROUND_WORKFLOW_sb_two
BASE_QUESTION_KEYS: Q005_PLAYGROUND_WORKFLOW
QUESTION_TEXT: Statement I: The Prompt Playground allows you to select a model and write new instructions before running them. Statement II: Changes made in the Playground are automatically applied to the agent's actual code.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: using_prompt_playground
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: 58e129a4-c575-4bc1-9e3b-fd61cf36b727
OPTION_1: Only Statement I
OPTION_2_ID: 1e6eea8a-4167-4402-b0ad-247b3394362f
OPTION_2: Only Statement II
OPTION_3_ID: b64e60a8-8f77-45d3-a786-d530a081b1be
OPTION_3: Both Statement I and Statement II
OPTION_4_ID: 75d0beca-4e63-472f-a07b-87553a0a5527
OPTION_4: Neither Statement I nor Statement II
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because Statement I accurately describes the Playground workflow (choosing a model and writing new instructions), while Statement II is false—the Playground is for testing before making real changes, not for automatic application.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability
SUB_TOPIC: Prompt Playground
CONCEPT: Playground workflow for testing
QUESTION_ID: 1ddf9bdc-d4ff-4a45-9ffa-69582cbe2157
QUESTION_KEY: Q005_PLAYGROUND_WORKFLOW_all
BASE_QUESTION_KEYS: Q005_PLAYGROUND_WORKFLOW
QUESTION_TEXT: Which of the following are steps in the Prompt Playground workflow?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the process of testing prompts before updating code
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: b413c678-aec5-4d5e-8384-a00621e18e6b
OPTION_1: Open the Playground and select your model
OPTION_2_ID: 0f8433fb-7483-4c1b-aefd-94e971fd03af
OPTION_2: Write new instructions and provide sample data
OPTION_3_ID: 6013e12e-1eec-4b73-9808-13a4f795347d
OPTION_3: Hit Run to test the response before making real changes
OPTION_4_ID: f3763495-9ebc-4db8-89f4-1bcf7bad44cb
OPTION_4: All of the given options
CORRECT_OPTION: OPTION_4
EXPLANATION: OPTION_4 is correct because all three options describe distinct, sequential steps in the Prompt Playground workflow: opening and configuring the environment, writing and testing new instructions, and running to verify before committing changes to the actual code.
BLOOM_LEVEL: Understand
-END-
TOPIC: LangSmith Observability
SUB_TOPIC: Prompt Playground
CONCEPT: Playground actions and their purposes
QUESTION_ID: b2f96949-c9cb-44ee-90b5-80e6d74018b4
QUESTION_KEY: Q005_PLAYGROUND_WORKFLOW_match
BASE_QUESTION_KEYS: Q005_PLAYGROUND_WORKFLOW
QUESTION_TEXT: Match each Prompt Playground action with its purpose.
| Action | Purpose |
|---|---|
| A) Open the Playground | 1) Provide sample data and new prompts to test |
| B) Write new instructions | 2) Access the model selection and environment setup |
| C) Hit Run | 3) Execute the test and verify the response before code changes |
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: Understand the sequence and purpose of each Playground action
CODE: NA
CODE_LANGUAGE: NA
OPTION_1_ID: f77595e1-60f5-4ba1-b968-64f8a8e352d4
OPTION_1: A-2, B-1, C-3
OPTION_2_ID: f0fba273-fa0a-4f40-b0f9-4746948f6f84
OPTION_2: A-1, B-3, C-2
OPTION_3_ID: bd7a35d4-ea97-4987-86d2-fbd058909449
OPTION_3: A-3, B-2, C-1
OPTION_4_ID: 2741c841-7b5d-47da-b106-dc217be0afdb
OPTION_4: A-2, B-3, C-1
CORRECT_OPTION: OPTION_1
EXPLANATION: OPTION_1 is correct because opening the Playground (A) involves selecting your model and environment (2), writing new instructions (B) means providing sample data and new prompts (1), and hitting Run (C) executes the test to verify the response before making real changes (3).
BLOOM_LEVEL: Understand
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Tracing Custom Functions
CONCEPT: tracing_custom_functions
QUESTION_ID: f3a70d1b-2fee-417c-a612-748afcb1911d
QUESTION_KEY: Q006_TRACEABLE_DECORATOR_cotf
BASE_QUESTION_KEYS: Q006_TRACEABLE_DECORATOR
QUESTION_TEXT: When a plain Python function is decorated with @traceable and called, the function's output is recorded in LangSmith as a named run, but the function's return value and behavior remain unchanged.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: tracing_custom_functions
CODE: from langsmith import traceable
@traceable
def classify_news(headline: str) -> str:
    if "profit" in headline.lower():
        return "positive"
    return "neutral"
output = classify_news("Market crash today")
print(output)
CODE_LANGUAGE: PYTHON
OPTION_1_ID: b410c19f-4fb0-4969-85a2-4fce5497d6f6
OPTION_1: True
OPTION_2_ID: 339e3421-1d13-42e0-9b2d-164aa74146a7
OPTION_2: False
CORRECT_OPTION: OPTION_1
EXPLANATION: The @traceable decorator from langsmith adds observability by making the function appear as a named run in the trace, but it does not modify the function's logic, return value, or behavior. The function still executes normally and returns its result unchanged. In this case, "Market crash today" does not contain "profit", so it returns "neutral" just as it would without the decorator.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Tracing Custom Functions
CONCEPT: tracing_custom_functions
QUESTION_ID: e889b042-135d-4251-a35e-2d3f362a5de4
QUESTION_KEY: Q006_TRACEABLE_DECORATOR_cerr
BASE_QUESTION_KEYS: Q006_TRACEABLE_DECORATOR
QUESTION_TEXT: You are building a trading agent that uses LangSmith for observability. You have a plain Python helper function that classifies news headlines. You want this function to appear as a named run in your LangSmith trace dashboard, just like your @tool functions do. What is the error in the given code snippet?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: tracing_custom_functions
CODE: import os
os.environ["LANGSMITH_TRACING"] = "true"
def classify_news(headline: str) -> str:
    if "profit" in headline.lower() or "growth" in headline.lower():
        return "positive"
    elif "loss" in headline.lower() or "crash" in headline.lower():
        return "negative"
    return "neutral"
result = classify_news("Tesla stock surges on profit announcement")
print(result)
CODE_LANGUAGE: PYTHON
OPTION_1_ID: d88a9065-00db-4ed9-aa37-5a13331d3ca3
OPTION_1: The function is missing the @traceable decorator, so it will not appear as a named run in the LangSmith trace even though LANGSMITH_TRACING is enabled
OPTION_2_ID: 51e2e879-004f-4a1f-8896-ae268afe7025
OPTION_2: The function requires the @tool decorator instead of @traceable to record in LangSmith
OPTION_3_ID: ed222cba-e7a9-486c-a0a2-c846a2074bee
OPTION_3: The headline string contains too many words and will cause a parsing error
OPTION_4_ID: fcce3ee0-9cf5-4f2c-839d-2f65e8325a7d
OPTION_4: The function cannot execute without importing the langsmith library first
CORRECT_OPTION: OPTION_1
EXPLANATION: The code runs without errors as plain Python. However, the requirement stated in the question is to make this function appear as a named run in LangSmith's trace dashboard. Plain Python functions are not automatically recorded by LangSmith—only @tool functions are. To satisfy the requirement of making this function visible in the trace, it must be decorated with @traceable from the langsmith library. Without @traceable, the function executes normally but produces no trace record in LangSmith, failing to meet the observability goal.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Tracing Custom Functions
CONCEPT: tracing_custom_functions
QUESTION_ID: 4ae04813-4233-46d7-a54e-29d05380bb2b
QUESTION_KEY: Q006_TRACEABLE_DECORATOR_cfix
BASE_QUESTION_KEYS: Q006_TRACEABLE_DECORATOR
QUESTION_TEXT: What is the minimal fix needed so that the given function is recorded as a named run in LangSmith?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: tracing_custom_functions
CODE: import os
os.environ["LANGSMITH_TRACING"] = "true"
def classify_news(headline: str) -> str:
    if "profit" in headline.lower() or "growth" in headline.lower():
        return "positive"
    elif "loss" in headline.lower() or "crash" in headline.lower():
        return "negative"
    return "neutral"
result = classify_news("Apple reports record App Store revenue")
print(result)
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 440701af-5020-4910-a9db-ec1f950be1a2
OPTION_1: Add `from langsmith import traceable` and decorate the function with `@traceable`
OPTION_2_ID: 7553726f-2861-4f1d-912c-af0ce101f71a
OPTION_2: Add `from langsmith import tool` and decorate the function with `@tool`
OPTION_3_ID: 2dbd5db6-ebc5-44d3-a004-39e37b165c61
OPTION_3: Change the function name to `@traceable_classify_news`
OPTION_4_ID: 9184cc53-0149-4fb8-a97e-daa516b99ea3
OPTION_4: Add a print statement inside the function to log the trace manually
CORRECT_OPTION: OPTION_1
EXPLANATION: According to the reading material, plain Python functions are not automatically traced. To make a plain Python function appear as a named run in LangSmith, it must be imported from langsmith and decorated with @traceable. This is the minimal change required—no other modifications to the function logic or structure are needed. The @tool decorator is for LangChain tools, not for tracing plain helper functions.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Tracing Custom Functions
CONCEPT: tracing_custom_functions
QUESTION_ID: 3794490b-c505-4492-bfbc-43b8745ce51b
QUESTION_KEY: Q006_TRACEABLE_DECORATOR_cfun
BASE_QUESTION_KEYS: Q006_TRACEABLE_DECORATOR
QUESTION_TEXT: What does the given code snippet accomplish?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_MULTIPLE_CHOICE
LEARNING_OUTCOME: tracing_custom_functions
CODE: import os
from langsmith import traceable
os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_API_KEY"] = "your-api-key"
os.environ["LANGSMITH_PROJECT"] = "news-classifier"
@traceable
def classify_news(headline: str) -> str:
    if "profit" in headline.lower() or "growth" in headline.lower():
        return "positive"
    elif "loss" in headline.lower() or "crash" in headline.lower():
        return "negative"
    return "neutral"
classify_news("Company announces record earnings")
CODE_LANGUAGE: PYTHON
OPTION_1_ID: 203e0bb2-284e-4f97-a446-335285596846
OPTION_1: It defines a helper function that classifies news headlines and ensures the function's execution is recorded as a named run in the LangSmith trace
OPTION_2_ID: edfe41ea-58e0-4003-90d5-5bbb1f66bb17
OPTION_2: It converts the classify_news function into a LangChain agent tool
OPTION_3_ID: 78ece190-5c11-4f86-a2e2-9e1c6e36364a
OPTION_3: It caches the results of the classify_news function to improve performance
OPTION_4_ID: a786dd52-a22a-43e1-8fc4-86e36abedc4c
OPTION_4: It sends the classification result directly to the LangSmith dashboard without storing it
CORRECT_OPTION: OPTION_1
EXPLANATION: The code sets up LangSmith environment variables for tracing, defines a plain Python helper function decorated with @traceable, and calls it. The @traceable decorator makes the function appear as a named run in the LangSmith trace, providing observability into the function's execution. This is the core purpose—to trace custom helper functions the same way @tool functions are traced.
BLOOM_LEVEL: UNDERSTAND
-END-
TOPIC: LangSmith Observability
SUB_TOPIC: Custom Function Tracing
CONCEPT: @traceable decorator behavior
QUESTION_ID: 83610692-043c-401b-af43-206c4e2f8404
QUESTION_KEY: Q006_TRACEABLE_DECORATOR_ctxt
BASE_QUESTION_KEYS: Q006_TRACEABLE_DECORATOR
QUESTION_TEXT: What is the output of the given code snippet?
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: CODE_ANALYSIS_TEXTUAL
LEARNING_OUTCOME: Predict the output of a @traceable function based on its logic
CODE: from langsmith import traceable
@traceable
def classify_news(headline: str) -> str:
    if "profit" in headline.lower() or "growth" in headline.lower():
        return "positive"
    elif "loss" in headline.lower() or "crash" in headline.lower():
        return "negative"
    return "neutral"
result = classify_news("Stock market experiences significant loss")
print(result)
CODE_LANGUAGE: PYTHON
INPUT: 
OUTPUT: negative
EXPLANATION: The headline "Stock market experiences significant loss" contains the word "loss", which matches the second condition in the function. Therefore, the function returns "negative" and prints it. The @traceable decorator records this execution as a named run in LangSmith but does not change the function's output.
BLOOM_LEVEL: Understand
-END-
TOPIC: LangSmith Observability and Tracing
SUB_TOPIC: Tracing Custom Functions
CONCEPT: tracing_custom_functions
QUESTION_ID: 3b604658-9f39-4875-b876-506fbb28a45f
QUESTION_KEY: Q006_TRACEABLE_DECORATOR_cfib
BASE_QUESTION_KEYS: Q006_TRACEABLE_DECORATOR
QUESTION_TEXT: Fill in the blank to make the given function traceable in LangSmith as a named run.
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: FIB_CODING
LEARNING_OUTCOME: tracing_custom_functions
CODE: from langsmith import traceable
<InlineBlank>@traceable</InlineBlank>
def classify_news(headline: str) -> str:
    if "profit" in headline.lower() or "growth" in headline.lower():
        return "positive"
    elif "loss" in headline.lower() or "crash" in headline.lower():
        return "negative"
    return "neutral"
result = classify_news("Apple reports record growth")
print(result)
CODE_LANGUAGE: PYTHON
INPUT_1: 
OUTPUT_1: positive
EXPLANATION: The @traceable decorator from langsmith must be applied to the function to make it appear as a named run in the LangSmith trace. Without this decorator, plain Python helper functions are not automatically recorded. Once decorated, the function executes normally and returns "positive" because the headline contains "growth".
BLOOM_LEVEL: UNDERSTAND
-END-
