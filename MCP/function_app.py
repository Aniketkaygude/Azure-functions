import azure.functions as func
import json

app = func.FunctionApp()

@app.mcp_tool_trigger(
    arg_name="name",
    tool_name="Greet",
    description="Greet with a name."
)
def greet(name):
    
    # Case 1: If it's JSON string → convert to dict
    if isinstance(name, str):
        try:
            print("string")
            name = json.loads(name)
        except:
            # If it's just plain string like "babe"
            return f"Hello {name}"
    
    # Case 2: If it's dict (full MCP payload)
    if isinstance(name, dict):
        print("dictionary")
        name = name.get("arguments", {}).get("name", "User")
        return f"Hello {name}"
    
    # Fallback
    return f"Hello User"