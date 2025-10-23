# Swarm 멀티 Agent 패턴

## 개요

Swarm은 여러 Agent가 팀으로 협력하여 복잡한 작업을 해결하는 협업 Agent 오케스트레이션 시스템입니다. 기존의 순차적 또는 계층적 멀티 Agent 시스템과 달리, Swarm은 공유 컨텍스트와 작업 메모리를 통해 Agent 간의 자율적 조정을 가능하게 합니다.

다음은 swarm의 예시입니다:

![Architecture](./images/swarm_example.png)

## 주요 기능

- 공유 작업 메모리를 가진 **자체 조직화 Agent 팀**
- Agent 간 **Tool 기반 조정**
- 중앙 제어 없는 **자율적 Agent 협업**
- Agent 역량에 기반한 **동적 작업 분배**
- 공유 컨텍스트를 통한 **집단 지능**
- 텍스트, 이미지 및 기타 콘텐츠 유형을 처리하는 **멀티모달 입력 지원**

## Swarm 생성

Swarm을 생성하려면 서로 다른 전문 분야를 가진 Agent 컬렉션을 정의해야 합니다:

```python
import logging
from strands import Agent
from strands.multiagent import Swarm

# Enable debug logs and print them to stderr
logging.getLogger("strands.multiagent").setLevel(logging.DEBUG)
logging.basicConfig(
    format="%(levelname)s | %(name)s | %(message)s",
    handlers=[logging.StreamHandler()]
)

# Create specialized agents
researcher = Agent(name="researcher", system_prompt="You are a research specialist...")
coder = Agent(name="coder", system_prompt="You are a coding specialist...")
reviewer = Agent(name="reviewer", system_prompt="You are a code review specialist...")
architect = Agent(name="architect", system_prompt="You are a system architecture specialist...")

# Create a swarm with these agents
swarm = Swarm(
    [researcher, coder, reviewer, architect],
    max_handoffs=20,
    max_iterations=20,
    execution_timeout=900.0,  # 15 minutes
    node_timeout=300.0,       # 5 minutes per agent
    repetitive_handoff_detection_window=8,  # There must be >= 3 unique agents in the last 8 handoffs
    repetitive_handoff_min_unique_agents=3
)

# Execute the swarm on a task
result = swarm("Design and implement a simple REST API for a todo app")

# Access the final result
print(f"Status: {result.status}")
print(f"Node history: {[node.node_id for node in result.node_history]}")
```

## 멀티모달 입력 지원

Swarm은 ContentBlock을 사용하여 텍스트와 이미지 같은 멀티모달 입력을 지원합니다:

```python
from strands import Agent
from strands.multiagent import Swarm
from strands.types.content import ContentBlock

# Create agents for image processing workflow
image_analyzer = Agent(name="image_analyzer", system_prompt="You are an image analysis expert...")
report_writer = Agent(name="report_writer", system_prompt="You are a report writing expert...")

# Create the swarm
swarm = Swarm([image_analyzer, report_writer])

# Create content blocks with text and image
content_blocks = [
    ContentBlock(text="Analyze this image and create a report about what you see:"),
    ContentBlock(image={"format": "png", "source": {"bytes": image_bytes}}),
]

# Execute the swarm with multi-modal input
result = swarm(content_blocks)
```

## Tool로서의 Swarm

Agent는 `swarm` Tool을 사용하여 동적으로 Swarm을 생성하고 오케스트레이션할 수 있습니다:

```python
from strands import Agent
from strands_tools import swarm

agent = Agent(tools=[swarm], system_prompt="Create a swarm of agents to solve the user's query.")

agent("Research, analyze, and summarize the latest advancements in quantum computing")
```

## Swarm 설정

Swarm 생성자를 통해 동작과 안전 매개변수를 제어할 수 있습니다:

