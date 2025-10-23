# Strands Agents 시작하기

이 가이드는 Strands Agents의 기본 개념을 이해하고 첫 번째 Agent를 실행하는 데 도움을 줍니다.

## 사전 요구사항

- Python 3.10 이상
- 적절한 권한으로 구성된 AWS 계정
- Python 프로그래밍에 대한 기본 이해

## 설치

pip을 사용하여 Strands Agents와 도구 패키지를 설치합니다:

```bash
pip install strands-agents strands-agents-tools
```

## 기본 개념

Strands Agents는 AWS 서비스와 상호작용하고 복잡한 작업을 수행할 수 있는 AI Agent를 구축하기 위한 프레임워크입니다. 주요 구성 요소는 다음과 같습니다:

1. **Agent**: 대화를 관리하고 도구를 조율하는 핵심 구성 요소
2. **Model**: Agent를 구동하는 기본 LLM (Large Language Model)
3. **Tools**: Agent가 특정 작업을 수행하는 데 사용할 수 있는 함수
4. **Sessions and State**: 상호작용 간에 대화 기록과 Agent 상태를 유지하는 메커니즘
5. **Agent Loop**: Agent가 입력을 받고, 처리하고, 응답을 생성하는 프로세스 흐름
6. **Context Management**: Agent가 메모리와 검색을 포함하여 대화 컨텍스트를 유지하고 관리하는 방법

## 빠른 시작 가이드

이 디렉토리의 `01-first-agent.ipynb` 노트북은 다음에 대한 코드 예제와 함께 포괄적인 가이드를 제공합니다:

1. **간단한 Agent 생성**: 시스템 프롬프트로 기본 Agent를 초기화하는 방법 학습
2. **Tools 추가**: 내장 및 커스텀 도구로 Agent를 향상시키는 방법 발견
3. **로깅 구성**: 디버깅 및 모니터링을 위한 적절한 로깅 설정
4. **Agent 커스터마이징**: 다양한 Model을 선택하고 매개변수 구성

## 예제 실행

이 폴더에는 시작하는 데 도움이 되는 시작 노트북과 간단한 사용 사례가 포함되어 있습니다:

1. **01-first-agent.ipynb**: 포괄적인 빠른 시작 가이드와 사용 사례가 포함된 Jupyter 노트북입니다.
여기서 다음을 구축합니다:
![Architecture](./images/agent_with_tools.png)

그리고 Recipe Agent:

![Architecture](./images/interactive_recipe_agent.png)


2. **02-simple-interactive-usecase/**: CLI를 통해 실행할 간단한 인터랙티브 요리/Recipe Agent가 포함된 디렉토리입니다.


인터랙티브 Agent를 실행하려면:

1. 디렉토리로 이동: `cd 02-simple-interactive-usecase`
2. 요구사항 설치: `pip install -r requirements.txt`
3. 스크립트 실행: `python recipe_bot.py`

## 리소스

- 더 자세한 가이드는 [Strands 문서](https://strandsagents.com/latest/user-guide/quickstart/)를 탐색하세요
- [Sessions and State](https://strandsagents.com/latest/user-guide/concepts/agents/sessions-state)에 대해 더 알아보세요
- [Agent Loop](https://strandsagents.com/latest/user-guide/concepts/agents/agent-loop/)를 이해하세요
- [Context Management](https://strandsagents.com/latest/user-guide/concepts/agents/context-management/)에 대해 자세히 알아보세요
- 사전 구현된 도구는 [strands-agents-tools](https://github.com/strands-agents/tools) 저장소를 확인하세요
- 시스템 프롬프트를 커스터마이징하고 관련 도구를 추가하여 자신만의 작업별 Agent 구축을 시도해보세요

Strands Agents로 즐거운 구축을 하세요! 🚀