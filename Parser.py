import requests, os, re, pandas, time
from bs4 import BeautifulSoup

HEADERS = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/95.0.4638.69 Safari/537.36'
        }

def get_page(url, HEADERS):
	page = ''
	while page == '':
		try:
			page = requests.get(url, headers = HEADERS)
			break
		except:
			print("Connection refused by the server..")
			time.sleep(5)
			print("Was a nice sleep, now let me continue...")
			continue
	soup = BeautifulSoup(page.text, 'lxml')
	return soup

def download(url):
    get_response = requests.get(url)
    file_name = url.split("/")[-1]
    with open(file_name, "wb") as out_file:
        out_file.write(get_response.content)

soup = get_page("https://labirintdoors.ru/katalog?sort=position&direction=asc&page=2", HEADERS) 
tag_a = soup.find_all("a", class_="products-list-01-item__img-wrapper")

url_list = []
dictionary_door = {}
result_description= []
kod_tovara = []
name_product = []
cena = []
proizvoditel = []
kratkoe_opisanie = []
polnoe_opisanie = []
izobrazhenie = []
publikacia = []
kolichestvo = []
metka = []
seria_dverei = []
zerkalo = []
tambur = []
vnutr_otkr = []
proizvodstvo = []
pokrytie=[]
vnutr_otdelka = []
vnesh_otdelka = []
seria_list = ["BLACK", "ТЕХНО", "PIANO", "PIANO WHITE", "Платинум", "Бетон", "COSMO", "Трендо",
"Лайн WHITE", "Нью-Йорк", "Мегаполис", "SCANDI", "URBAN", "ART", "SILVER", "Лондон", "Термо Магнит",
"CLASSIC"]


os.chdir("Двери")
for stroka in tag_a:
	if stroka.get("href") is not None:
		url = "https://labirintdoors.ru" + stroka.get("href")
		url_list.append(url)

# # ИЗОБРАЖЕНИЯ
# for stroka_list in url_list:
# 	soup = get_page(stroka_list, HEADERS)
# 	tag_a = soup.find_all("a", class_="product-gallery-01__stage-item-img-container")
# 	for stroka_tag_a in tag_a:
# 		url_img = "https://labirintdoors.ru" + stroka_tag_a.get("href")
# 		download(url_img)	

# ТЕКСТ
for stroka_list in url_list:
	soup = get_page(stroka_list, HEADERS)

	# КОД ТОВАРА
	stroka_img = ""
	tag_a = soup.find_all("a", class_="product-gallery-01__stage-item-img-container")
	for img in tag_a:
		tag_href = img.get("href")
		stroka_img = stroka_img + tag_href.split("/")[-1] + " "
	stroka_source = stroka_img.replace(" ", "|", 2)
	tag_href = stroka_img.split(" ")[0]
	kod_tovara.append(tag_href)


	# НАИМЕНОВАНИЕ ТОВАРА, СЕРИЯ ДВЕРЕЙ, ЗЕРКАЛО

	tag_h1 = soup.find("h1", class_="product-01__title")
	print(tag_h1)
		# if tag_h1 is None:
		# 	tag_h1.text = "Нет-"
	try:
		flag = False
		for stroka_seria_list in seria_list:
			novaia_stroka = tag_h1.text
			if stroka_seria_list in novaia_stroka.split("-")[0]:
				seria_dverei.append(stroka_seria_list)
				flag = True
				break
				# else:
			# seria_dverei.append("Другие")
			# print("Другие")
		if flag == False:
			seria_dverei.append("Другие")

		if "зерк" in tag_h1.text:
			zerkalo.append("Да")
		else:
			zerkalo.append("Нет")
		name_product.append(tag_h1.text)
	except AttributeError:
		pass

	# ЦЕНА
	tag_price = soup.find("div", class_="product-01__current-price")
	num = ""
	for c in tag_price.text:
		if c.isdigit():
			num = num + c
	cena.append(num)

	# ПРОИЗВОДИТЕЛЬ
	proizvoditel.append("Лабиринт")

	# КРАТКОЕ ОПИСАНИЕ/ПОЛНОЕ ОПИСАНИЕ
	tag_dt = soup.find_all("dt", class_="product-01__parameters-item-term")
	tag_dd = soup.find_all("dd", class_="product-01__parameters-item-dscr")

	stroka_opisanie = ""
	schetchik = 0
	stroka_kratkoe_opisanie = ""
	for i in range(len(tag_dt)):
		schetchik = schetchik + 1
		if schetchik < 5:
			stroka_kratkoe_opisanie = stroka_kratkoe_opisanie + str(tag_dt[i].text) + ": " + str(tag_dd[i].text) + "\n"
		stroka_opisanie = stroka_opisanie + str(tag_dt[i].text) + ": " + str(tag_dd[i].text) + "<br />" + "\n"
		# result_description[tag_dt[i].text] = tag_dd[i].text
	stroka_kratkoe_opisanie = "<p>" + stroka_kratkoe_opisanie + "</p>"
	kratkoe_opisanie.append(stroka_kratkoe_opisanie)
	polnoe_opisanie.append(stroka_opisanie)

	# ИЗОБРАЖЕНИЕ
	izobrazhenie.append(stroka_source)

	# СТАТУС ПУБЛИКАЦИИ
	publikacia.append("1")

	# КОЛИЧЕСТВО
	kolichestvo.append("-1")

	# МЕТКА
	metka.append("")

	
	# seria_dverei.append("")
	# zerkalo.append("")
	tambur.append("")

	vnutr_otkr.append("")

	proizvodstvo.append("Йошкар Ола")

	pokrytie.append("")

	vnutr_otdelka.append("")

	vnesh_otdelka.append("")


dictionary_door["Код товара"] = kod_tovara
dictionary_door["Наименование товара"] = name_product
dictionary_door["Цена"] = cena
dictionary_door["Производитель"] = proizvoditel
dictionary_door["Краткое описание"] = kratkoe_opisanie
dictionary_door["Полное описание"] = polnoe_opisanie
dictionary_door["Изображение"] = izobrazhenie
dictionary_door["Статус публикации"] = publikacia
dictionary_door["Количество"] = kolichestvo
dictionary_door["Метка"] = metka
dictionary_door["Серия дверей"] = seria_dverei
dictionary_door["С зеркалом"] = zerkalo
dictionary_door["Тамбурные"] = tambur
dictionary_door["Внутреннее открывание"] = vnutr_otkr
dictionary_door["Производство"] = proizvodstvo 
dictionary_door["Покрытие"] = pokrytie
dictionary_door["Внутренняя отделка"] = vnutr_otdelka
dictionary_door["Внешняя отделка"] = vnesh_otdelka


df = pandas.DataFrame(dictionary_door)
df.to_excel('./teams.xlsx')










