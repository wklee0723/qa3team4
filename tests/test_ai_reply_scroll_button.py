"""
파일명: test_ai_reply_scroll_button.py
작성자: 박예진
작성일: 모름 (최종 수정일 : 12/21)
목적: 긴 답변 받았을시, 위로 스크롤 하면 생기는 '맨 아래로 스크롤' 버튼 검증

전제 조건:
- 로그인이 돼있어야함

테스트 범위:
- '맨 아래로 스크롤' 버튼

"""

import logging
from selenium.webdriver.support.ui import WebDriverWait
from pages.chat_main_page import ChatReplyScroll


class TestAIReply:

#    ---------------------------
#     '맨 아래로 스크롤' 버튼 (AHCT-T36) 
#     AI가 긴 답변을 줬을 때, 마우스로 위로 스크롤하면 생기는 '맨 아래로 스크롤' 버튼 검증
#     ---------------------------

    def test_scroll_at_bottom(self,login_once):
        driver = login_once
        page = ChatReplyScroll(driver)

        page.input_textarea("사람들이 수도권에 몰리는 이유 3가지만 알려줘")
        page.send_button_click()
        page.check_UI_visible("사람들이 수도권에 몰리는 이유 3가지만 알려줘")
        page.wait_until_reply_complete()

        # 위로 스크롤 
        page.wait_until_reply_complete()
        after = page.scroll_to_top()

        assert after <= 5 
        print("답변 위로 스크롤 성공!")

        before = page.get_scroll_top()
        clicked = page.click_scroll_to_bottom_button()
        assert clicked is True, "버튼 클릭 실패"
        print("맨 아래로 스크롤 버튼 클릭 성공!")
        logging.info("맨 아래로 스크롤 버튼 클릭 성공!")
        

        # scrollTop 값이 이전 값보다 커질 때까지 기다림
        WebDriverWait(driver, 5).until(
        lambda d: page.get_scroll_top() > before
)
        after = page.get_scroll_top()
        print("before:", before) # 버튼 클릭 전 top 값
        print("after:", after) # 버튼 클릭 후 top 값

        assert after > before








    