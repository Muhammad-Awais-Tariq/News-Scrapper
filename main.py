import requests
from bs4 import BeautifulSoup
from datetime import *
current = datetime.now(timezone.utc)

url = "https://techcrunch.com/latest/"

response = requests.get(url)
content = response.content

soup = BeautifulSoup(content , "html.parser")
news = soup.find_all(class_ = "wp-block-post")
for new in news:
    headline = (new.find("h3")).text
    link = (new.find("a")["data-destinationlink"]).replace(" ", "")
    time_tag = new.find("time")

    if time_tag:
            time1 = (time_tag["datetime"]).replace("T" , " ")
            news_date = datetime.strptime(time1, "%Y-%m-%d %H:%M:%S%z")
            difference = current - news_date.astimezone(timezone.utc)
            if difference.total_seconds() < 86400:   
                print(headline , end=" ")
                print(link)