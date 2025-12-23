"""
파일명: test_edit_sent_msg.py
작성자: 박예진
작성일: 모름 (최종 수정일 : 12/22)
목적: 헬피챗에게 보낸 메세지 수정 정상작동, 취소

전제 조건:
- 로그인이 돼있어야함

테스트 범위:
- 헬피챗에게 전송한 메세지 수정 - 정상
- 헬피챗에게 전송한 메세지 수정 - 취소


"""

import logging
from selenium.webdriver.common.action_chains import ActionChains
from pages.chat_main_page import EdgeCaseInput, AIMakeImage, ChatReplyScroll



# ---------------------------
# 헬피챗에게 전송한 메세지 수정 (AHCT-T38) - 정상
# 헬피챗에게 전송한 메세지 하단의 수정버튼 클릭 후, 수정하고 싶은 메세지 입력
# ---------------------------
def test_edit_sent_message(login_once):
    driver = login_once
    page = EdgeCaseInput(driver)
    scroll_page = ChatReplyScroll(driver)

    old_text = page.get_input_textarea_element()
    old_text.click()
    page.clear_textarea(old_text)

    page.input_textarea("바나나로 삼행시 지어줘")
    page.send_button_click()
    page.check_UI_visible("바나나로 삼행시 지어줘")
    page.wait_until_reply_complete()
    
    ActionChains(driver).move_to_element(page.check_UI_visible("바나나로 삼행시 지어줘")).perform()
    scroll_page.scroll_to_top()
    page.get_message_edit_button()
    page.click_message_edit_button()
    edit_textarea = page.get_message_edit_textarea()
    page.clear_textarea(edit_textarea)
    edit_textarea.send_keys("바밤바로 삼행시 지어줘")
    page.click_edit_ok_button()
    page.wait_until_reply_complete()

    assert page.check_UI_visible("바밤바로 삼행시 지어줘").text == "바밤바로 삼행시 지어줘"
    print("보낸 메세지 수정 성공!")
    logging.info("보낸 메세지 수정 성공!")

# ---------------------------
# 헬피챗에게 전송한 메세지 수정 (AHCT-T38) - 취소
# 헬피챗에게 전송한 메세지 하단의 수정버튼 클릭 후, 취소 버튼 클릭
# ---------------------------
def test_edit_sent_message_cancel(login_once):
    driver = login_once
    page = EdgeCaseInput(driver)
    scroll_page = ChatReplyScroll(driver)
    scroll_page.scroll_to_top()
    page.get_message_edit_button()
    page.click_message_edit_button()
    page.click_edit_cancel_button()

    print("보낸 메세지 수정 취소 성공!")
    logging.info("보낸 메세지 수정 취소 성공!")

    # 수정을 안했으니 기존 메세지와 같으면 pass
    assert page.check_UI_visible("바밤바로 삼행시 지어줘").text == "바밤바로 삼행시 지어줘"
