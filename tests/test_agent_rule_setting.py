"""
created by 심다영
25-12-17 확인 완료
"""
import logging
from selenium.webdriver.common.by import By
from utils.common import login, logout
from utils.constants import LOGIN_ID, LOGIN_PW
from pages.agent_search_page import AgentSearchPage
from pages.agent_builder_page import AgentBuilderPage

PROMPT = "말 끝에 test라고 붙여야한다."
QUESTION = "안녕?"

    # =================================================
    # AHCT-T108 에이전트 규칙 직접 설정하기
    # =================================================
    # 에이전트 만들기 페이지로 이동
def test_agent_rule_settiing(logged_in_driver):
    #login(driver, LOGIN_ID, LOGIN_PW)
    driver = logged_in_driver
    page = AgentBuilderPage(driver)
    # 이름과 규칙 입력
    page.go_to_agent_search()
    logging.info("에이전트 탐색 페이지 이동")
    page.click_agent_create_btn()
    logging.info("에이전트 만들기 페이지 이동")
    page.input_name(PROMPT)
    logging.info("이름 프롬포트 입력 완료")
    page.input_rules(PROMPT)
    logging.info("규칙 프롬포트 입력 완료")
    # 미리보기 새로 고침
    page.refresh_preview()
    logging.info("미리보기 새로고침 완료")
    # 미리보기에 채팅 보내기
    page.input_preview_talk(QUESTION)
    logging.info("미리보기 질문 입력 완료")
    page.preview_talk_send()
    #test로 끝나는지 확인
    page.assert_preview_answer()


    #logout(driver)