from datetime import datetime
from dotenv import load_dotenv
import smtplib
import time
import os
load_dotenv()
# password = os.environ.get("GMAIL_PASSWORD")
# if not password:
#     raise ValueError("GMAIL_PASSWORD environment variable not set!")
name = "Rahul"
receiver_email = "rahulkoundal297@gmail.com"
receiver_dob = "03-16" 
send_hour = 17
send_min = 27


sender_email = "rahulkoundal119@gmail.com"
password = os.environ.get("GMAIL_PASSWORD")

while True:
    now = datetime.now()
    today = now.strftime("%m-%d")
    current_hour = now.hour
    current_minute = now.minute

    if today == receiver_dob and current_hour == send_hour and current_minute == send_min:
        print(f"Today is {name}'s birthday!! ")

       
        subject = "Happy Birthday!"
        body = f"Hey {name}, Happy Birthday! "
        message = f"Subject: {subject}\n\n{body}"

        
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, message)
        server.quit()

        print("Birthday email sent!")
        break

    else:
        time.sleep(20)  