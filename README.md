# 📈 Stock News Alert System (Tesla – TSLA)

A Python automation script that monitors Tesla (TSLA) stock price changes and sends an email alert with the latest news articles whenever the stock price changes by 5% or more compared to the previous day.

This project integrates Alpha Vantage, NewsAPI, and Gmail SMTP to demonstrate real-world API usage, automation, and email notifications.

---

## 📌 Features

- 📊 Fetches daily stock data using **Alpha Vantage API**
- 📉 Calculates percentage change between last two trading days
- 📰 Fetches top 3 latest news articles using NewsAPI
- 📧 Sends a detailed email alert if price change ≥ 5%
- 🔐 Uses environment variables for secure API keys & credentials

---

## 🛠️ Technologies Used

- Python  
- Alpha Vantage API (Stock data)  
- NewsAPI (News articles)
- SMTP (Gmail)  
- requests  
- python-dotenv  

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/GhazanfarTaqi/TradingNewsAlert.git
cd TradingNewsAlert
```
### 2️⃣ Install Dependencies
```bash
pip install requests python-dotenv
```
### 3️⃣ Create a .env File


Create a .env file in the root directory and add:
```bash
ALPHA_VANTAGE_API_KEY=your_alpha_vantage_api_key_here
NEWS_API_KEY=your_newsapi_key_here
myEmail=YOUR_GMAIL_ADDRESS
googlePass=YOUR_GMAIL_APP_PASSWORD
```
## 📬 Email Format

```bash
Tesla Inc ⬆️ 5.4%

Headline: Tesla Shares Surge After Earnings
Brief: Tesla reported higher-than-expected profits...

Headline: Elon Musk Announces New Model
Brief: Tesla reveals plans for a new affordable EV...

Headline: Market Reacts to Tesla Growth
Brief: Analysts weigh in on Tesla’s future...
```
## 📈 How It Works

1. Fetches Tesla’s daily stock prices

2. Compares yesterday’s and the day-before-yesterday’s closing prices

3. Calculates the percentage difference

3. If the difference is ≥ 5%:

    - Fetches the latest 3  Tesla-related news articles
    - Formats them into an email

    - Sends the email alert

## License

[@ghazanfartaqi](https://github.com/GhazanfarTaqi)
