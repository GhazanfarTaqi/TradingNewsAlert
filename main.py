from requests import *
from smtplib import *
from datetime import datetime,timedelta
import os
from dotenv import load_dotenv
from email.message import EmailMessage
import smtplib as sp

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
ALPHA_VANTAGE_API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")
googlePass =  os.getenv("googlePass")
myEmail = os.getenv("myEmail")

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

#GETS THE DAILY TRADING DATA
current_date = datetime.now() - timedelta(1)
current_date = datetime.strftime(current_date, '%Y-%m-%d')

yesterday_date = datetime.now() - timedelta(2)
yesterday_date = datetime.strftime(yesterday_date,'%Y-%m-%d')

data_parameter = {
    "function":"TIME_SERIES_DAILY",
    "symbol":STOCK,
    "apikey":ALPHA_VANTAGE_API_KEY
}
data_respose = get(STOCK_ENDPOINT,data_parameter)
data_respose_json = data_respose.json()
today_data = data_respose_json["Time Series (Daily)"][current_date]["4. close"]
yesterday_data = data_respose_json["Time Series (Daily)"][yesterday_date]["4. close"]

#calculating abs diff percentage
isup = True
if(float(today_data) - float(yesterday_data)<0):
    isup = False
absolute_diff = abs(float(today_data) - float(yesterday_data))
percentage_diff = (absolute_diff / ((float(today_data)+float(yesterday_data))/2)) * 100

if(percentage_diff>= 5.0):
    # GETS THE NEWS ARTICLES
    news_parameters = {
    "q":"tesla",
    "apikey":NEWS_API_KEY
    }
    news_response = get(NEWS_ENDPOINT,news_parameters)
    news_response_json =  news_response.json()

    article1 = news_response_json["articles"][0]
    article2 = news_response_json["articles"][1]
    article3 = news_response_json["articles"][2]

    subject = f"{COMPANY_NAME} {"⬆️" if isup else "⬇️"} {percentage_diff} "
    article1_msg = f"HeadLine: {article1['title']} \nBrief: {article1['description']}"
    article2_msg = f"HeadLine: {article2['title']} \nBrief: {article2['description']}"
    article3_msg = f"HeadLine: {article3['title']} \nBrief: {article3['description']}"

    email_body = f"{article1_msg} \n\n\n{article2_msg} \n\n\n{article3_msg}"

    msg = EmailMessage()
    msg.set_content(email_body)
    msg["Subject"] = subject
    msg['From'] = myEmail
    msg["To"] = "ghazanfartaqi23@gmail.com"
    with sp.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=myEmail,password=googlePass)
        connection.send_message(msg)
    

