from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
import os



os.environ['PATH'] 
navegador = webdriver.Chrome()
navegador.get("https://www.nvidia.com/en-us/")
element = navegador.find_elements("class name", "cmp-image__image") #Quando find element, retorna o primeiro item da lista

#Função ideal para downloads e outras tarefas mais complexas. Substitui
#o .sleep() por não precisar completar o tempo NECESSARIAMENTE
navegador.implicitly_wait(3)
element[9].click()

WebDriverWait(navegador, 30).until(
    EC.text_to_be_present_in_element( #Aqui em EC (expected conditions), temos diversas condições de espera!!
        #Element filtration
        # The expected text
        (By.CLASS_NAME, "progress-label"),  #Outra sintaxe para achar elementos sem explicitá-los com a funcao find_elements
        'Complete!'
    )
)

element.se
#sum1.send_keys(Keys.NUMPAD1, Keys.NUMPAD2) parametros: "string", 4328475, Keys.UmaPorradaDeOpçõesDeTecla
#sum2.send_keys(15)

btn = navegador.find_element_by_css_selector('button[onclick="return total()"]') #Não funciona!!!
btn.click()

"""
Parâmetros (1) de find_element():

- By.ID ou "id"
- By.CLASS_NAME ou "class name" e assim por diante...
- By.NAME
- By.TAG_NAME
- By.LINK_TEXT
- By.PARTIAL_LINK_TEXT
- By.XPATH
- By.CSS_SELECTOR

"""
# element1 = navegador.find_element("target name", "_blank")
# element1.click()
time.sleep(10)