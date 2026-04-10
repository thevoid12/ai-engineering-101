# sample mcp server code 
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    Tool, Resource, Prompt,
    TextContent, PromptMessage
)
import asyncio
import json

# ── Create the server ──────────────────────────────────────────
server = Server("demo-server")


# ══════════════════════════════════════════════════════════════
# 1. TOOLS — things Claude can EXECUTE (like function calls)
# ══════════════════════════════════════════════════════════════

@server.list_tools()
async def list_tools():
    return [
        Tool(
            name="add_numbers",
            description="Adds two numbers together",
            inputSchema={
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"}
                },
                "required": ["a", "b"]
            }
        ),
        Tool(
            name="reverse_string",
            description="Reverses a given string",
            inputSchema={
                "type": "object",
                "properties": {
                    "text": {"type": "string"}
                },
                "required": ["text"]
            }
        )
    ]

@server.call_tool()
async def call_tool(name: str, arguments: dict):
    if name == "add_numbers":
        result = arguments["a"] + arguments["b"]
        return [TextContent(type="text", text=str(result))]

    elif name == "reverse_string":
        result = arguments["text"][::-1]
        return [TextContent(type="text", text=result)]


# ══════════════════════════════════════════════════════════════
# 2. RESOURCES — data Claude can READ (like files or DB rows)
# ══════════════════════════════════════════════════════════════

@server.list_resources()
async def list_resources():
    return [
        Resource(
            uri="data://users",
            name="User List",
            description="Returns a list of users",
            mimeType="application/json"
        ),
        Resource(
            uri="data://config",
            name="App Config",
            description="Returns app configuration",
            mimeType="application/json"
        )
    ]

@server.read_resource()
async def read_resource(uri: str):
    if uri == "data://users":
        users = [
            {"id": 1, "name": "Alice", "role": "admin"},
            {"id": 2, "name": "Bob",   "role": "viewer"}
        ]
        return json.dumps(users)

    elif uri == "data://config":
        config = {"app": "demo", "version": "1.0", "debug": False}
        return json.dumps(config)


# ══════════════════════════════════════════════════════════════
# 3. PROMPTS — reusable prompt templates Claude can use
# ══════════════════════════════════════════════════════════════

@server.list_prompts()
async def list_prompts():
    return [
        Prompt(
            name="summarize",
            description="Summarize a given text",
            arguments=[
                {"name": "text", "description": "Text to summarize", "required": True}
            ]
        )
    ]

@server.get_prompt()
async def get_prompt(name: str, arguments: dict):
    if name == "summarize":
        text = arguments.get("text", "")
        return {
            "messages": [
                PromptMessage(
                    role="user",
                    content=TextContent(
                        type="text",
                        text=f"Please summarize the following:\n\n{text}"
                    )
                )
            ]
        }


# ── Run the server over stdio ──────────────────────────────────
async def main():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())