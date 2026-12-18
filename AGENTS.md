# 문서 기반 워크플로 팀 저장소

## 규칙
- 작업 전에 design.md 를 읽는다. 질문 유형, 도구, 확인 불가 기준, 그래프 구조, 역할은 design.md 에 팀이 정한 대로 만든다
- 8~11일차 실습 파일의 부품(ChatUpstage, UpstageEmbeddings, PGVectorStore, StateGraph, create_agent, TypeSafeClassifier)과 호출 방식을 따른다. HTTP 로 직접 호출하거나 다른 패키지로 바꾸지 않는다
- 답 모델은 ChatUpstage 의 solar-pro-4 를 쓴다
- 프롬프트 글은 prompts 폴더의 .md 파일에 두고 코드가 읽는다. .py 안에 프롬프트 글을 적지 않는다
- 근거 표시: 문서에서 찾은 내용은 [쪽 N], .md 문서에서 찾은 내용은 [문단 N], 팀 도구의 결과는 [도구]. 근거가 없으면 확인 불가로 답한다
- 화면은 Streamlit 으로 만들고, 답 아래에 지난 노드와 호출한 도구를 보여 준다. 앱은 Streamlit Community Cloud 에 배포한다
- 키와 DB 접속 주소는 내 컴퓨터에서는 저장소 맨 위 .env 에서, 배포한 앱에서는 Streamlit Secrets 에서 같은 이름의 환경 변수로 읽는다. 배포한 앱에는 .env 가 없으므로 .env 가 있을 때만 load_env() 를 부른다
- 필요한 패키지는 pyproject.toml 에 있으니 uv add 와 pip 을 쓰지 않는다
- 요청받은 파일만 고친다. 다른 팀원이 맡은 파일은 고치지 않는다
- 답, 주석, commit 메시지는 한국어로 쓴다

## 하지 말 것
- .env 를 열거나 고치지 않는다
- API 키, DB 접속 주소, 실명, 연락처를 코드, 프롬프트, README 에 적지 않는다
- .github 폴더는 고치지 않는다
- main 브랜치에 바로 commit 하지 않는다
- 묻지 않고 파일을 지우지 않는다
