import requests
from bs4 import BeautifulSoup
from datetime import *
import random

def get_website(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    }    
    url = url
    response = requests.get(url,headers=headers)
    content = response.content   
    return content

def calc_time_diff(raw_news_time):
    current_user_time = datetime.now(timezone.utc)
    formated_news_time = datetime.fromisoformat(raw_news_time)
    difference_of_time = current_user_time - formated_news_time.astimezone(timezone.utc)

    return difference_of_time.total_seconds()

def tech_crunch(filtering_seconds):
    Tech_news_list = []
    soup = BeautifulSoup(get_website("https://techcrunch.com/latest/") , "html.parser")
    all_news = soup.find_all(class_ = "wp-block-post")
    for news in all_news:
        headline = (news.find("h3")).text
        link = (news.find("a")["data-destinationlink"]).replace(" ", "")
        time_tag = news.find("time")
        if time_tag:
                difference_of_time_Second = calc_time_diff((time_tag["datetime"]))
                if difference_of_time_Second <  filtering_seconds: 
                    Tech_news_list.append({
                         "Heading" : headline.strip(),
                         "link" : link
                    })

    return Tech_news_list

def similarity (n1 , n2):
     set1 = set(n1.lower().split())
     set2 = set(n2.lower().split())

     comman = set1.intersection(set2)
     similarity_value = len(comman) / max(len(set1) , len(set2))

     if similarity_value < 0.6:
          return False
     return True

def the_verge(filtering_seconds):
    the_verge_news_list = []
    soup = BeautifulSoup(get_website("https://www.theverge.com/news") , "html.parser")
    all_news = soup.find_all(class_ = "duet--content-cards--content-card duet--content-cards--quick-post yy0d3l4 yy0d3l9")
    for news in all_news:
        headline = news.find("a")["aria-label"]
        link = "https://www.theverge.com" + news.find("a")["href"]
        time = news.find("time")["datetime"]
        if time:
                difference_of_time_Second = calc_time_diff(time)
                if difference_of_time_Second <  filtering_seconds: 
                    the_verge_news_list.append({
                         "Heading" : headline.strip(),
                         "link" : link
                    })   
        
    return the_verge_news_list

def get_tech_news(filtering_time):
    filtering_seconds = filtering_time * 3600
    Tech_news_list = []
    tech_crunch_news_list = tech_crunch(filtering_seconds)
    the_verge_news_list = the_verge(filtering_seconds)
    Tech_news_list = tech_crunch_news_list
    
    for news in the_verge_news_list:
        is_duplicate = False
        for tech_news in Tech_news_list:
            if similarity(news["Heading"] , tech_news["Heading"]):
                is_duplicate = True
                break
        if is_duplicate == False:
            Tech_news_list.append(news)
    
    random.shuffle(Tech_news_list)  
    return Tech_news_list

def main(): 
    Hours = int(input("Enter the hours of the news that you want : "))
    tech_news = get_tech_news(Hours)
    while True:
        no_of_news = int(input ("How many news you want : "))
        if no_of_news <= len(tech_news):
             break
        print(f"No of news is greater then avaliables news the currently avaliables news are : {len(tech_news)}")

    for _ in range(no_of_news):
        for news in tech_news:
            print(news["Heading"])
            print(news["link"])
            print(" ")

if __name__ == "__main__":
     main()