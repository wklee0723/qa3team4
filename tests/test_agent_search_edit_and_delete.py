"""
created by 심다영
25-12-17 확인 완료
"""
import logging

from selenium.webdriver.common.by import By
from pages.agent_search_page import AgentSearchPage
from pages.agent_builder_page import AgentBuilderPage

from utils.common import login, logout
from utils.constants import LOGIN_ID, LOGIN_PW

AI_Agent_name = "끝까지 간다"
TEST_DATA = "test_updated"

# =================================================
# AHCT-T20 에이전트 수정 (에이전트 탐색)
# =================================================
# 에이전트 만들기 페이지로 이동

def test_agent_edit_inSearchPage(logged_in_driver):
    page_search = AgentSearchPage(logged_in_driver)
    page_builder = AgentBuilderPage(logged_in_driver)

    page_search.open()
    logging.info("에이전트 탐색 페이지로 이동")
    # 챗봇 검색
    page_search.type_query(AI_Agent_name)
    logging.info(f'"{AI_Agent_name}" 검색어 입력')
    page_search.assert_result_contains(AI_Agent_name)
    logging.info(f'"{AI_Agent_name}" 검색 결과 존재 확인')
    # ellipsis 버튼 클릭
    page_search.click_ellipsis_for_agent(AI_Agent_name)
    logging.info(f'"{AI_Agent_name}" 에이전트 카드의 ellipsis 버튼 클릭')
    # 편집 버튼 클릭
    page_search.click_edit_menu()
    logging.info(f'"{AI_Agent_name}" 에이전트 카드의 ellipsis 메뉴에서 편집 선택')
    # 수정 페이지로 이동되었는지 확인
    page_search.assert_edit_page_opened()
    logging.info(f'"{AI_Agent_name}" 에이전트 편집 페이지 진입 확인')
    # 이름~시작 대화 4까지 기존에 있는 내용 삭제 후 TEST_DATA 입력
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
    # 만들기 버튼 클릭
    page_builder.click_agent_updated_btn()
    logging.info("업데이트 버튼 클릭")
    # 공개 범위 설정
    page_builder.scope_private_setting()
    logging.info("공개 범위 나만 보기 설정")
    page_builder.click_agent_scope_setting_save_btn()
    logging.info("업데이트 저장 버튼 클릭")
    # 업데이트 되었다는 메세지가 표시되었는지
    assert page_builder.message_after_updated()
    logging.info("에이전트 업데이트 완료 메세지 확인")

# =================================================
# AHCT-T171 에이전트 삭제 취소 (에이전트 탐색)
# =================================================

def test_agent_delete_cancel_inSearchPage(logged_in_driver):
    page_search = AgentSearchPage(logged_in_driver)

    page_search.open()
    logging.info("에이전트 탐색 페이지로 이동")
    # 챗봇 검색
    page_search.type_query(TEST_DATA)
    logging.info(f'"{TEST_DATA}" 검색어 입력')
    page_search.assert_result_contains(TEST_DATA)
    logging.info(f'"{TEST_DATA}" 검색 결과 존재 확인')
    # ellipsis 버튼 클릭
    page_search.click_ellipsis_for_agent(TEST_DATA)
    logging.info(f'"{TEST_DATA}" 에이전트 카드의 ellipsis 버튼 클릭')
    # 삭제 버튼 클릭
    page_search.click_delete_menu()
    logging.info(f'"{TEST_DATA}" 에이전트 카드의 ellipsis 메뉴에서 삭제 선택')
    # 삭제 확인 모달에서 삭제 버튼 클릭
    assert page_search.assert_delete_message()
    logging.info(f'"{TEST_DATA}" 에이전트 삭제 확인 메시지 표시 확인')
    page_search.cancel_delete_agent()
    logging.info(f'"{TEST_DATA}" 에이전트 삭제 확인 메시지에서 취소 버튼 클릭')
    # 삭제 취소 후, 여전히 검색 결과에 존재하는지 확인
    assert page_search.assert_result_contains(TEST_DATA)
    logging.info(f'"{TEST_DATA}" 에이전트가 여전히 검색 결과에 존재하는지 확인')   

# =================================================
# AHCT-T21 에이전트 삭제 완료 (에이전트 탐색)
# =================================================

def test_agent_delete_confirm_inSearchPage(logged_in_driver):
    page_search = AgentSearchPage(logged_in_driver)

    page_search.open()
    logging.info("에이전트 탐색 페이지로 이동")    
    # 챗봇 검색
    page_search.type_query(TEST_DATA)
    logging.info(f'"{TEST_DATA}" 검색어 입력')
    page_search.assert_result_contains(TEST_DATA)
    logging.info(f'"{TEST_DATA}" 검색 결과 존재 확인')
    # ellipsis 버튼 클릭
    page_search.click_ellipsis_for_agent(TEST_DATA)
    logging.info(f'"{TEST_DATA}" 에이전트 카드의 ellipsis 버튼 클릭')
    # 삭제 버튼 클릭
    page_search.click_delete_menu()
    logging.info(f'"{TEST_DATA}" 에이전트 카드의 ellipsis 메뉴에서 삭제 선택')
    # 삭제 확인 모달에서 삭제 버튼 클릭
    assert page_search.assert_delete_message()
    logging.info(f'"{TEST_DATA}" 에이전트 삭제 확인 메시지 표시 확인')
    page_search.confirm_delete_agent()
    logging.info(f'"{TEST_DATA}" 에이전트 삭제 확인 메시지에서 삭제 버튼 클릭')
    # 삭제 완료 후, 삭제 완료되었다는 메세지가 표시되었는지 확인
    assert page_search.message_after_delete()
    logging.info(f'"{TEST_DATA}" 에이전트가 삭제되었다는 메세지 표시 확인')