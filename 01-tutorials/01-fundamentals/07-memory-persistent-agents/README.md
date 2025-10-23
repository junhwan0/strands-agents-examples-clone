# 메모리 지속성 Agent

이 튜토리얼은 지속적인 메모리를 활용하여 여러 상호작용에서 정보를 기억할 수 있는 Strands Agent를 구축하는 방법을 보여줍니다. 메모리 지속성을 통해 Agent는 컨텍스트를 유지하고 재시작된 후에도 이전 대화의 정보를 기억할 수 있습니다.

## 주요 개념

- **Agent Memory**: Agent가 이전 대화의 정보를 저장하고 회상할 수 있게 합니다
- **Persistence**: 정보가 Agent를 재시작한 후에도 사용 가능하게 유지됩니다
- **Vector Storage**: 벡터 임베딩을 사용하여 의미적으로 유사한 정보를 저장하고 검색합니다
- **Implementation**: [mem0.ai](https://mem0.ai)의 `mem0_memory` 도구를 사용합니다

## Memory Backend 옵션

이 튜토리얼은 세 가지 다른 메모리 백엔드 구성을 지원합니다:

1. **OpenSearch Serverless** (AWS 환경에 권장):
   - 벡터 저장을 위한 완전 관리형 AWS 서비스
   - AWS 자격 증명 및 권한이 필요합니다
   - 제공된 스크립트로 자동 배포됩니다

2. **FAISS** (로컬 개발용 기본값):
   - 외부 서비스가 필요하지 않은 로컬 벡터 저장소
   - 개발 및 테스트에 적합합니다
   - 프로세스가 종료되면 메모리가 손실됩니다

3. **Mem0 Platform**:
   - [mem0.ai](https://mem0.ai)의 클라우드 기반 메모리 서비스
   - Mem0 API 키가 필요합니다
   - 구성 세부사항은 노트북을 참조하세요

## 사용 사례

- 사용자 선호도를 기억하는 개인 어시스턴트
- 대화 컨텍스트를 유지하는 고객 지원 봇
- 학습 진행 상황을 추적하는 교육용 Agent
- 회사별 정보를 기억하는 기업 어시스턴트
- 대화 기록이 가치를 더하는 모든 애플리케이션

## 시작하기

### 전제 조건
- Python 3.10+
- 적절한 권한이 있는 AWS 계정 (OpenSearch 옵션용)
- Amazon Bedrock에서 활성화된 Anthropic Claude Model

### 옵션 1: 인터랙티브 노트북
포함된 Jupyter 노트북을 실행하여 Strands Agent의 메모리 개념과 구현을 이해하세요: `./personal_agent_with_memory.ipynb`

### 옵션 2: 명령줄 데모
인터랙티브 채팅 경험을 위해:

1. 종속성 설치:
   ```
   pip install -r requirements.txt
   ```

2. OpenSearch serverless 리소스 생성:
   ```
   sh prereqs/deploy_OSS.sh
   ```

3. Agent 실행:
   ```
   python personal_agent_with_memory.py
   ```

4. 질문하거나 정보를 제공하여 Agent와 상호작용:
   - "커피보다 차를 선호한다는 것을 기억해줘"라고 시도해보세요
   - 나중에 "내가 마시기 선호하는 것은 무엇인가요?"라고 물어보세요
   - "memory"라고 말하면 저장된 모든 메모리를 나열합니다

5. 완료되면 OpenSearch 리소스를 삭제하세요:
   ```
   sh prereqs/cleanup_OSS.sh
   ```

## Memory 작업

Agent는 세 가지 주요 메모리 작업을 지원합니다:

- **store**: 나중에 검색할 수 있도록 중요한 정보를 저장합니다
- **retrieve**: 쿼리를 기반으로 관련 메모리에 액세스합니다
- **list**: 저장된 모든 메모리를 봅니다

## 실험 아이디어

- Agent에게 개인적인 사실을 말하고 나중 대화에서 회상을 확인해보세요
- 상호작용 사이에 Agent를 재시작하여 메모리 지속성을 테스트해보세요
- 비지속성 Agent와 비교하여 사용자 경험의 차이를 확인해보세요
- 다양한 유형의 정보를 시도하여 Agent가 무엇을 가장 잘 기억하는지 확인해보세요
- Agent가 메모리를 사용하여 더 개인화된 응답을 제공하는 방법을 탐색해보세요

## 아키텍처

튜토리얼은 두 가지 가능한 아키텍처를 보여줍니다:

1. **OpenSearch Serverless**: 프로덕션 사용을 위한 AWS 관리형 벡터 데이터베이스
2. **Mem0 Platform**: 간소화된 배포를 위한 클라우드 기반 메모리 서비스

아키텍처 다이어그램과 자세한 설명은 노트북을 참조하세요.