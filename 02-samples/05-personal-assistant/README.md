# Strands Agents를 활용한 개인 어시스턴트

이 샘플은 Strands의 [agents as tools](https://strandsagents.com/latest/user-guide/concepts/multi-agent/agents-as-tools/) 기능을 사용하여 개인 어시스턴트 Agent를 구현합니다.


## 🏗️ 아키텍처 개요
![architecture](images/multi-agent-architecture.png)

## 🌟 Agent 도구들

### 📅 캘린더 어시스턴트
- **약속 생성**: 날짜, 시간, 장소, 설명과 함께 새로운 약속 예약
- **모든 약속 목록**: 예약된 모든 약속을 형식화된 목록으로 보기
- **약속 업데이트**: ID로 기존 약속 수정
- **일일 일정**: 특정 날짜의 형식화된 일정 가져오기
- **시간 인식**: 내장된 현재 시간 기능

### 💻 코딩 어시스턴트  
- **Python REPL**: PTY 지원과 상태 지속성을 갖춘 REPL 환경에서 Python 코드 실행
- **Editor**: 여러 파일에 대해 반복적으로 변경을 수행하도록 설계된 편집기 도구
- **Shell 접근**: 실시간 명령 실행 및 상호작용을 위한 PTY 지원 인터랙티브 shell 도구
- **Journal**: Strands Agent를 위한 일일 저널 관리 도구

### 🔍 검색 Agent
- **웹 검색**: 실시간 정보를 위한 Perplexity MCP Server 기반

## 🚀 시작하기

### 전제 조건
- Python 3.10+
- [Docker](https://www.docker.com/) 설치 및 실행 중
- Bedrock 접근 권한이 있는 AWS 계정
- Strands Agents 설치됨
- 필요한 Python 패키지 (requirements.txt 참조)

### 설치

1. **리포지토리 클론**:
```bash
git clone https://github.com/strands-agents/samples.git
cd 02-samples/05-personal-assistant
```

2. **Python 가상 환경 설정**:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. **의존성 설치**:
```bash
pip install -r requirements.txt
```

3. **AWS 자격 증명 구성**:
```bash
aws configure
# OR set environment variables
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=us-east-1
```

4. **Perplexity API 설정** (검색 기능용):
```bash
export PERPLEXITY_API_KEY=your_perplexity_api_key
```

### 빠른 시작

#### 캘린더 어시스턴트
```bash
python -u calendar_assistant.py
```

#### 코딩 어시스턴트
```bash
python -u coding_assistant.py
```

#### 검색 어시스턴트
```bash
python -u search_assistant.py
```

#### 개인 어시스턴트 (멀티 에이전트 협업)
```bash
python -u personal_assistant.py
```

## 🛠️ 사용 예시

### 캘린더 Agent
```
👤 You: Schedule a dentist appointment for tomorrow at 2 PM
🤖 CalendarBot: ✅ Appointment Created Successfully!
================================
📅 Date: 2024-01-15
🕐 Time: 14:00
📍 Location: Dental Clinic
📝 Title: Dentist Appointment
🆔 ID: abc123-def456-ghi789
```

### 코딩 Agent
```
👨💻 You: Create a Python function to calculate fibonacci numbers
🤖 CodingBot: I'll create an efficient fibonacci function for you...
```

### 검색 Agent 
```
👨💻 You: What is Strands Agents?
🤖 WebSearchBot: Let me search about Strands Agents...
```

### 일일 일정
```
👤 You: What's my agenda for today?
🤖 CalendarBot: 📅 Agenda for 2024-01-15:
==============================
1. 🕐 09:00 - Team Meeting
   📍 Location: Conference Room A
   🆔 ID: meeting123
```

## 🔧 구성

### 환경 변수
```bash
# AWS Configuration
AWS_ACCESS_KEY_ID=your_aws_access_key
AWS_SECRET_ACCESS_KEY=your_aws_secret_key
AWS_DEFAULT_REGION=us-east-1

# Search Integration
PERPLEXITY_API_KEY=your_perplexity_api_key
```

**즐거운 어시스팅!** 🤖✨
