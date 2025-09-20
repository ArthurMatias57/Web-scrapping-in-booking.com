#Class that will be responsible for filtrate the best options of accomodation using diverse parameters

from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver import ActionChains
from selenium import webdriver
from .import constants as const
from booking import *
import time
import os

class Booking_filtration:
    #Declarar o tipo da variavel driver é essencial para autocompletion, pois agora a IDE sabe quais são seus métodos
    def __init__(self, driver: WebDriver):
        self.driver = driver

    def stars_rating(self, stars_number : int): # Stars_number
        wait = WebDriverWait(self.driver, 15)

        star_filt_box = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#bodyconstraint-inner > div > div > div.f75d3e1279 > div.c39d0c9226 > div.b7b2eb6274 > div.b7ef425131.e9f1adff2b.c03fb03748.a81cb9db2d > div:nth-child(2) > div:nth-child(15)")))
        star_child_elements = star_filt_box.find_elements(By.CSS_SELECTOR, "*")
        #print(len(star_child_elements))
        
        for star_element in star_child_elements:
            if str(star_element.get_attribute('innerHTML')).strip() == f"{stars_number} estrelas":
                element = star_element
                self.driver.execute_script("arguments[0].scrollIntoView(false);", element)
                star_element.click()

    def sort_by_lowest_price(self):

        element = self.driver.find_element(By.XPATH, "//*[@id='bodyconstraint-inner']/div/div/div[2]/div[3]/div[2]/div[2]/div[1]/div/div/div/span/button")
        element.click()

        sort = self.driver.find_element(By.CSS_SELECTOR, "button[aria-label='Preço (mais baixo primeiro)']")
        sort.click()

