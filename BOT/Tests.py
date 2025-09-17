from selenium import webdriver
from selenium.webdriver.common.by import By
import time

navegador = webdriver.Chrome()
navegador.get("https://www.booking.com/?aid=2202411&label=affnetTP_374832271178548&chal_t=1754413699091&force_referer=")
moedas = navegador.find_element('button[aria-haspopup="dialog"]')
moedas.click()
time.sleep(20)