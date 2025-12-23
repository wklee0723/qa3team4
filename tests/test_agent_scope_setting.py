"""
created by 심다영
"""
import logging

from selenium.webdriver.common.by import By
from utils.common import login, logout
from utils.constants import LOGIN_ID, LOGIN_PW
from pages.agent_search_page import AgentSearchPage
from pages.agent_builder_page import AgentBuilderPage

TEST_DATA = "test_range"

def make_startscr(n: int):
    return f"{TEST_DATA}_{n}"

# =================================================
# AHCT-T24 에이전트 공개 범위 설정 (나만 보기)
# =================================================
def test_agent_scope_private_setting(logged_in_driver):
    #login(driver, LOGIN_ID, LOGIN_PW)
    driver = logged_in_driver
    page_search = AgentSearchPage(driver)
    page_builder = AgentBuilderPage(driver)

    # 에이전트 탐색 클릭
    assert page_search.open()
    # 내 에이전트 페이지로 이동
    # page_search.click_first_myagent()
    # logging.info("내 에이전트 페이지로 이동")
    # time.sleep(0.5)
    # + 만들기 클릭
    page_builder.click_agent_create_btn()
    logging.info("에이전트 만들기 페이지로 이동")
    # 이름, 한줄 소개, 규칙, 시작 대화 입력칸에 TEST DATA 입력
    assert page_builder.input_name(TEST_DATA)
    logging.info(f'이름란에 "{TEST_DATA}" 입력')
    assert page_builder.input_description(TEST_DATA)
    logging.info(f'한줄 소개란에 "{TEST_DATA}" 입력')
    assert page_builder.input_rules(TEST_DATA)
    logging.info(f'규칙란에 "{TEST_DATA}" 입력')
    for i in range(4):
        page_builder.input_starter(i, make_startscr(i + 1))
    logging.info(f'시작 대화 1~4란에 각각 "{make_startscr(1)}" ~ "{make_startscr(4)}" 입력')

    # 데이터 입력 잘 되었는지 확인
    page_builder.assert_name_input_value(TEST_DATA)
    logging.info(f'이름란에 "{TEST_DATA}" 입력값 확인')
    page_builder.assert_description_input_value(TEST_DATA)
    logging.info(f'한줄 소개란에 "{TEST_DATA}" 입력값 확인')
    page_builder.assert_rules_input_value(TEST_DATA)
    logging.info(f'규칙란에 "{TEST_DATA}" 입력값 확인')
    for i in range(4):
        page_builder.assert_starter_input_value(i, make_startscr(i + 1))
    logging.info(f'시작 대화 {i+1}란에 "{make_startscr(i + 1)}" 입력값 확인')

    # 만들기 버튼 클릭
    assert page_builder.click_create_btn()
    logging.info("에이전트 만들기 버튼 클릭")
    # 공개 범위 설정
    assert page_builder.scope_private_setting()
    logging.info("공개 범위 나만 보기 설정")
    assert page_builder.click_agent_scope_setting_save_btn()
    logging.info("공개 범위 설정 저장 버튼 클릭")
    # 우측 상단에 표시되는 범위 확인
    page_builder.assert_scope_private_icon()
    logging.info("에이전트 공개 범위 아이콘이 '나만 보기'로 설정된 것 확인")

# =================================================
# AHCT-T120 에이전트 공개 범위 설정 (기관 내 공유)
# =================================================
def test_agent_scope_organization_setting(logged_in_driver):
    #login(driver, LOGIN_ID, LOGIN_PW)
    driver = logged_in_driver
    page_search = AgentSearchPage(driver)
    page_builder = AgentBuilderPage(driver)

    # 에이전트 탐색 클릭
    assert page_search.open()
    # 내 에이전트 페이지로 이동
    # page_search.click_first_myagent()
    # logging.info("내 에이전트 페이지로 이동")
    # time.sleep(0.5)
    # + 만들기 클릭
    page_builder.click_agent_create_btn()
    logging.info("에이전트 만들기 페이지로 이동")
    # 이름, 한줄 소개, 규칙, 시작 대화 입력칸에 TEST DATA 입력
    assert page_builder.input_name(TEST_DATA)
    logging.info(f'이름란에 "{TEST_DATA}" 입력')
    assert page_builder.input_description(TEST_DATA)
    logging.info(f'한줄 소개란에 "{TEST_DATA}" 입력')
    assert page_builder.input_rules(TEST_DATA)
    logging.info(f'규칙란에 "{TEST_DATA}" 입력')
    for i in range(4):
        page_builder.input_starter(i, make_startscr(i + 1))
    logging.info(f'시작 대화 1~4란에 각각 "{make_startscr(1)}" ~ "{make_startscr(4)}" 입력')
    # 데이터 입력 잘 되었는지 확인
    page_builder.assert_name_input_value(TEST_DATA)
    logging.info(f'이름란에 "{TEST_DATA}" 입력값 확인')
    page_builder.assert_description_input_value(TEST_DATA)
    logging.info(f'한줄 소개란에 "{TEST_DATA}" 입력값 확인')
    page_builder.assert_rules_input_value(TEST_DATA)
    logging.info(f'규칙란에 "{TEST_DATA}" 입력값 확인')
    for i in range(4):
        page_builder.assert_starter_input_value(i, make_startscr(i + 1))
    logging.info(f'시작 대화 {i+1}란에 "{make_startscr(i + 1)}" 입력값 확인')
    # 만들기 버튼 클릭
    assert page_builder.click_create_btn()
    logging.info("에이전트 만들기 버튼 클릭")
    # 공개 범위 설정
    assert page_builder.scope_organization_setting()
    logging.info("공개 범위 기관 내 공유 설정")
    assert page_builder.click_agent_scope_setting_save_btn()
    logging.info("공개 범위 설정 저장 버튼 클릭")
    # 우측 상단에 표시되는 범위 확인
    page_builder.assert_scope_organization_icon()
    logging.info("에이전트 공개 범위 아이콘이 '기관 내 공유'로 설정된 것 확인")