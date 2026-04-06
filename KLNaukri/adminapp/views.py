from django.shortcuts import render, redirect
from .forms import UserForm, FeedbackForm
import pytz
import datetime

def adminapphomepage(request):
    return render(request,'adminapp/projecthomepage.html')

def printer(request):
    user_input = ""
    if request.method == 'POST':
        user_input = request.POST['klu']
    a1 = {'klu': user_input}
    return render(request,'adminapp/printer.html', a1)

def timetable(request):
    return render(request,'adminapp/timetable.html')

def time1(request):
    if request.method == 'POST':
        klu = request.POST.get('klu')
        time1 = pytz.timezone(klu)
        print("Current Time is:", datetime.datetime.now(time1))

    return render(request,'adminapp/time1.html')

def signup(request):
    form = UserForm()
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('adminapphomepage')

    return render(request,'adminapp/signup.html', {'form': form})

from .forms import *
from django.core.mail import send_mail
def feedback_view(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save()
            send_mail(
                subject="Feedback Submitted Successfully",
                message=(
                    f"Dear {feedback.student_name},\n\n"
                    "Thank you for submitting feedback "
                    "for your course at KL University.\n\n"
                    "Your response has been recorded successfully."
                ),
                from_email='mahi.korrapati20@gmail.com',
                recipient_list=[feedback.student_email],
                fail_silently=False
            )
            return render(request,"adminapp/success.html")
    else:
        form = FeedbackForm()

    return render(request,"adminapp/feedback_form.html",{"form": form})