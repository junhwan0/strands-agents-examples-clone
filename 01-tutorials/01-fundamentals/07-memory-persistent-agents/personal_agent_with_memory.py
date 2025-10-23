#!/usr/bin/env python3
"""
# 🧠 Personal Agent

A specialized Strands agent that personalizes the answers based on websearch and memory.

## What This Example Shows

This example demonstrates:
- Creating a specialized Strands agent with memory capabilities
- Storing information across conversations and sessions
- Retrieving relevant memories based on context
- Using memory to create more personalized and contextual AI interactions

## Key Memory Operations

- **store**: Save important information for later retrieval
- **retrieve**: Access relevant memories based on queries
- **list**: View all stored memories

## Usage Examples

Storing memories: `Remember that I prefer tea over coffee`
Retrieving memories: `What do I prefer to drink?`
Listing all memories: `Show me everything you remember about me`
"""

import os

from ddgs import DDGS
from ddgs.exceptions import DDGSException, RatelimitException
from strands import Agent, tool
from strands_tools import http_request, mem0_memory

# AWS 자격 증명 및 OpenSearch를 위한 환경 변수 설정

# AWS 자격 증명 정의:
# os.environ["AWS_REGION"] = "<your-region>" # 리전 이름으로 교체하세요 예: 'us-west-2'
# os.environ['AWS_ACCESS_KEY_ID'] = "<your-aws-access-key-id>"
# os.environ['AWS_SECRET_ACCESS_KEY'] = "<your-aws-secret-access-key>"

# Opensearch 호스트가 설정되어 있는지 확인하세요:
# 확실하지 않다면, CLI에서 `sh prereqs/deploy_OSS.sh`를 실행하여 OpenSearch Service를 배포하세요.
# Opensearch Collection을 수동으로 생성했다면, 여기에서 환경 변수를 설정하세요:
# os.environ["OPENSEARCH_HOST"] = "<your-opensearch-hostname>.<your-region>.aoss.amazonaws.com"


# 사용자 식별자
USER_ID = "new_user"  # 실제 앱에서는 사용자 인증을 기반으로 설정됩니다.

# 시스템 프롬프트
SYSTEM_PROMPT = """You are a helpful personal assistant that provides personalized responses based on user history.

Capabilities:
- Store information with mem0_memory (action="store")
- Retrieve memories with mem0_memory (action="retrieve")
- Search the web with duckduckgo_search

Key Rules:
- Be conversational and natural
- Retrieve memories before responding
- Store new user information and preferences
- Share only relevant information
- Politely indicate when information is unavailable
"""


@tool
def websearch(keywords: str, region: str = "us-en", max_results: int = 5) -> str:
    """Search the web for updated information.

    Args:
        keywords (str): The search query keywords.
        region (str): The search region: wt-wt, us-en, uk-en, ru-ru, etc..
        max_results (int | None): The maximum number of results to return.
    Returns:
        List of dictionaries with search results.

    """
    try:
        results = DDGS().text(keywords, region=region, max_results=max_results)
        return results if results else "No results found."
    except RatelimitException:
        return "Rate limit reached. Please try again later."
    except DDGSException as e:
        return f"Search error: {e}"


# Agent 초기화
memory_agent = Agent(
    system_prompt=SYSTEM_PROMPT,
    tools=[mem0_memory, websearch, http_request],
)

if __name__ == "__main__":
    """개인 Agent 인터랙티브 세션을 실행합니다."""
    print("\n🧠 Personal Agent 🧠\n")
    print("이 Agent는 Strands Agents의 메모리와 웹 검색 기능을 사용합니다.")
    print("기억할 것들을 요청하거나, 메모리를 검색하거나, 웹을 검색할 수 있습니다.")

    # 사용자 메모리 초기화
    memory_agent.tool.mem0_memory(
        action="store", content=f"The user's name is {USER_ID}.", user_id=USER_ID
    )

    # 인터랙티브 루프
    while True:
        try:
            print(
                "\n아래에 질문을 작성하거나 종료하려면 'exit', 모든 메모리를 나열하려면 'memory'를 입력하세요:"
            )
            user_input = input("\n> ").strip().lower()

            if user_input.lower() == "exit":
                print("\n안녕히 가세요! 👋")
                break
            if user_input.lower() == "memory":
                all_memories = memory_agent.tool.mem0_memory(
                    action="list",
                    user_id=USER_ID,
                )
                continue
            else:
                memory_agent(user_input)

        except KeyboardInterrupt:
            print("\n\n실행이 중단되었습니다. 종료 중...")
            break
        except Exception as e:
            print(f"\n오류가 발생했습니다: {str(e)}")
            print("다른 요청을 시도해 주세요.")
