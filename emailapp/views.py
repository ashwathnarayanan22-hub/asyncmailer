from django.shortcuts import render
from .models import Customer
from .tasks import send_welcome_email_to_admin

def create_customer(request):
    message = ""
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")

        if name and email:
          
            Customer.objects.create(name=name, email=email)

           
            send_welcome_email_to_admin.delay(email)
            message = f"🎉 Thank you, {name}! You’ve been registered successfully."

    return render(request, "register.html", {"message": message})
