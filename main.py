import requests
from bs4 import BeautifulSoup
from datetime import *
import random

#helper functions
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

def similarity (n1 , n2):
     set1 = set(n1.lower().split())
     set2 = set(n2.lower().split())

     comman = set1.intersection(set2)
     similarity_value = len(comman) / max(len(set1) , len(set2))

     if similarity_value < 0.6:
          return False
     return True


#Tech news functions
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

def print_tech_news():
    Hours = int(input("Enter the hours of the news that you want : "))
    tech_news = get_tech_news(Hours)
    while True:
        no_of_news = int(input ("How many news you want : "))
        if no_of_news <= len(tech_news):
            break
        print(f"No of news is greater then avaliables news the currently avaliables news are : {len(tech_news)}")
    for news in tech_news[:no_of_news]:
        print(news["Heading"])
        print(news["link"] , end="\n\n")


#Medical news functions
def medical_today():
    medical_news_list = []
    soup = BeautifulSoup(get_website("https://www.medicalnewstoday.com/news") , "html.parser")
    all_news = soup.find_all("li")
    for news in all_news:
        all_news_dict = {}
        headline = (news.find(class_="css-6y2217 css-12no7hq"))
        if headline:
            all_news_dict["Heading"] = headline.text
        news_class = news.find(class_="css-aw4mqk")
        if news_class:
            all_news_dict["link"] = (news_class["href"]).replace(" ", "")         

        date = (news.find(class_="css-1fealz5"))
        if date:
            all_news_dict["Date"] = date.text
        
        if all_news_dict:
            medical_news_list.append(all_news_dict)

    return medical_news_list

def print_medical_news():
    medical_news = medical_today()
    while True:
        no_of_news = int(input ("How many medical news you want : "))
        if no_of_news <= len(medical_news):
            break
        print(f"No of news is greater then avaliables news the currently avaliables news are : {len(medical_news)}")
    for news in medical_news[:no_of_news]:
        print(news["Heading"])
        print(news["link"])
        print(news["Date"] ,  end="\n\n")    

#main
def main(): 
    while True:
        news_option = int(input("Select the news you want 1- Tech , 2- Medicine , 0-All : "))
        if news_option in [0,1,2]:
            break
        print("Enter the number in the valid range (0-2)")

    if news_option == 1:
        print_tech_news()
    elif news_option == 2:
        print_medical_news()
    else:
        print_medical_news()
        print_tech_news()
    

if __name__ == "__main__":
     main()