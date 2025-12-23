"""
파일명: test_ai_make_image.py
작성자: 박예진
작성일: 모름 (최종 수정일 : 12/21)
목적: 헬피챗이 준 답변 하단에, '복사' 버튼 클릭 후 잘 붙여지는지 확인

전제 조건:
- 로그인이 돼있어야함

테스트 범위:
- 헬피챗에게 이미지 생성 요청

"""

import logging
from pages.chat_main_page import AIMakeImage



class TestAIMakeImage:

    # ---------------------------
    # 생성된 이미지 확대 & 다운로드 (AHCT-T41 : 이미지 정상생성 / AHCT-T43: 확대 / AHCT-T42: 다운로드)
    # 이미지부터 생성, 생성된 이미지 확대, 다운로드 버튼 검증
    # ---------------------------

    # 헬피챗에게 이미지 생성 요청
    def test_ai_make_image_process(self,login_once):
        driver = login_once
        page = AIMakeImage(driver)
        
        page.get_chat_main_plus_button()
        page.click_chat_main_plus_button()
        page.get_image_make_button().click()
        page.input_textarea("걸어다니는 샤인머스켓")
        page.send_button_click()
        page.wait_until_img_complete()
        page.is_reply_imgtag()

        assert page.is_reply_imgtag(), "<img> 태그가 결과에 포함되지 않음"
        print("이미지 생성 성공!")
        logging.info("이미지 생성 성공!")

        # 생성된 이미지 확대 검증
        page.click_img_zoom_button()
        assert page.is_image_zoom_modal_open(), "이미지 확대 모달이 열리지 않음"

        print("생성된 이미지 확대 성공!")
        logging.info("생성된 이미지 확대 성공!")

        # 확대된 이미지 X 버튼 클릭 검증
        page.click_img_x_button()
        page.wait_until_image_modal_closed()
        assert not page.is_image_zoom_modal_open()

        print("생성된 이미지 확대 닫기 성공!")
        logging.info("생성된 이미지 확대 닫기 성공!")
        
        # 생성된 이미지 다운로드 버튼 클릭 검증
        page.click_img_download_button()
        print("생성된 이미지 다운로드 버튼 클릭 성공!")
        logging.info("생성된 이미지 다운로드 버튼 클릭 성공!")


        




    
     
      
    
       