| 매개변수 | 설명 | 기본값 |
|-----------|-------------|---------|
| `max_handoffs` | 허용되는 최대 Agent 핸드오프 수 | 20 |
| `max_iterations` | 모든 Agent에 걸친 최대 총 반복 수 | 20 |
| `execution_timeout` | 총 실행 타임아웃(초) | 900.0 (15분) |
| `node_timeout` | 개별 Agent 타임아웃(초) | 300.0 (5분) |
| `repetitive_handoff_detection_window` | 핑퐁 동작을 확인할 최근 노드 수 | 0 (비활성화) |
| `repetitive_handoff_min_unique_agents` | 최근 시퀀스에서 필요한 최소 고유 노드 수 | 0 (비활성화) |

## Swarm 조정 Tool

Swarm을 생성하면 각 Agent는 조정을 위한 특별한 Tool을 자동으로 갖게 됩니다:

### Handoff Tool

Agent는 전문적인 도움이 필요할 때 다른 Agent에게 제어권을 이양할 수 있습니다:

```python
handoff_to_agent(
    agent_name="coder",
    message="I need help implementing this algorithm in Python",
    context={"algorithm_details": "..."}
)
```

## 비동기 실행

Swarm을 비동기적으로 실행할 수도 있습니다:

```python
import asyncio

async def run_swarm():
    result = await swarm.invoke_async("Design and implement a complex system...")
    return result

result = asyncio.run(run_swarm())
```

## Swarm 결과

Swarm이 실행을 완료하면 상세한 정보가 포함된 SwarmResult 객체를 반환합니다:

```python
result = swarm("Design a system architecture for...")

# Check execution status
print(f"Status: {result.status}")  # COMPLETED, FAILED, etc.

# See which agents were involved
for node in result.node_history:
    print(f"Agent: {node.node_id}")

# Get results from specific nodes
analyst_result = result.results["analyst"].result
print(f"Analysis: {analyst_result}")

# Get performance metrics
print(f"Total iterations: {result.execution_count}")
print(f"Execution time: {result.execution_time}ms")
print(f"Token usage: {result.accumulated_usage}")
```

## 안전 메커니즘

Swarm은 무한 루프를 방지하고 안정적인 실행을 보장하기 위한 여러 안전 메커니즘을 포함합니다:

1. **최대 핸드오프**: Agent 간 제어권 이양 횟수를 제한
2. **최대 반복**: 총 실행 반복 횟수를 제한
3. **실행 타임아웃**: Swarm의 최대 총 실행 시간 설정
4. **노드 타임아웃**: 개별 Agent의 실행 시간 제한
5. **반복적 핸드오프 감지**: Agent 간 무한 제어권 이양을 방지

## 모범 사례

1. **전문화된 Agent 생성**: Swarm의 각 Agent에 대해 명확한 역할 정의
2. **설명적인 Agent 이름 사용**: 이름은 Agent의 전문 분야를 반영해야 함
3. **적절한 타임아웃 설정**: 작업 복잡성과 예상 실행 시간에 따라 조정
4. **반복적 핸드오프 감지 활성화**: 핑퐁 동작을 방지하기 위해 `repetitive_handoff_detection_window`와 `repetitive_handoff_min_unique_agents`에 적절한 값 설정
5. **다양한 전문성 포함**: Swarm이 상호 보완적인 기술을 가진 Agent들로 구성되도록 보장
6. **Agent 설명 제공**: 다른 Agent들이 해당 Agent의 역량을 이해할 수 있도록 Agent에 설명 추가
7. **멀티모달 입력 활용**: 이미지를 포함한 풍부한 입력을 위해 ContentBlock 사용

## 언제 사용할지

- 여러 관점이 필요한 복잡한 문제 해결
- 창의적 아이디어 발상과 브레인스토밍
- 포괄적인 연구와 분석
- 여러 기준을 가진 의사 결정
- 다양한 도메인의 전문 지식이 필요한 작업

더 자세한 정보는 [문서](https://strandsagents.com/latest/documentation/docs/user-guide/concepts/multi-agent/swarm/)를 참조하세요.
