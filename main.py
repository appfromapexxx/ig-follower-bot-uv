import os
import time
import random
import logging
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager

# 設定日誌
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# 載入環境變數
load_dotenv()

USERNAME = os.getenv("INSTAGRAM_USERNAME")
PASSWORD = os.getenv("INSTAGRAM_PASSWORD")
SIMILAR_ACCOUNT = os.getenv("SIMILAR_ACCOUNT")

class InstaFollower:
    def __init__(self):
        chrome_options = Options()
        # 可以加上 chrome_options.add_argument("--headless") 如果不需要開啟瀏覽器視窗
        chrome_options.add_argument("--disable-notifications")
        
        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=chrome_options
        )
        self.wait = WebDriverWait(self.driver, 15)

    def login(self):
        logging.info("正在連線到 Instagram 登入頁面...")
        self.driver.get("https://www.instagram.com/accounts/login/")
        
        try:
            # 等待輸入框出現
            user_input = self.wait.until(EC.presence_of_element_located((By.NAME, 'username')))
            pass_input = self.driver.find_element(By.NAME, 'password')
            
            user_input.send_keys(USERNAME)
            pass_input.send_keys(PASSWORD)
            time.sleep(1)
            pass_input.send_keys(Keys.ENTER)
            
            logging.info("已送出登入資訊，等待跳轉...")
            # 等待登入成功後的特徵元素（例如大頭貼或搜尋欄）
            self.wait.until(EC.presence_of_element_located((By.XPATH, "//div[@role='navigation']")))
            logging.info("登入成功！")
            
        except TimeoutException:
            logging.error("登入逾時，請檢查網路連線或帳號密碼。")
        except Exception as e:
            logging.error(f"登入過程中發生錯誤: {e}")

    def find_followers(self):
        if not SIMILAR_ACCOUNT:
            logging.error("未設定目標帳號 (SIMILAR_ACCOUNT)")
            return

        logging.info(f"正在前往目標帳號: {SIMILAR_ACCOUNT}...")
        self.driver.get(f"https://www.instagram.com/{SIMILAR_ACCOUNT}/")
        
        try:
            # 等待粉絲清單連結出現
            # 注意：Instagram 的 XPATH 可能會變動，這裡使用更通用的搜尋方式
            followers_link = self.wait.until(EC.element_to_be_clickable((By.XPATH, f"//a[contains(@href, '/followers/')]")))
            followers_link.click()
            logging.info("已開啟粉絲清單。")
            
            # 等待彈窗加載
            # Instagram 的彈窗通常在 _aano 這個 class 裡面
            self.wait.until(EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']")))
            time.sleep(2)
            
            # 捲動加載更多粉絲
            modal = self.driver.find_element(By.XPATH, "//div[@role='dialog']//div[contains(@class, '_aano')]")
            logging.info("正在捲動載入粉絲...")
            for i in range(5):
                self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", modal)
                time.sleep(random.uniform(1.0, 2.5))
            
        except Exception as e:
            logging.error(f"尋找粉絲時發生錯誤: {e}")

    def follow(self):
        logging.info("開始執行追蹤動作...")
        # 找到所有包含 "追蹤" 或 "Follow" 字眼的按鈕，但不包含 "已追蹤"
        # 這裡用 CSS selector 找到 div[@role='dialog'] 內的所有 button
        try:
            buttons = self.driver.find_elements(By.XPATH, "//div[@role='dialog']//button")
            
            follow_count = 0
            for button in buttons:
                try:
                    # 檢查按鈕文字（支援多國語言）
                    text = button.text
                    if text in ["追蹤", "Follow"]:
                        button.click()
                        follow_count += 1
                        logging.info(f"已點擊追蹤第 {follow_count} 個帳號")
                        # 隨機延遲以防被偵測
                        time.sleep(random.uniform(2.0, 5.0))
                    
                    if follow_count >= 10: # 範例限定追蹤 10 個
                        break

                except ElementClickInterceptedException:
                    logging.warning("點擊被攔截，嘗試關閉可能的彈窗...")
                    try:
                        cancel_button = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Not Now') or contains(text(), '暫不')]")
                        cancel_button.click()
                    except:
                        pass
                except Exception as e:
                    logging.warning(f"追蹤特定帳號時出錯: {e}")
                    continue
            
            logging.info(f"追蹤任務結束，共追蹤 {follow_count} 個帳號。")
            
        except Exception as e:
            logging.error(f"執行追蹤時發生錯誤: {e}")

    def quit(self):
        self.driver.quit()

if __name__ == "__main__":
    if not all([USERNAME, PASSWORD]):
        logging.error("請確保 .env 檔案中已設定 INSTAGRAM_USERNAME 和 INSTAGRAM_PASSWORD")
    else:
        bot = InstaFollower()
        try:
            bot.login()
            bot.find_followers()
            bot.follow()
        finally:
            logging.info("腳本執行完畢，5秒後關閉瀏覽器。")
            time.sleep(5)
            bot.quit()