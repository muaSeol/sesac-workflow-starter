# 문서 기반 워크플로 팀 저장소

## 약속
팀원이 각자 다른 파일을 만들어도 합쳐서 돌아가도록 아래 이름과 동작을 지킨다.
- 문서 검색 도구: doc_search.py 의 search_documents
- 유사도 기준: team_doc.py 의 THRESHOLD 한 줄
- 팀 도구 목록: team_tools.py 의 TEAM_TOOLS. 도구가 돌려주는 글은 "[도구]"로 시작한다
- 그래프: workflow_graph.py 의 build_graph(checkpointer). checkpointer 하나를 인자로 받고, 답을 만드는 노드 이름은 write_response
- State: TypedDict 로 직접 정의한다(messages 와 question_type). MessagesState 를 쓰거나 다른 State 를 상속하지 않는다
- 분류: 분류 노드는 Jev(langchain_typesafe 의 TypeSafeClassifier, 모델 jev, TIMELY_API_KEY)의 Choice 로 prompts/classify.md 의 두 유형 가운데 하나를 고른다. 첫 유형은 answer_document, 둘째 유형은 answer_tool 로 가고, 분류 노드에서 끝으로 가는 갈래는 두지 않는다
- 도구: 도구가 필요한 노드(answer_document, answer_tool)는 안에 create_agent 로 만든 에이전트를 두고, 에이전트가 새로 만든 메시지만 돌려준다. ToolNode 와 도구를 되풀이하는 조건 분기는 두지 않는다
- 근거 표시: 문서에서 찾은 내용은 [쪽 N], .md 문서에서 찾은 내용은 [문단 N], 팀 도구의 결과는 [도구]. 근거가 없으면 답은 "확인 불가"
- 분류 규칙, 노드 규칙, 답 규칙 프롬프트는 prompts 폴더의 .md 파일에 두고 코드가 읽는다. .py 안에 프롬프트 글을 적지 않는다
- 모델: 답은 ChatUpstage 의 solar-pro-4, 분류는 Jev
- 실행: uv run python ask.py 를 인자 없이 실행하면 같은 대화에서 질문을 이어 받고, 아무것도 적지 않고 Enter 를 누르면 끝난다. uv run python ask.py "질문" 은 질문 하나만 실행한다
- 출력: 질문마다 "지난 노드:", "호출한 도구:", "모델:" 세 줄
- 질문 6개 결과: check_log.md

## 규칙
- 작업 전에 design.md 를 먼저 읽는다
- 앞 일차 실습 파일의 부품 ChatUpstage, UpstageEmbeddings, PGVectorStore, StateGraph, create_agent, TypeSafeClassifier 와 호출 방식을 따른다. HTTP 로 직접 호출하거나 다른 패키지로 바꾸지 않는다
- 앞 일차에서 가져온 제공 모듈(env_tools.py, db_tools.py, rag_tools.py, prepare_db.py)은 utils 폴더에 두고 고치지 않으며 from utils.이름 import 로 가져온다
- 패키지를 더하지 않는다. 필요한 패키지는 pyproject.toml 에 이미 있으니 uv add 와 pip 을 쓰지 않는다
- 키와 DB 접속 주소는 utils/env_tools.py 의 load_env() 로 저장소 맨 위 .env 를 읽은 뒤 os.getenv 로 꺼낸다
- 요청받은 파일만 고친다. 다른 팀원이 맡은 파일은 고치지 않는다
- 답, 주석, commit 메시지는 한국어로 쓴다

## 하지 말 것
- .env 를 열거나 고치지 않는다
- API 키, DB 접속 주소, 실명, 연락처를 코드, 프롬프트, README 에 적지 않는다
- .github 폴더는 고치지 않는다
- main 브랜치에 바로 commit 하지 않는다
- 묻지 않고 파일을 지우지 않는다
