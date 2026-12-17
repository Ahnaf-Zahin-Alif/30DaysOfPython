import pandas as pd


df = pd.read_csv('day_25/hacker_news.csv')
print(df.head())
print(df.tail())
print(df.columns)


title_series = df['title']
print(title_series)


print(df.shape)


filtered_py = df['title'].str.contains('python' , case=False , na=False)
filtered_js = df['title'].str.contains('javascript' , case=False , na=False)

print(filtered_js)
print(filtered_py)


print(df[filtered_js])
print(df[filtered_py])









