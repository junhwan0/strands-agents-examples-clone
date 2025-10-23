## Strands Agents의 Model Provider

Strands Agents는 여러 model provider를 지원하여 특정 사용 사례에 가장 적합한 foundation model을 선택할 수 있습니다. 이러한 유연성을 통해 다양한 기능, 비용 구조 및 deployment 옵션을 활용할 수 있는 agent를 구축할 수 있습니다.
지원되는 Model Provider

Strands Agents는 기본적으로 여러 model provider를 지원합니다:

1. [**AWS Bedrock**](https://strandsagents.com/0.1.x/user-guide/concepts/model-providers/amazon-bedrock/): Amazon의 관리형 서비스를 사용하여 Anthropic, Meta, Amazon 등 주요 Provider의 고성능 foundation model에 액세스
2. [**Anthropic**](https://strandsagents.com/0.1.x/user-guide/concepts/model-providers/anthropic/): Claude model에 대한 직접 API 액세스
3. [**Ollama**](https://strandsagents.com/0.1.x/user-guide/concepts/model-providers/ollama/): 프라이버시 또는 오프라인 사용을 위해 model을 로컬에서 실행
4. [**LiteLLM**](https://strandsagents.com/0.1.x/user-guide/concepts/model-providers/litellm/): OpenAI, Mistral 및 기타 provider를 위한 통합 인터페이스
    - **Azure OpenAI**: Microsoft Azure에서 호스팅되는 OpenAI model 활용
    - **OpenAI**: GPT-4/ gpt-4o와 같은 model에 액세스
5. [**Custom Provider**](https://strandsagents.com/0.1.x/user-guide/concepts/model-providers/custom_model_provider/): 특수한 요구사항을 위한 자체 provider 구축

## Model 튜토리얼
이 폴더에서는 두 가지 샘플을 찾을 수 있습니다:

1. [Ollama](./01-ollama-model/):
간단한 작업(`file_read`, `file_write` 및 `list_directory`)을 수행할 수 있는 로컬 파일 작업 agent의 예제를 보여줍니다. 더 많은 도구를 추가하여 더 강력하게 만들 수 있습니다.

아키텍처는 다음과 같습니다:
![Architecture](./01-ollama-model/images/architecture.png)

2. [LiteLLM을 통한 OpenAI 액세스](./02-openai-model/):
Azure를 통해 OpenAI model에 액세스할 수 있는 간단한 agent의 예제를 보여줍니다. `current_weather` 및 `current_time`과 같은 기본 도구에 액세스할 수 있습니다.

아키텍처는 다음과 같습니다:
![Architecture](./02-openai-model/images/architecture.png)


참고: 모든 model에 대해 agent 실행 중 이벤트를 가로채고 처리할 수 있는 [Callback Handler](https://strandsagents.com/0.1.x/user-guide/concepts/streaming/callback-handlers/)를 추가할 수 있습니다.