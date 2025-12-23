"""
created by 심다영
"""


import logging
from pages.agent_search_page import AgentSearchPage
from pages.agent_builder_page import AgentBuilderPage

test_data = "test_starter_talk_data"

# ========================================================
# AHCT-T115 시작 대화
# ========================================================
def test_agent_starter_talk(logged_in_driver):
    page_search = AgentSearchPage(logged_in_driver)
    page_builder = AgentBuilderPage(logged_in_driver)

    # 에이전트 탐색 클릭
    page_search.open()
    logging.info("에이전트 메뉴 오픈")
    # 만들기 버튼 클릭
    page_builder.click_agent_create_btn()
    logging.info("에이전트 만들기 페이지로 이동")
    # 이름, 한줄 소개, 규칙 입력
    page_builder.input_name(test_data)
    page_builder.input_description(test_data)
    page_builder.input_rules(test_data)
    # 시작 대화 입력
    for i in range(4):
        page_builder.input_starter(i, f"{test_data}_{i+1}")
    logging.info(f'시작 대화 1~4란에 각각 "{test_data}_1" ~ "{test_data}_4" 입력')
    # 미리 보기 새로 고침
    page_builder.refresh_preview()
    logging.info("미리 보기 새로 고침")
    # 시작 대화 클릭
    page_builder.assert_click_starter(1, test_data)
    logging.info("미리 보기에서 시작 대화 클릭")
    # 시작 대화가 채팅창에 입력되었는지 확인
    page_builder.assert_preview_answer_is_starter(1, test_data)
    logging.info("미리 보기 채팅창에 시작 대화가 입력된 것 확인")


        
