from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from pathlib import Path
 
from smtplib import SMTP
 
class SendEmail():
    
    def __init__(self , email , password):
        self.email = email
        self.password = password
 
    def message_content_headers(self , body  ):
        message = MIMEMultipart()
        # //set various headers
        message['from'] = "Kelvin Boahene"
        message['to'] = "kboahene@rxhealthinfosystems.com"
        message.attach(MIMEText(body))
        return message
 
    def send(self , message ):
        message = self.message_content_headers(message)
        try:
            with SMTP('smtp.gmail.com' , 587 ) as send:
                send.ehlo()
                send.starttls()
                send.login(self.email , self.password)
                send.send_message(message)
                print('done')
        except Exception as e:
            print(f"an unexpected error occured {e}")
 
 
    def sendWithAttachments(self , body , attachments):
        my_image = Path(attachments)
 
        # print(my_image)
        my_image = my_image.read_bytes()
        # print(my_image)
        try:
            message = self.message_content_headers(body)
            message.attach(MIMEImage(my_image))
 
            with SMTP('smtp.gmail.com' , 587 ) as send:
                send.ehlo()
                send.starttls()
                send.login(self.email , self.password)
                send.send_message(message)
                print('done')
        except Exception as e:
            print(f"an unexpected error occured {e}")  