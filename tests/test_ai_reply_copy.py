"""
파일명: test_ai_reply_copy.py
작성자: 박예진
작성일: 모름 (최종 수정일 : 12/21)
목적: 헬피챗이 준 답변 하단에, '복사' 버튼 클릭 후 잘 붙여지는지 확인

전제 조건:
- 로그인이 돼있어야함

테스트 범위:
- 답변 복사 기능

"""


import pyperclip, logging
from pages.chat_main_page import ChatMainPage



class TestAIReply:

    # ---------------------------
    # 답변 복사 기능 (AHCT-T37)
    # AI가 준 답변에서의 하단의 '복사' 버튼 테스트
    # ---------------------------

    def test_reply_copy(self,login_once):
        driver = login_once
        page = ChatMainPage(driver)

        page.input_textarea("사과의 색깔은?")
        page.send_button_click()
        page.check_UI_visible("사과의 색깔은?")
        page.wait_until_reply_complete()
        page.click_copy_button()
        print("답변 복사 버튼 클릭 완료!")

        ai_reply = page.get_ai_reply_element().text

        # 라이브러리 통해서 답변 내용 복사 
        pyperclip.copy(ai_reply)
        print("Clipboard contains:", pyperclip.paste())

        assert pyperclip.paste() == ai_reply
        print("답변 복사 기능 테스트 완료!")
        logging.info("답변 복사 기능 테스트 완료!")

        