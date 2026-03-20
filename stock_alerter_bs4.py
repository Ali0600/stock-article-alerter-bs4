import requests
import smtplib
from email.message import EmailMessage
import os
from bs4 import BeautifulSoup


KEYWORD = os.environ['KEYWORD']  
URL = 'N/A' # Hidden for privacy reasons

EMAIL_PASSWORD = os.environ['EMAIL_PASSWORD']
EMAIL_FROM = os.environ['EMAIL_FROM']
EMAIL_TO = os.environ['EMAIL_TO']


def send_email(subject, body):
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = os.environ['EMAIL_FROM']
    msg['To'] = os.environ['EMAIL_TO']
    msg.set_content(body)

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smpt:
        smpt.login(os.environ['EMAIL_FROM'], os.environ['EMAIL_PASSWORD'])
        smpt.send_message(msg)


def lambda_handler(event=None, context=None):
    try:
        res = requests.get(URL, headers={'User-Agent': 'Mozilla/5.0'})
        soup = BeautifulSoup(res.text, 'html.parser')
        print("Soup: " + str(soup))
        elements = soup.select('div[data-testid^="post-item-"] h4 a')

        link = elements[0].get('href')
        link = "URL" + link # Hidden for privacy reasons
        print("Link: " + str(link))
        title = elements[0].get_text().strip()
        print("Title: " + str(title))
        if KEYWORD.lower() in title.lower():
             print("Keyword found in title, sending email...")
             send_email(f"New Article Alert: {title}", f"Check out the article here: {link}")
        return title, link
    except Exception as e:
        print(f"[ERROR] Failed to get article info: {e}")
        send_email("Error in Article Alert", f"An error occurred: {e}")
    return None, None

def main():
        title, link = lambda_handler()
        #send_email(f"New Article Alert: {title}", f"Check out the article here: {link}")

if __name__ == "__main__":
    main()