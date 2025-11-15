from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time
serv_obj = Service("C:\Users\aenok\OneDrive\Desktop\testing\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(Service = serv_obj)
driver.get("https://www.youtube.com/")
driver.maximize_window()
driver.find_element(By.NAME,"search_querry").click()
driver.find_element(By.NAME,"search_querry").send_keys("Songs")
driver.find_element(By.CLASS_NAME
time.sleep(5)
