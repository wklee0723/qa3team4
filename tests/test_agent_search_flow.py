"""
created by 심다영
25-12-17 확인 완료
"""
import logging

from utils.common import login, logout
from utils.constants import LOGIN_ID, LOGIN_PW
from pages.agent_search_page import AgentSearchPage

success_prompt = "엘리스 온보딩 챗봇"
fail_prompt = "엘리스 오프로딩 챗봇"

    # =================================================
    # AHCT-T19 에이전트 조회 기능 (성공)
    # =================================================
def test_agent_search_success(logged_in_driver):
    #login(driver, LOGIN_ID, LOGIN_PW)
    driver = logged_in_driver
    page = AgentSearchPage(driver)
    page.open().type_query(success_prompt)
    logging.info(f'"{success_prompt}" 검색어 입력')
    assert page.assert_result_contains(success_prompt)
    logging.info(f'"{success_prompt}" 검색 결과 존재 확인')

    #logout(driver)


    # =================================================
    # AHCT-T166 에이전트 조회 기능 (실패)
    # =================================================
def test_agent_search_fail_no_result(logged_in_driver):
    #login(driver, LOGIN_ID, LOGIN_PW)
    driver = logged_in_driver
    page = AgentSearchPage(driver)
    page.open().type_query(fail_prompt)
    logging.info(f'"{fail_prompt}" 검색어 입력')
    assert page.assert_no_result_contains("검색 결과가 없습니다.")
    logging.info(f'"{fail_prompt}" 검색 결과 없음 확인')

    #logout(driver)