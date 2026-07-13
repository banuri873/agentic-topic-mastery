# Introduction

In our previous sessions, we learned about Context Engineering, Context Engineering vs Prompt Engineering, four core techniques of Context Engineering, and common failures and fixes.

We built the SkillMap Agent using LangChain with Google Gemini, Tavily, and JSearch to deliver market insights and live job links, and also developed the DocuChat RAG application with a complete document-to-vector pipeline along with an AI-Powered Conversational Interview Assistant.

Now in this unit, we will learn how to integrate external tools using MCP in LangChain agents, configure MCP clients, and retrieve tools from MCP servers.

# Integrate external tools using MCP
## Model Context Protocol

MCP is a protocol for providing the context to the models.

*   **Model** — LLMs / AI Agents
*   **Context** — Information on how and when to use the tools
*   **Protocol** — Set of rules to follow for communication

MCP standardizes how AI applications interact with external systems:

*   Prompts
*   Tools
*   Resources

### Core Components

*   **MCP Host** — The application that contains the LLM
*   **MCP Client** — Maintains a dedicated connection to one MCP server to access the tools, resources or prompts
*   **MCP Server** — External systems that provide tools/capabilities that our agent can use (like Google Drive, Slack, LinkedIn)

###How to Integrate External Tools Using MCP in SkillMap Agent

**Initial Code**
<a href="https://colab.research.google.com/drive/1YscNUyhOFvp7MVuExmZ5I8aqv_8BwKMO#scrollTo=FjVX3AO0Tqdi" target="_blank">SkillMap Agent Colab</a>

## Integrating MCP in SkillMap Agent

### LangChain MCP Adapters

LangChain provides a package called `langchain-mcp-adapters` which allows agents to use tools defined on MCP servers.

```bash
!pip install langchain-mcp-adapters
```

### Configuring the MCP Client

`langchain-mcp-adapters` provides `MultiServerMCPClient` to manage connections to MCP servers simultaneously.

```python
from langchain_mcp_adapters.client import MultiServerMCPClient
```

We need to initialize the `MultiServerMCPClient` with a dictionary defining the connection details for our MCP servers.

#### MultiServerMCPClient - Syntax

```python
client = MultiServerMCPClient(
    {
        "weather": {
            "transport": "How to communicate with the server",
            "url": "Where the MCP server is running",
            "headers": {
                "HTTP headers sent with each request",
            },
        }
    }
)
```

*  `client = MultiServerMCPClient` Creates a client object that can connect to multiple MCP servers
*   `"weather"` — A custom name you choose to identify this server

### Ways to Integrate MCP Servers

MCP supports two primary ways to communicate with an MCP server:

1.  **Streamable HTTP** — Uses HTTP POST requests for client-to-server communication
2.  **STDIO** — Uses standard input/output streams and recommended for local deployments

### Integrating MCP in SkillMap Agent

Let's start by setting up our MCP client for the SkillMap Agent:

```python
from langchain_mcp_adapters.client import MultiServerMCPClient

client = MultiServerMCPClient(
    {
        "mcp_tavily": {
            "transport": "http",
            "url": "????",
        }
    }
)
```

## MCP Servers List

MCP servers are available from multiple sources:

* <a href="https://platform.composio.dev/" target="_blank">Composio</a>
* <a href="https://smithery.ai" target="_blank">Smithery</a>
* <a href="https://pipedream.com/" target="_blank">Pipedream</a>
* <a href="https://github.com/modelcontextprotocol/servers" target="_blank">MCP (Model Context Protocol Servers)</a>
* <a href="https://mcp.so/" target="_blank">MCP.so</a>

### Using Composio for MCP Servers

- **Composio** is a platform that provides MCP servers to connect tools to our agent.

## Configuring MCP Server

### Steps

1.  Get Composio MCP server URL for Tavily Search
2.  Configure and connect to the MCP server using the MCP Client

### Creating MCP Servers

- Go to MCP <a href="https://platform.composio.dev/" target="_blank">Composio</a> dashboard and login
2.  Go to MCP Configs and Create Config
- Select Dedicated Server and Create Server for Tavily with All Tools 
- Connect account with Tavily API key
- Copy the HTTP endpoint 


### Integrating MCP in SkillMap Agent with Composio URL

```python
from langchain_mcp_adapters.client import MultiServerMCPClient

client = MultiServerMCPClient(
    {
        "mcp_tavily": {
            "transport": "http",
            "url": "https://backend.composio.dev/v3/mcp/a339a263-23f2-470b-9bea-e5ce36dc9531/mcp?user_id=pg-test-763f4e60-308c-417a-821c-c66b46b29d7e",
        }
    }
)
```

