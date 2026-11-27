# Demonstration

```sh
python examples/client.py
```

An MCP stdio server exposing list_runbooks and get_runbook using the official Python SDK. Tools return synthetic local text and never execute operational commands. The client initializes a real session, discovers tools, invokes a tool and checks rejection of an unknown topic.

The MCP SDK could not be installed on the workstation because outbound package downloads are restricted. Pure tool tests run locally; the protocol demonstration awaits an installed SDK and passing CI.
