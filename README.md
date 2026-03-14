# News Scrapper (Tech & Medical News)
It’s a simple command-line based news scrapper that collects the latest technology and medical news from different websites and displays them to the user.

## Features
- Fetches latest technology news from TechCrunch
- Fetches latest technology news from The Verge
- Fetches medical news from Medical News Today
- Filters tech news based on user-defined time (in hours)
- Removes duplicate tech news headlines using a similarity comparison algorithm
- Randomizes the order of tech news for variety
- Allows the user to select how many news articles to display
- Displays headline and link for each article in the terminal
- Simple command line interface for selecting news categories

## How the Program Works
Run the program and choose a news category from the menu.

- **Tech News (Option 1)**: The program collects technology news from TechCrunch and The Verge. It filters the news based on the number of hours entered by the user. Duplicate headlines are removed using a similarity function and the final news list is shuffled before displaying.
- **Medical News (Option 2)**: The program collects health and medical news from Medical News Today and displays the headline, link, and publication date.
- **All News (Option 0)**: The program displays both medical news and technology news.

After selecting the category, the user chooses how many news articles they want to view, and the program prints the requested number of headlines with links.

## How to Run the Program
1. Make sure **Python** is installed.
2. Install all required modules using the `requirements.txt` file:
   ```bash
   pip install -r requirements.txt
3. Run the program
   ```bash
   python main.py

## File Structure
```bash
project/
│── main.py
│── README.md
│── requirements.txt
```

## Technologies Used
- Python
- requests
- BeautifulSoup
- datetime
- random

## Notes
- The program requires an active internet connection to fetch news.
- If the structure of the news websites changes, the scraper may need to be updated.
- Duplicate news detection works using a word similarity comparison between headlines.

## Author
Muhammad Awais Tariq

---
If you like this project, consider giving it a star on GitHub!