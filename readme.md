- this is my teaching code snippet for my ai engineering 101
- I am trying to teach people how to understand fundamentals out of all the overhyped gimmics

# mcp:
![image1](./assets/image1.png)
![image2](./assets/image2.png)
![image3](./assets/image3.png)

## drawbacks:
- bad abstraction
- latency
- too much of token consumption
- difficult to debug
- Security surface
- reliability
- Tool explosion problem

## claude need to know in mcp:
```bash
Tool(
    name="send_email",           # ← Claude uses this to call it
    description="Sends an email to a recipient. Use this when the user wants 
                 to send or compose an email.",   # ← Claude reads this to decide WHEN to use it
    inputSchema={
        "type": "object",
        "properties": {
            "to":      {"type": "string",  "description": "Recipient email address"},
            "subject": {"type": "string",  "description": "Email subject line"},
            "body":    {"type": "string",  "description": "Email body content"}
        },
        "required": ["to", "subject", "body"]   # ← Claude knows what's mandatory
    }
)
```
```bash
Resource(
    uri="data://users",          # ← the address Claude uses to read it
    name="User List",            # ← human readable name
    description="Returns all users in the system",  # ← when to use it
    mimeType="application/json"  # ← what format to expect back
)
```

```bash
Prompt(
    name="summarize",
    description="Summarizes a block of text concisely",
    arguments=[
        {"name": "text", "description": "The text to summarize", "required": True}
    ]
)
```
note: description field is everything
