# Demonstration

```sh
python examples/client.py
```

An MCP stdio server exposing list_runbooks and get_runbook using the official Python SDK. Tools return synthetic local text and never execute operational commands. The client initializes a real session, discovers tools, invokes a tool and checks rejection of an unknown topic.

The MCP SDK could not be installed on the workstation because outbound package downloads are restricted. Pure tool tests run locally. The full protocol demonstration passed in [GitHub Actions run 46021865204](https://github.com/HusnainWaleed/mcp-server-lab/actions/runs/46021865204) at implementation commit `6a1f5ae264e137ef6afe8e205bd96b20d6eaa4b1`: SDK installation, session initialization, tool discovery, successful lookup and unknown-topic rejection. This is hosted CI evidence; the workstation SDK installation remains blocked.
