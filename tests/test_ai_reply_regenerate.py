"""
파일명: test_ai_reply_regenerate.py
작성자: 박예진
작성일: 모름 (최종 수정일 : 12/21)
목적: 헬피챗이 준 답변 하단에, 다시 생성 버튼을 클릭해 변경되었는지 검증

전제 조건:
- 로그인이 돼있어야함

테스트 범위:
- 답변 다시생성 기능 

"""

import logging
from pages.chat_main_page import ChatMainPage


class TestAIReply:


#    ---------------------------
#     답변 다시생성 기능 (AHCT-T34)
#     AI가 준 답변에서의 하단의 '다시생성' 버튼 테스트
#     ---------------------------

    def test_reply_regenerate(self,login_once):
        driver = login_once
        page = ChatMainPage(driver)

        page.input_textarea("가나디로 삼행시 지어줘")
        page.send_button_click()
        page.check_UI_visible("가나디로 삼행시 지어줘")
        page.wait_until_reply_complete()

        # 최초 답변 저장
        old_reply_text = page.get_last_ai_reply_element()
        page.get_regenerate_button()
        page.click_regenerate_button()
        print("답변 다시생성 버튼 클릭 성공!")

        # 이전 답변 버튼 (<) 클릭 
        try:
            page.get_previous_reply_button()
            page.click_previous_reply_button()
            print("이전 답변 버튼 클릭 성공!")

        except Exception as e:
             raise AssertionError("이전 답변 버튼 클릭 실패")

          # 다음 답변 버튼 (>) 클릭 
        try:
            page.get_next_reply_button()
            page.click_next_reply_button()
            print("다음 답변 버튼 클릭 성공!")

        except Exception as e:
            raise AssertionError("다음 답변 버튼 클릭 실패")

        assert page.compare_reply_regenerate(old_reply_text), \
        "다시생성 버튼 클릭 후, 답변이 변경되지 않음"

        print("답변 다시 생성 테스트 성공!")
        logging.info("답변 다시 생성 테스트 성공!")






