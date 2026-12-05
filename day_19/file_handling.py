import json
from collections import Counter
import os
import re
import csv
# def count_lines_words(file_path):
#     with open(file_path , 'r' , encoding='utf-8') as f:
#         text = f.read()

#     lines = text.splitlines()
#     words = text.split()
#     return len(lines) , len(words)



# print(count_lines_words('./data/obama.txt'))
# print(count_lines_words('./data/michelle.txt'))
# print(count_lines_words('./data/trump.txt'))
# print(count_lines_words('./data/melina.txt'))



# def most_spoken_language(file_path , limit):
#     with open(file_path , 'r' , encoding='utf-8') as f:
#         data = json.load(f)

#     all_lang =[]
#     for country in data:
#         all_lang.extend(country['languages'])

#     return Counter(all_lang).most_common(limit)


# print(most_spoken_language('./data/countries_data.json' , 10))



# def most_populated(file_path , limit):
#     with open(file_path , 'r' , encoding='utf-8') as f:
#         data = json.load(f)

#     sorted_population = sorted(
#         data , key=lambda item : item['population'], reverse=True
#     )

#     return [
#         {'country': item['name'] , 'population': item['population'] } for item in sorted_population[:limit]
#     ]    


# print(most_populated('./data/countries_data.json' , 10))



# def extract_emails(file_path):
#     emails = []
#     with open(file_path , 'r' , encoding='utf-8') as f:
#         for line in f:
#             if line.startswith('From:'):
#                 email = line.split()[1]
#                 emails.append(email)
#     return emails

# print(extract_emails('./data/email_exchanges_big.txt'))


# def find_most_common_words(source , limit):
#     if os.path.isfile(source):
#         with open(source , 'r' , encoding='utf-8') as f:
#             text = f.read()
#         words = text.split()
#         return [
#             (count , word) for word , count in Counter(words).most_common(limit)
#         ] 
        
#     else:
#         text = source
#         words = text.split()
#         return[
#             (count , word) for word , count in Counter(words).most_common(limit)
#         ]

# print(find_most_common_words('./data/obama.txt' , 10))
# print(find_most_common_words('I LOVE SABIHA' , 10))

# def clean_text(source):
#     if os.path.isfile(source):
#         with open(source , 'r' , encoding='utf-8') as f:
#             text = f.read()
#         cleaned = re.sub(r'[^a-zA-Z\s]' , '' , text)
#         return re.sub(r'\s+' , ' ' , cleaned).strip().lower()
#     else:
#          text = source
#          cleaned = re.sub(r'[^a-zA-Z\s]' , '' , text)
#          return re.sub(r'\s+' , ' ' , cleaned).strip().lower()
     
     
# def remove_support_words(text):    
#      stop_words = {'the' , 'and' , 'is' , 'a' , 'to' , 'of' , 'in' }
#      splitted = text.split()
#      return [
#          word for word in splitted if word not in stop_words
#      ]
     

# def similar_text(source1 , source2):
#     words1 = remove_support_words(clean_text(source1))
#     words2 = remove_support_words(clean_text(source2))

#     set1 = set(words1)
#     set2 = set(words2)

#     if not(set1 | set2):
#         return 0.0

#     return len(set1 & set2) / len(set1 | set2)


# print(similar_text("./data/michelle.txt", "./data/melina.txt"))



# def most_repeated_words(file_path , limit):
#     with open(file_path , 'r' , encoding='utf-8') as f:
#         text = f.read()

#     words = re.findall(r'\w+' , text.lower())

#     return[
#         (count , word) for word , count in Counter(words).most_common(limit) 
#     ]


# print(most_repeated_words('./data/romeo_and_juliet.txt' , 10))

def count_hacker_news(file_path):
    python_count = 0
    javascript_count = 0
    java_only_count = 0

    with open(file_path , 'r' , encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            line = ' '.join(row).lower()
            if 'python' in line:
                python_count += 1
            if 'javascript' in line:
                javascript_count += 1
            if 'java' in line and 'javascript' not in line:
                java_only_count += 1

        return python_count , javascript_count , java_only_count

print(count_hacker_news('./data/hacker_news.csv'))
 