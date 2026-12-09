import requests
from bs4 import BeautifulSoup
import json

# url = 'http://www.bu.edu/president/boston-university-facts-stats/'


# headers = {'User-Agent': '30DaysOfPythonLearningBot/1.0 (educational project)'}
# response = requests.get(url, headers=headers)
# print('Status:', response.status_code)

# content = response.content

# soup = BeautifulSoup(content , 'html.parser')



# facts = {}

# for item in soup.find_all('li'):
#     label = item.find('span' , class_='stat-label')
#     figure = item.find('span' , class_='stat-figure')
#     if label and figure:
#         facts[label.get_text(strip=True)] = figure.get_text(strip=True)


# with open('bu_facts.json' , 'w' , encoding='utf-8') as f:
#     json.dump(facts , f , indent=4 , ensure_ascii=False)



# url = 'https://archive.ics.uci.edu/datasets'

# headers = {'User-Agent': '30DaysOfPythonLearningBot/1.0 (educational project)'}
# response = requests.get(url, headers=headers)
# print('Status:', response.status_code)

# content = response.content

# soup = BeautifulSoup(content , 'html.parser')


# datasets = []
# for row in soup.find_all('div' , attrs={'role': 'row'}):
#     title = row.find('h2')
#     description = row.find('p')
#     if title and description:
#         datasets.append({
#             'title': title.get_text(strip=True) ,
#             'description': description.get_text(strip=True)           
#         })

# print('Found Datasets: ' , len(datasets))


# with open('uci_datasets.json' , 'w' , encoding='utf-8') as f:
#     json.dump(datasets , f , indent=4 , ensure_ascii=False)





url = 'https://en.wikipedia.org/wiki/List_of_presidents_of_the_United_States'

headers = {'User-Agent': '30DaysOfPythonLearningBot/1.0 (educational project)'}
response = requests.get(url, headers=headers)
print('Status:', response.status_code)

content = response.content

soup = BeautifulSoup(content , 'html.parser')

print(response.status_code)
# presidents = []

# table = soup.find('table', class_='wikitable')
# if table:
#     for row in table.find_all('tr'):
#         cells = row.find_all('td')
#         if len(cells) < 7:
#             continue
#         presidents.append({
#             'name': cells[1].get_text(' ', strip=True),
#             'term': cells[2].get_text(' ', strip=True),
#             'party': cells[4].get_text(' ', strip=True),
#             'election': cells[5].get_text(' ', strip=True),
#             'vice_president': cells[6].get_text(' ', strip=True)
#         })

# print('Found presidents:', len(presidents))

presidents = []

table = soup.find('table' , class_='wikitable')
if table:
    for row in table.find_all('tr'):
        cells = row.find_all('td')
        if len(cells) < 7:
            continue
        presidents.append({
            'name': cells[1].get_text(' ' , strip=True),
            'term': cells[2].get_text(' ' , strip=True),
            'party': cells[4].get_text(' ' , strip=True),
            'election': cells[5].get_text(' ' , strip=True),
            'vice_president': cells[6].get_text(' ' , strip=True)               
        })    


print('Found presidents: ' , len(presidents))


with open('president.json' , 'w' , encoding='utf-8') as f:
    json.dump(presidents , f , indent=4 , ensure_ascii=False)




