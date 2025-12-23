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

AI_Agent_name = "끝까지 간다"
TEST_DATA = "test_myupdated"

# =================================================
# AHCT-T127 에이전트 수정 기능 (내 에이전트)
# =================================================

def test_agent_edit_in_myagent_page(logged_in_driver):
    #login(driver, LOGIN_ID, LOGIN_PW)
    driver = logged_in_driver
    page_search = AgentSearchPage(driver)
    page_builder = AgentBuilderPage(driver)

    # 에이전트 탐색 클릭
    assert page_search.open()
    # 내 에이전트 페이지로 이동
    assert page_search.click_first_myagent()
    logging.info("내 에이전트 페이지로 이동")
    # 내 에이전트 첫 번째 항목의 편집 버튼 클릭
    assert page_search.click_first_myagent_edit()
    logging.info("내 에이전트 첫 번째 항목의 편집 선택")
    # 입력되어있는 데이터를 지우고 TEST_DATA로 수정
    page_builder.input_name(TEST_DATA)
    logging.info(f'이름란에 "{TEST_DATA}" 입력')
    page_builder.input_description(TEST_DATA)
    logging.info(f'한줄 소개란에 "{TEST_DATA}" 입력')
    page_builder.input_rules(TEST_DATA)
    logging.info(f'규칙란에 "{TEST_DATA}" 입력')
    for i in range(4):
        page_builder.input_starter(i, f"{TEST_DATA}_{i+1}")
    logging.info(f'시작 대화 1~4란에 각각 "{TEST_DATA}_1" ~ "{TEST_DATA}_4" 입력')
    # 데이터 입력 잘 되었는지 확인
    page_builder.assert_name_input_value(TEST_DATA)
    logging.info(f'이름란에 "{TEST_DATA}" 입력값 확인')
    page_builder.assert_description_input_value(TEST_DATA)
    logging.info(f'한줄 소개란에 "{TEST_DATA}" 입력값 확인')
    page_builder.assert_rules_input_value(TEST_DATA)
    logging.info(f'규칙란에 "{TEST_DATA}" 입력값 확인')
    for i in range(4):
        page_builder.assert_starter_input_value(i, f"{TEST_DATA}_{i+1}")
        logging.info(f'시작 대화 {i+1}란에 "{TEST_DATA}_{i+1}" 입력값 확인')
    # 업데이트 버튼 클릭
    assert page_builder.click_agent_updated_btn()
    logging.info("업데이트 버튼 클릭")
    # 공개 범위 설정
    page_builder.scope_private_setting()
    logging.info("공개 범위 나만 보기 설정")
    page_builder.click_agent_scope_setting_save_btn()
    logging.info("공개 범위 설정 저장 버튼 클릭")
    # 업데이트 되었다는 메세지가 표시되었는지
    assert page_builder.message_after_updated()
    logging.info(f'"{TEST_DATA}" 에이전트가 업데이트 되었다는 메세지 표시 확인')

# ================================================
# AHCT-T126 에이전트 조회 기능 (내 에이전트)
# ================================================

def test_agent_search_in_myagent_page(logged_in_driver):
    #login(driver, LOGIN_ID, LOGIN_PW)
    driver = logged_in_driver
    page_search = AgentSearchPage(driver)
    page_builder = AgentBuilderPage(driver)

    # 에이전트 탐색 클릭
    assert page_search.open()
    # 내 에이전트 페이지로 이동
    assert page_search.click_first_myagent()
    logging.info("내 에이전트 페이지로 이동")
    # AHCT-T127에서 수정한 에이전트 찾기
    assert page_search.assert_result_contains(TEST_DATA)
    logging.info(f'수정했던 "{TEST_DATA}" 에이전트가 내 에이전트에 존재함 확인')


# =================================================
# AHCT-T129 에이전트 삭제 취소 (내 에이전트)
# =================================================

def test_agent_delete_cancel_in_myagent_page(logged_in_driver):
    #login(driver, LOGIN_ID, LOGIN_PW)
    driver = logged_in_driver
    page_search = AgentSearchPage(driver)
    page_builder = AgentBuilderPage(driver)

    # 에이전트 탐색 클릭
    assert page_search.open()
    # 내 에이전트 페이지로 이동
    assert page_search.click_first_myagent()
    logging.info("내 에이전트 페이지로 이동")
    # 내 에이전트 첫 번째 항목의 삭제 버튼 클릭
    assert page_search.click_first_myagent_delete()
    logging.info("내 에이전트 첫 번째 항목의 삭제 선택")
    # 삭제 확인 모달에서 취소 버튼 클릭
    assert page_search.assert_delete_message()
    logging.info("에이전트 삭제 확인 메시지 표시 확인")
    page_search.cancel_delete_agent()
    logging.info("에이전트 삭제 확인 메시지에서 취소 버튼 클릭")
    # 취소 후에도 여전히 내 에이전트 첫 번째 항목이 존재하는지 확인
    page_search.assert_agent_exists_by_name(TEST_DATA)
    logging.info(f'"{TEST_DATA}" 에이전트가 여전히 존재함 확인')

# =================================================
# AHCT-T128 에이전트 삭제 기능 (내 에이전트)
# =================================================

def test_agent_delete_in_myagent_page(logged_in_driver):
    #login(driver, LOGIN_ID, LOGIN_PW)
    driver = logged_in_driver
    page_search = AgentSearchPage(driver)
    page_builder = AgentBuilderPage(driver)

    # 에이전트 탐색 클릭
    assert page_search.open()
    # 내 에이전트 페이지로 이동
    assert page_search.click_first_myagent()
    logging.info("내 에이전트 페이지로 이동")
    # 내 에이전트 첫 번째 항목의 삭제 버튼 클릭
    assert page_search.click_first_myagent_delete()
    logging.info("내 에이전트 첫 번째 항목의 삭제 선택")
    # 삭제 확인 모달에서 삭제 버튼 클릭
    assert page_search.assert_delete_message()
    logging.info("에이전트 삭제 확인 메시지 표시 확인")
    page_search.confirm_delete_agent()
    logging.info("에이전트 삭제 확인 메시지에서 삭제 버튼 클릭")
    # 삭제되었다는 메세지가 표시되었는지
    assert page_search.message_after_delete()
    logging.info("삭제되었다는 메세지 표시 확인")