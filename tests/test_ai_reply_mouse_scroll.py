"""
파일명: test_ai_reply_mouse_scroll.py
작성자: 박예진
작성일: 모름 (최종 수정일 : 12/21)
목적: 헬피챗이 긴 답변을 줄 때, 마우스 휠 스크롤 검증

전제 조건:
- 로그인이 돼있어야함

테스트 범위:
- 답변 마우스 스크롤 (위로)

"""

import logging
from pages.chat_main_page import ChatReplyScroll


class TestAIReply:


#    ---------------------------
#     답변 마우스 스크롤 (AHCT-T35)
#     AI가 긴 답변을 줄 시, 위,아래 마우스 스크롤이 잘 되는지 검증
#     ---------------------------

    def test_reply_scroll(self,login_once):
        driver = login_once
        page = ChatReplyScroll(driver)

        page.input_textarea("겨울에 귤 먹는 이유를 5가지만 알려줘")
        page.send_button_click()
        page.check_UI_visible("겨울에 귤 먹는 이유를 5가지만 알려줘")
        page.wait_until_reply_complete()
        after = page.scroll_to_top()

        assert after <= 5 
        print("답변 위로 스크롤 성공!")
        logging.info("답변 위로 스크롤 성공!")

