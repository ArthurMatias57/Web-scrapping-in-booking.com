from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium import webdriver
from .import constants as const
from booking.BookingFiltration import *
from booking_report import *
import time
import os

class Booking(webdriver.Chrome):
    def __init__(self, driverPath = r'c:\users\arthu\appdata\local\programs\python\python 3.10 teste\lib\site-packages', teardown = False):
        
        self.driverPath = driverPath
        self.teardown = teardown
        os.environ['PATH'] += driverPath
        super(Booking, self).__init__()
        self.implicitly_wait(15)
        self.maximize_window()
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.teardown:
            self.quit()

    def land_first_page(self):
        self.get(const.BASE_URL)

    #TA BUGADO PORRAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
    # Desbugou do nada    
    def changing_currency(self, currency=None):
        time.sleep(3)
        ex = self.find_element(
            'css selector', 'button[data-testid="header-currency-picker-trigger"]'
        )
        ex.click()

        exCurr = self.find_element(
            By.XPATH, f"//button[.//div[text()='{currency}']]"
        )
        exCurr.click()

    def place_to_go(self, place): # Período, qtd. pessoas e tipo
        search_field = self.find_element(By.CSS_SELECTOR, 'input[name="ss"]')
        search_field.clear()
        search_field.send_keys(place)
        '''
        Opções:

        -   //*[@id='autocomplete-result-0']/div (funciona)
        -   //*[@data-testid="autocomplete-result"]/..
        -   //div[data-testid='autocomplete-results-options']//li[@id='autocomplete-result-0']/div (feito por mim)
        -   /html/body/div[3]/div[2]/div/div/form/div/div[1]/div/div/div[2]/div/div/ul/li[1]/div
        '''
        clickingSearchOpt = self.find_element(By.XPATH, "//*[@id='autocomplete-result-0']/div")#(By.XPATH, '//*[@data-testid="autocomplete-result"]/..')
        time.sleep(1)
        clickingSearchOpt.click()
    
    def selecting_period(self): 
        data1 = self.find_element(
                "css selector", "span[data-date='2025-09-18']"
        )
        data1.click()

        data2 = self.find_element(
            "css selector", "span[data-date='2025-09-22']"
        )
        data2.click()

    def select_hosts(self, qtd_ad, qtd_cr, qtd_qtos): # 2, 0, 1
        # Diferente abordagem: identificar o texto de cada uma das 3 tags e os usar no for
        qtdBtn = self.find_elements("xpath","//*[@id=':ri:']/div/div[1]/div[2]/button[2]")
        
        minAd = self.find_element(By.XPATH, "//*[@id='groups_adults']").get_attribute('min')
        minCri = self.find_element(By.XPATH, "//*[@id='groups_children']]").get_attribute('min')
        minQts = self.find_element(By.XPATH, "//*[@id='no_rooms']']").get_attribute('min')
        minAd = int(minAd)

        for minAd in range(minAd, qtd_ad):
            qtdBtn[0].click()
        
        for minCri in range(minCri, qtd_cr):
            qtdBtn[1].click()
        
        for minQts in range(minQts, qtd_qtos):
            qtdBtn[2].click()

    def search(self):
         submit = self.find_element("css selector", "button[type='submit']")
         submit.click()

    def apply_filtrations(self, star_number):
        filtration = Booking_filtration(driver=self)
        filtration.stars_rating(star_number)
        filtration.sort_by_lowest_price()

    def receive_report(self):
        #elton corta o cabelo fdp
        newList = bookingReport(driver=self)
        print(newList.pull_boxes_data())