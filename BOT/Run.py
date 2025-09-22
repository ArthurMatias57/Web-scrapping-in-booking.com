# O erro de módulo acontecia porque os arquivos python sequenciais
# ao "main" herdam dele, e por isso, o caminho precisa estar explícito
# a não ser que estejam no mesmo diretório

from booking.booking import Booking
import time

with Booking() as bot:
    bot.land_first_page()
    bot.changing_currency('USD')
    bot.place_to_go('New york')
    bot.selecting_period() 
    #bot.select_hosts(2, 0, 1)
    bot.search()
    bot.apply_filtrations(5)
    bot.refresh()
    bot.receive_report()
    time.sleep(3)

    