import requests , re 
from collections import Counter
import numpy
from statistics import mean , median , stdev


# url = 'https://www.gutenberg.org/cache/epub/1112/pg1112.txt'


# response = requests.get(url)
# texts = response.text

# words = re.findall(r'\w+' , texts.lower())

# print(Counter(words).most_common(10))
# print(response.status_code)


# def parse_midpoint(range_str):
#     low , high = range_str.split('-')
#     return (float(low) + float(high)) / 2

# url = 'https://api.thecatapi.com/v1/breeds'


# response = requests.get(url)
# breeds = response.json()

# weights = [
#     parse_midpoint(b['weight']['metric'])
#     for b in breeds
# ]

# lifespans = [
#     parse_midpoint(b['life_span'])
#     for b in breeds
# ]

# print('Weight: ' , min(weights) , max(weights) , mean(weights) , median(weights) ,stdev(weights))

# print('Lifespan: ' , min(lifespans) , max(lifespans) , mean(lifespans) , median(lifespans) , stdev(lifespans))




url = 'https://restcountries.com/v3.1/all?fields=name,area,languages'

print(requests.status_codes)
countries = requests.get(url).json()

sorted_area = sorted(
    countries , key= lambda c : c.get('area' , 0) , reverse=True)[:10]
   
print('10 largest countries: ' ,
      [
          (c['name']['common'] , c['area'])
          for c in sorted_area
      ])


all_lang = []
for c in countries:
    all_lang.extend(c.get('languages' , {}).values())

print("10 most spoken languages:", Counter(all_lang).most_common(10))
print("Total unique languages:", len(set(all_lang)))





