import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

# GitHub Secrets থেকে ডাটা পড়া হচ্ছে
NEWS_API_KEY = os.environ.get("95717e730d8b490080cf0f9ab9cbd6b9")
SENDER_EMAIL = os.environ.get("mahmudruhan01@gmail.com")
APP_PASSWORD = os.environ.get("Arfpiqqlekqwrmayi")
RECEIVER_EMAIL = os.environ.get("mahmudruhan01@gmail.com")

# খবরের ক্যাটাগরি (business, technology, sports ইত্যাদি ব্যবহার করতে পারেন)
CATEGORY = "technology" 

def get_news():
    url = f"https://newsapi.org/v2/top-headlines?category={CATEGORY}&language=en&apiKey={NEWS_API_KEY}"
    response = requests.get(url)
    news_data = response.json()

    if news_data.get("status") != "ok":
        return "<p>খবর সংগ্রহ করতে সমস্যা হয়েছে। API Key বা কানেকশন চেক করুন।</p>"

    articles = news_data.get("articles", [])[:10] # সেরা ১০টি খবর
    news_content = f"<h2>আজকের {CATEGORY.capitalize()} নিউজ আপডেট</h2><ul>"

    for article in articles:
        title = article.get("title") or "No Title"
        summary = article.get("description") or "No Summary available."
        article_url = article.get("url") or "#"
        
        news_content += f"<li><b><a href='{article_url}'>{title}</a></b><br>{summary}</li><br>"

    news_content += "</ul>"
    return news_content

def send_email(content):
    msg = MIMEMultipart("alternative")
    msg['Subject'] = f"Daily News Update: {CATEGORY.capitalize()}"
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL

    html_part = MIMEText(content, 'html')
    msg.attach(html_part)

    try:
        # জিমেইলের SMTP সার্ভার ব্যবহার করে ইমেইল পাঠানো
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())
        server.quit()
        print("Email sent successfully!")
    except Exception as e:
        print(f"Error sending email: {e}")

if __name__ == "__main__":
    news = get_news()
    send_email(news)
