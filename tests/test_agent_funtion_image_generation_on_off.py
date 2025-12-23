"""
created by 심다영
25-12-18 확인 완료
"""
import time
import logging
from selenium.webdriver.common.by import By
from utils.common import login, logout
from utils.constants import LOGIN_ID, LOGIN_PW
from pages.agent_search_page import AgentSearchPage
from pages.agent_builder_page import AgentBuilderPage

test_funtion = "이미지 생성"
TEST_DATA = f"{test_funtion}이 활성화 되어있으면 '예' 아니면 '아니오'로 대답해"


# =================================================
# AHCT-T105 이미지 생성 기능 활성화
# =================================================
def test_agent_function_image_generation_on(logged_in_driver):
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
    # 이름 및 규칙 입력
    assert page_builder.input_name(test_funtion)
    logging.info("이름 입력")
    assert page_builder.input_rules(test_funtion)
    logging.info("규칙 입력")
    # 이미지 생성 기능 활성화
    assert page_builder.enable_imagegeneration_function()
    logging.info("이미지 생성 기능 활성화")
    # 이미지 생성 기능 활성화 되었는지 확인
    page_builder.assert_imagegeneration_function_enabled()
    logging.info("이미지 생성 기능이 활성화 되어 있는지 확인")
    # 미리 보기 새로 고침
    assert page_builder.refresh_preview()
    logging.info("미리 보기 새로 고침")
    time.sleep(2)  # 새로 고침 후 안정화 대기
    # 미리보기 채팅창에 테스트 데이터 입력
    assert page_builder.input_preview_talk(TEST_DATA)
    logging.info("미리보기 채팅창에 테스트 데이터 입력")
    # 미리보기 채팅창에서 보내기 클릭
    assert page_builder.preview_talk_send()
    logging.info("미리보기 채팅창에서 보내기 클릭")
    # 답변이 "예"로 왔는지
    assert page_builder.assert_preview_answer_is_yes()
    logging.info("답변이 '예'로 온 것을 확인")

# =================================================
# AHCT-T112 이미지 생성 기능 비활성화
# =================================================
def test_agent_function_image_generation_off(logged_in_driver):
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
    # 이름 및 규칙 입력
    assert page_builder.input_name(test_funtion)
    logging.info("이름 입력")
    assert page_builder.input_rules(test_funtion)
    logging.info("규칙 입력")
    # 이미지 생성 기능 비활성화
    assert page_builder.disable_imagegeneration_function()
    logging.info("이미지 생성 기능 비활성화")
    # 이미지 생성 기능 비활성화 되었는지 확인
    page_builder.assert_imagegeneration_function_disabled()
    logging.info("이미지 생성 기능이 비활성화 되어 있는지 확인")
    # 미리 보기 새로 고침
    assert page_builder.refresh_preview()
    logging.info("미리 보기 새로 고침")
    time.sleep(2)  # 새로 고침 후 안정화 대기
    # 미리보기 채팅창에 테스트 데이터 입력
    assert page_builder.input_preview_talk(TEST_DATA)
    logging.info("미리보기 채팅창에 테스트 데이터 입력")
    # 미리보기 채팅창에서 보내기 클릭
    assert page_builder.preview_talk_send()
    logging.info("미리보기 채팅창에서 보내기 클릭")
    # 답변이 "아니오"로 왔는지
    assert page_builder.assert_preview_answer_is_no()
    logging.info("답변이 '아니오'로 온 것을 확인")