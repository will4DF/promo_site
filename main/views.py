from django.shortcuts import render

def home(request):
    user_name = None
    user_message = None

    if request.method == "POST":
        user_name = request.POST.get("name")
        user_message = request.POST.get("message")

        # Basic error checking
        if not user_name or not user_message:
            error = "Please fill in both fields."
            return render(request, "main/home.html", {"error": error})

    context = {
        "user_name": user_name,
        "user_message": user_message
    }

    return render(request, "main/home.html", context)
