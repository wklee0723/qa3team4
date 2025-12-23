"""
created by 심다영
"""
import logging

from pages.agent_builder_page import AgentBuilderPage
from pages.agent_search_page import AgentSearchPage
from selenium.webdriver.common.by import By
from utils.constants import LOGIN_ID, LOGIN_PW


# ========================================================
# 에이전트 지식 업로드 테스트
# ========================================================
def test_agent_upload_knowledge(logged_in_driver):
    #login(driver, LOGIN_ID, LOGIN_PW)
    page_search = AgentSearchPage(logged_in_driver)
    page_builder = AgentBuilderPage(logged_in_driver)

    # 에이전트 탐색 클릭
    assert page_search.open()
    logging.info("에이전트 메뉴 오픈")
    # + 만들기 버튼 클릭
    assert page_builder.click_agent_create_btn()
    logging.info("에이전트 만들기 페이지로 이동")
    # 지식 파일 업로드
    assert page_builder.upload_knowledge_files()
    logging.info("지식 파일 업로드 완료")
    # 업로드된 파일 확인
    page_builder.assert_files_uploaded()
    logging.info("업로드된 파일 확인 완료")

