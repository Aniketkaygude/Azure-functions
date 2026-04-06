import azure.functions as func
import json

app = func.FunctionApp()

prop = json.dumps([
    {
        "propertyName": "name",
        "propertyType": "string",
        "description": "Enter your name",
        "isRequired": True
    }
])


prop2 = json.dumps([
    {
        "Name": "name",
        "Type": "string",
        "description": "Enter your name",
        "isRequired": True
    }
])

@app.mcp_tool_trigger(
    arg_name="name",   # ✅ MUST match propertyName
    tool_name="Greet",
    description="Greet with a name.",
    tool_properties=prop
)
def greet(name: str):
    name = json.loads(name)
    name = name.get("arguments").get("name")
    return f"Hello {name}"