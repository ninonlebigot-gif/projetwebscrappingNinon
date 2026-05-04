from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from fake_useragent import UserAgent
import time
import csv

options = Options()
options.add_experimental_option('useAutomationExtension', False)
options.add_experimental_option('excludeSwitches', ['enable-automation'])
options.add_experimental_option('prefs', {'profile.managed_default_content_settings.media_stream': 2})
options.add_argument('--start-maximized')
options.add_argument('--disable-infobars')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--no-sandbox')
options.add_argument('--window-size=1920,1200')
options.add_argument('--start-fullscreen')
options.add_argument('--mute-audio')
options.add_extension('./ublock.crx')
options.add_argument('--blink-settings=imagesEnabled=false')
options.add_argument('--disable-notifications')
options.add_argument('--disable-features=PreloadMediaEngagementData,MediaEngagementBypassAutoplayPolicies')
options.add_argument('--autoplay-policy=user-required')
ua = UserAgent()
user_agent = ua.random
options.add_argument(f"user-agent={user_agent}")

monpilote = webdriver.Chrome(options=options)
print('Chrome démarré')

monpilote.get('https://www.ikea.com/fr/fr/')
print('Navigation page accueil IKEA')
time.sleep(3)

try:
    monbouton = WebDriverWait(monpilote, timeout=5).until(expected_conditions.element_to_be_clickable((By.XPATH, '//button[@id="onetrust-accept-btn-handler"]')))
    time.sleep(0.5)
    monbouton.click()
    print('Cookie cliqué')
    time.sleep(2)
except Exception as e:
    print('Pas de cookie ou erreur cookie :', e)

recherche = 'canapé'
monpilote.get('https://www.ikea.com/fr/fr/search/?q=' + recherche)
print('Navigation page de recherche IKEA')
time.sleep(5)

print('--- Diagnostic XPaths ---')
test1 = monpilote.find_elements(By.XPATH, '//div[contains(@class, "plp-fragment-wrapper")]')
print('plp-fragment-wrapper :', len(test1))
test2 = monpilote.find_elements(By.XPATH, '//div[contains(@class, "plp-product")]')
print('plp-product :', len(test2))
test3 = monpilote.find_elements(By.XPATH, '//*[contains(@class, "product-compact")]')
print('product-compact :', len(test3))

print('--- Test : noms des produits ---')
listZoneNom = monpilote.find_elements(By.XPATH, '//div[contains(@class, "plp-price-module__product-name")]')
print('Nombre de noms trouvés :', len(listZoneNom))
listNoms = []
for x in listZoneNom:
    nom = x.text.strip()
    if nom:
        listNoms.append(nom)
        print('Nom:', nom)

print('--- Test : prix des produits ---')
listZonePrix = monpilote.find_elements(By.XPATH, '//span[contains(@class, "plp-price__integer")]')
print('Nombre de prix trouvés :', len(listZonePrix))
listPrix = []
for x in listZonePrix:
    prix = x.text.strip()
    if prix:
        listPrix.append(prix)
        print('Prix:', prix)

print('--- Total : noms', len(listNoms), '| prix', len(listPrix), '---')

a = []
a.append(['Nom', 'Prix'])
for i in range(len(listNoms)):
    nom = listNoms[i]
    prix = listPrix[i] if i < len(listPrix) else 'abs'
    r = [nom, prix]
    a.append(r)
    print(len(a), r)

fichier = open('ikea_canape.csv', 'w')
écrivain = csv.writer(fichier, delimiter=',')
écrivain.writerows(a)
fichier.close()
print('Fichier enregistré')

input('Presser une touche pour quitter...')
