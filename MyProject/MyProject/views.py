from django.shortcuts import render
from django.http import HttpResponse

# def homePage(request):
#     data = {
#         'title': 'Home Page',
#         'bdata': 'Welcome to my First Django page.',
#         'clist': ['php', 'java', 'django'],
#         'number': [10,50,20,40,30],
#         'studentDetails':[
#             {'name': 'Ripun', 'address': 'BBSR'},
#             {'name': 'Rashmi', 'address': 'CTC'}
#             ]
#     }
#     return render(request, "index.html", data)

# def showMe(request):
#     return HttpResponse("<h1 style='color:red'>Welcome to My First Page..!</h1>")

# def contact(request):
#     return HttpResponse("<h1 style='color:blue'>It is my contact page..!</h1>")

# def contactDetail(request, courseid):
#     return HttpResponse(courseid)


def home(request):
    return render(request, "home.html")
def about(request):
    return render(request, "about.html")
def class_i(request):
    return render(request, "class-i.html")
def contact(request):
    return render(request, "contact.html")
def profile(request):
    return render(request, "stu_profile.html")