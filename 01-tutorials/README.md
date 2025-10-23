# Strands SDK 시작하기

이 폴더에서는 다양한 Strands Agent 기능을 시작하는 방법에 대한 Jupyter Notebook 예제를 제공합니다.

## 기초
| 예제 | 설명                                                                        | 소개된 기능                                                                                   |
|---------|------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| F1      | [첫 번째 Strands Agent 생성](01-fundamentals/01-first-agent)                     | Agent 초기화, 기본 도구 사용, 커스텀 도구 생성                              |
| F2      | [Model Provider - OpenAI](01-fundamentals/02-model-providers/02-openai-model)     | GPT 4.0을 Model로 사용하는 Agent 생성                                                                   |
| F2      | [Model Provider - Ollama](01-fundamentals/02-model-providers/01-ollama-model)     | Ollama Model을 사용하는 Agent 생성                                                                       |
| F3      | [AWS 서비스와 연결](01-fundamentals/03-connecting-with-aws-services)    | Amazon Bedrock Knowledge Base와 Amazon DynamoDB 연결                                      |
| F4      | [도구 - MCP 도구 사용](01-fundamentals/04-tools/01-using-mcp-tools)                     | Agent에 MCP 도구 호출 통합                                                           |
| F4      | [도구 - 커스텀 도구](01-fundamentals/04-tools/02-custom-tools)                           | Agent와 함께 커스텀 도구 생성 및 사용                                                      |
| F5      | [Agent에서 스트리밍 응답](01-fundamentals/05-streaming-agent-response)       | Async Iterator 또는 Callback(Stream Handler)을 사용한 Agent 응답 스트리밍                 |
| F6      | [Bedrock Guardrail 통합](01-fundamentals/06-guardrail-integration)          | Agent에 Amazon Bedrock Guardrail 통합                                                  |
| F7      | [Agent에 메모리 추가](01-fundamentals/07-memory-persistent-agents)         | 메모리와 웹 검색 도구를 사용하는 개인 어시스턴트                                                  |
| F8     | [Observability와 Evaluation](01-fundamentals/08-observability-and-evaluation)    | Agent에 observability와 evaluation 추가                                                    |

## 멀티 Agent 시스템
| 예제 | 설명                                                | 소개된 기능                                                                                   |
|---------|------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| M1      | [Agent를 도구로 사용](02-multi-agent-systems/01-agent-as-tool) | Agent를 도구로 사용하는 멀티 Agent 협업 예제 생성                                |
| M2      | [Swarm Agent 생성](02-multi-agent-systems/02-swarm-agent) | 여러 AI Agent가 함께 작업하는 멀티 Agent 시스템 생성                   |
| M3      | [Graph Agent 생성](02-multi-agent-systems/03-graph-agent) | 정의된 통신 패턴을 가진 전문화된 AI Agent의 구조화된 네트워크 생성         |

## Deployment
| 예제 | 설명                                                      | 소개된 기능                                                                              |
|---------|------------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| D1      | [AWS Lambda Deployment](03-deployment/01-lambda-deployment)       | Agent를 AWS Lambda Function에 배포                                                  |
| D2      | [AWS Fargate Deployment](03-deployment/02-fargate-deployment)     | Agent를 AWS Fargate에 배포                                                             |