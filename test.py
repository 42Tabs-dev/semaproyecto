from playwright.sync_api import sync_playwright
import time


HTML_NORMA_SELECT_ID = "#tipoNorma_input"
current_norma = 1
max_norma = 19

HTML_FECHA_INPUT_ID = "#fechaInicial_input"
FECHA_INICIAL = "01/01/1991"

HTML_SEARCH_BUTTON_ID = "#btnBuscar"
current_page = 1

# variables del paginador
current_paginator = 0

HTML_DIARIO_BUTTON_ID = "#dtbDiariosOficiales:{}:j_idt32"
diaries_to_search = None
current_diary = 0
max_diary = 10

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)  # headless=True = sin ventana
    page = browser.new_page()
    page.goto("https://svrpubindc.imprenta.gov.co/diario/")
    #main loop
    time.sleep(2)
    page.select_option(HTML_NORMA_SELECT_ID, index = 1)
    page.fill(HTML_FECHA_INPUT_ID, FECHA_INICIAL)
    page.click(HTML_SEARCH_BUTTON_ID)

    time.sleep(5)

    for i in range(0, 23):
        page.click(f'//span[@class="ui-paginator-page ui-state-default ui-corner-all" and text()="{i}"]')
        page.wait_for_timeout(1000)
        time.sleep(1)