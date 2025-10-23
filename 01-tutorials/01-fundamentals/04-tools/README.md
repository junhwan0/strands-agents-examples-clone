# Strands SDK로 Tool 생성하기

이 가이드는 Strands Agent를 위한 도구를 생성하는 다양한 방법을 설명합니다.

## Tool 생성 방법

### 1. `@tool` Decorator 사용하기

Tool을 생성하는 가장 간단한 방법은 Python 함수에 `@tool` decorator를 사용하는 것입니다:

```python
from strands import tool

@tool
def my_tool(param1: str, param2: int) -> str:
    """
    Description of what my tool does.
    
    Args:
        param1: Description of first parameter
        param2: Description of second parameter
        
    Returns:
        Description of what is returned
    """
    # Dummy implementation
    return f"Result: {param1}, {param2}"
```

참고: 이 방법은 Python docstring을 사용하여 도구를 문서화하고 매개변수 검증을 위해 타입 힌트를 사용합니다

### 2. TOOL_SPEC Dictionary 사용하기

도구 정의에 대한 더 많은 제어를 위해 TOOL_SPEC dictionary 방법을 사용할 수 있습니다:

```python
from strands.types.tools import ToolResult, ToolUse
from typing import Any

TOOL_SPEC = {
    "name": "my_tool",
    "description": "Description of what this tool does",
    "inputSchema": {
        "json": {
            "type": "object",
            "properties": {
                "param1": {
                    "type": "string",
                    "description": "Description of first parameter"
                },
                "param2": {
                    "type": "integer",
                    "description": "Description of second parameter",
                    "default": 2
                }
            },
            "required": ["param1"]
        }
    }
}

# Function name must match tool name
def my_tool(tool: ToolUse, **kwargs: Any) -> ToolResult:
    tool_use_id = tool["toolUseId"]
    param1 = tool["input"].get("param1")
    param2 = tool["input"].get("param2", 2)
    
    # Tool implementation
    result = f"Result: {param1}, {param2}"
    
    return {
        "toolUseId": tool_use_id,
        "status": "success",
        "content": [{"text": result}]
    }
```

이 방법은 입력 스키마 정의에 대한 더 많은 제어를 제공합니다. 여기서 성공 및 오류 상태의 명시적 처리를 정의할 수 있습니다.

참고: 이는 Amazon Bedrock Converse API 형식을 따릅니다

#### 사용법

다음과 같이 함수를 통해 또는 다른 파일에서 도구를 가져올 수 있습니다:

```python
agent = Agent(tools=[my_tool])
# or 
agent = Agent(tools=["./my_tool.py"])
```

### 3. MCP (Model Context Protocol) Tool 사용하기

Model Context Protocol을 사용하여 외부 도구를 통합할 수도 있습니다:

```python
from mcp import StdioServerParameters, stdio_client
from strands.tools.mcp import MCPClient

# Connect to an MCP server
mcp_client = MCPClient(
    lambda: stdio_client(
        StdioServerParameters(
            command="uvx", args=["awslabs.aws-documentation-mcp-server@latest"]
        )
    )
)

# Use the tools in your agent
with mcp_client:
    tools = mcp_client.list_tools_sync()
    agent = Agent(tools=tools)
```

이 방법은 MCP를 통해 외부 도구 제공자에 연결하여 다양한 서버의 도구를 허용합니다. stdio 및 HTTP 전송을 모두 지원합니다

## 모범 사례

1. **Tool 명명**: 도구에 명확하고 설명적인 이름을 사용하세요
2. **문서화**: 도구가 수행하는 작업과 매개변수에 대한 자세한 설명을 제공하세요
3. **오류 처리**: 도구에 적절한 오류 처리를 포함하세요
4. **매개변수 검증**: 처리하기 전에 입력을 검증하세요
5. **반환 값**: Agent가 이해하기 쉬운 구조화된 데이터를 반환하세요

## 예제

이 디렉토리의 예제 노트북을 확인하세요:
- [MCP Tool 사용하기](01-using-mcp-tools/mcp-agent.ipynb): Agent와 MCP 도구를 통합하는 방법을 배우세요
- [커스텀 Tool](02-custom-tools/custom-tools-with-strands-agents.ipynb): 커스텀 도구를 생성하고 사용하는 방법을 배우세요

자세한 내용은 [Strands 도구 문서](https://strandsagents.com/0.1.x/user-guide/concepts/tools/python-tools/)를 참조하세요.