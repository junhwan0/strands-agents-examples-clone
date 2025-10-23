# 기초

이 폴더는 AWS Strands로 AI Agent를 구축하는 기본 개념을 다루는 일련의 튜토리얼을 포함합니다. 각 튜토리얼은 이전 튜토리얼을 기반으로 하여 정교한 AI Agent를 만드는 데 도움이 되는 핵심 개념과 기능을 소개합니다.

## 구조

| 예제 | 설명                                                                  | 소개되는 기능                                                                                   |
|---------|------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| F1      | [첫 번째 Strands Agent 만들기](./01-first-agent)                             | Agent 초기화, 기본 도구 사용, 커스텀 도구 생성                              |
| F2      | [Model Provider - Ollama](./02-model-providers/01-ollama-model)             | Ollama Model로 Agent 생성                                                                       |
| F2      | [Model Provider - OpenAI](./02-model-providers/02-openai-model)             | GPT 4.0을 Model로 사용하여 Agent 생성                                                                   |
| F3      | [AWS 서비스와 연결](./03-connecting-with-aws-services)            | Amazon Bedrock Knowledge Base와 Amazon DynamoDB 연결                                      |
| F4      | [도구 - MCP 도구 사용](./04-tools/01-using-mcp-tools)                     | Agent에 MCP 도구 호출 통합                                                           |
| F4      | [도구 - 커스텀 도구](./04-tools/02-custom-tools)                           | Agent와 함께 커스텀 도구 생성 및 사용                                                      |
| F5      | [Agent에서 스트리밍 응답](./05-streaming-agent-response)               | Async Iterator 또는 Callback(Stream Handler)을 사용하여 Agent 응답 스트리밍                 |
| F6      | [Bedrock Guardrail 통합](./06-guardrail-integration)                  | Agent에 Amazon Bedrock Guardrail 통합                                                  |
| F7      | [Agent에 메모리 추가](./07-memory-persistent-agents)                 | 메모리와 웹 검색 도구를 사용하는 개인 어시스턴트                                                  |
| F8      | [Observability와 Evaluation](./08-observability-and-evaluation)            | Agent에 Observability와 Evaluation 추가                                                    |
