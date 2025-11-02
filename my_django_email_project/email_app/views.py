from django.shortcuts import render, redirect
from django.http import HttpRequest, HttpResponse
from django.views import View
from django.core.mail import send_mail
from .forms import SendEmailForm


def email_home_view(request: HttpRequest):
    return HttpResponse("ok")


class SendEmailView(View):
    def get(self, request: HttpRequest):
        form = SendEmailForm()
        context = {
            "form": form
        }
        return render(request, "email_app/send_email.html", context)
    
    def post(self, request: HttpRequest):
        form = SendEmailForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            send_mail(
                "Django email",
                "Django body email",
                "vladislavv44444@gmail.com",
                [email]
            )
            return redirect("email_home")
        else:
            form = SendEmailForm()
            context = {
                "form": form
            }
            return render(request, "email_app/send_email.html", context)
