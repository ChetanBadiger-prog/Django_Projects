from django.shortcuts import render,redirect
import smtplib
from email.mime.text import MIMEText

def sentMail(request):
    if request.method == "POST":
        receiver = request.POST.get("a")
        body = request.POST.get("b")

        sender = "chetandvg2004@gmail.com"
        password = "aaxt injp qtxn qbtp"

        message = MIMEText(body)
        message["From"] = sender
        message["To"] = receiver
        message["Subject"] = "From Django"
        
    try :
        server = smtplib.SMTP("smtp.gmail.com",587)
        server.starttls()
        server.login(sender,password)
        server.send_message(message)
        return redirect("sendmail_link")
    except Exception as e:
        print(e)
    finally:
        server.quit()

    return render(request, "adminapp/index.html")

