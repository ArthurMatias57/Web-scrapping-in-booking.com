#filtering the name of the hotels and using it for reports and definitions
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.remote.webelement import WebElement as WE
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver import ActionChains
from selenium import webdriver
from booking import *
import time
import os


class bookingReport:

    def __init__(self, driver : WebDriver ):
        self.driver = driver
        self.deal_boxes = self.getBoxesList()
        
    def getBoxesList(self):
        hotel_boxes = self.driver.find_element(By.CSS_SELECTOR, "div[data-results-container='1']").find_elements(By.CSS_SELECTOR, "div[data-testid='property-card']")
        return hotel_boxes
    
    def pull_boxes_data(self):
        collection = []

        for box in self.deal_boxes:
            boxTitle = box.find_element(By.CSS_SELECTOR, "div[data-testid='title']").text # ou get_attribute('innerHTML')
            #print(boxTitle)

            box_price = box.find_element(By.CSS_SELECTOR, "span[data-testid='price-and-discounted-price']").get_attribute('innerHTML')

            box_score = box.find_element(By.XPATH, "//*[@id='bodyconstraint-inner']/div/div/div[2]/div[3]/div[2]/div[2]/div[3]/div[2]/div[1]/div[2]/div/div[1]/div[2]/div/div/div/a/span/div/div[2]").text

            collection.append([boxTitle, box_price, box_score])

        return collection

