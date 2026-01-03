#imports here
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException

import time


#specify the path to chromedriver.exe (download and save on your computer)
service = Service("C:/chrdriver/chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=service)

#open the webpage
driver.get("http://www.instagram.com")

#target username
username = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[name='username']")))
password = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[name='password']")))

#enter username and password
username.clear()
username.send_keys("your_username")
password.clear()
password.send_keys("your_password")

#target the login button and click it
button = WebDriverWait(driver, 2).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))).click()

#We are logged in!
# Handle "Enregistrer vos informations de connexion ?"
try:
    save_info = WebDriverWait(driver, 6).until(EC.element_to_be_clickable((By.XPATH,"//div[contains(text(), 'Plus tard') and @role='button']")))
    save_info.click()
except TimeoutException:
    print("Popup 'Enregistrer les infos' non affiché")




# Handle "OK" popup
try:
    ok_button = WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='button'][tabindex='0']")))
    driver.execute_script("arguments[0].click();", ok_button)
except TimeoutException:
    print("Popup 'OK' non affiché")

# ================= SEND DM =================
FRIEND_NAME = "friend_display_name"   # friend's display name
MESSAGE = "Hello. This is a Selenium test message!"

# 1️⃣ Open Instagram messages
driver.get("https://www.instagram.com/direct/inbox/")
time.sleep(6)

# Handle "Activer les notifications ?"
try:
    plus_later_btn = WebDriverWait(driver, 2).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Plus tard']")))
    plus_later_btn.click()
    print("popup closed")
except TimeoutException:
    print("No popup shown")

# --- Click on friend's chat ---
chat = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH,f"//span[text()='{FRIEND_NAME}']/ancestor::div[@role='button']")))
chat.click()
time.sleep(3)

# --- Type message in the textarea ---
msg_box = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH,"//div[@role='textbox' and @contenteditable='true']")))
msg_box.click()
msg_box.send_keys(MESSAGE)

# --- Click "Envoyer" button ---
send_btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH,"//div[@role='button' and text()='Envoyer']")))
send_btn.click()

print("Message sent successfully")
time.sleep(5)
driver.quit()