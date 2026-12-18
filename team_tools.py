"""팀 도구입니다. 도구 담당이 예시 도구 days_until 을 팀 문서에 맞게 고칩니다.

- 팀이 만드는 그래프의 도구 질문 노드(answer_tool) 안의 에이전트(create_agent)가 이 파일의 TEAM_TOOLS 를 부릅니다.
- 도구가 돌려주는 글은 반드시 "[도구]"로 시작합니다. 답을 만드는 노드(write_response)가 이 표시를 근거로 보고 답하기 때문입니다.
- 맨 아래 줄은 uv run python team_tools.py 로 도구를 직접 불러 보는 줄입니다. 도구를 고치면 이 줄도 함께 고칩니다.
"""

import datetime

from langchain_core.tools import tool
from pydantic import BaseModel, Field

TODAY = None  # 계산의 기준 날짜. None 이면 실행한 날을 씁니다(예: datetime.date(2026, 12, 23))


class DateInput(BaseModel):
    """날짜 도구가 받는 인자입니다."""

    date: datetime.date = Field(description="YYYY-MM-DD 날짜")


@tool(args_schema=DateInput)
def days_until(date: datetime.date) -> str:
    """오늘부터 YYYY-MM-DD 날짜까지 며칠 남았는지 계산합니다. 문서에 적힌 기한까지 남은 날을 물을 때 씁니다."""
    today = TODAY or datetime.date.today()
    days = (date - today).days
    return f"[도구] {today} 부터 {date} 까지 {days}일 남았습니다."  # "[도구]"로 시작합니다


days_until.handle_validation_error = "날짜는 2026-12-23 처럼 연-월-일로 적습니다."  # 없는 날짜나 다른 형식이면 이 문장이 관찰로 돌아갑니다
TEAM_TOOLS = [days_until]  # 바꿀 자리: 그래프에 붙일 팀 도구

if __name__ == "__main__":
    print(days_until.invoke({"date": "2027-01-05"}))
