from django.shortcuts import  render,redirect,get_object_or_404

from django.contrib.auth.decorators import login_required

from django.contrib.auth import authenticate, login, logout

from django.contrib.auth.models import User

from django.contrib import messages

from .models import Student

from .forms import StudentForm

def Home(request):
    return render(request,'home.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request,username=username,password=password)
        
        if user is not None:
            login(request,user)
            return redirect("/addstudent")
        else:
            messages.error(request,"user page not redirect")
            return render(request,"login.html") 
        
    return render(request,"login.html")
            
def logout_view(request):
    logout(request)
    return redirect("login")

# @login_required(login_url='login')
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return render(request, "login.html")   # ✅ must return
        elif password != confirm_password:
            messages.error(request, "Passwords do not match")
            return render(request, "signup.html")   # ✅ must return
        else: 
            User.objects.create_user(username=username, password=password)
            messages.success(request, "Account created successfully! Please log in.")
            return redirect("/login")

    return render(request, "signup.html")  # GET request

@login_required(login_url='login')
def Add_student(request):
    if request.method == "POST":
        name = request.POST.get("name")
        gender = request.POST.get("gender")
        contact = request.POST.get("contact")
        address = request.POST.get("address")

        Student.objects.create(Name=name, Gender=gender, Contact=contact, Address=address)
        return redirect("formapp:studentlist")   # 👈 important
    return render(request, "addstudent.html")

    # if request.method == 'POST':
    #     f=StudentForm(request.POST)
    #     f.save()
    #     return redirect('/studentlist')
    # else:
    #     f=StudentForm()
    #     context= {'form':f}
    #     return render(request,'addstudent.html',context)

@login_required(login_url='login')
def student_list(request):
    expo=Student.objects.all()
    return render(request,'studentlist.html',{'expo':expo})

@login_required(login_url='formapp:login')
def student_update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.Name = request.POST.get("name")
        student.Gender = request.POST.get("gender")
        student.Contact = request.POST.get("contact")
        student.Address = request.POST.get("address")
        student.save()
        return redirect("/studentlist")

    return render(request, "addstudent.html", {"student": student})
# def student_update(request,id):
#     student = get_object_or_404(Student,id=id)
#     if request.method == "POST":
#         form = StudentForm(request.POST,instance=student)
#         if form.is_valid():
#             form.save()
#             return redirect('studentlist')  # redirect to your list page
#     else:
#         form = StudentForm(instance=student)
#     return render(request, "addstudent.html", {"form": form, "student": student})

# def student_update(request,id): 
    
    # user = Student.objects.get(id=id)
    # if request.method=='POST':
    #     f=StudentForm(request.POST,instance = user)
    #     f.save()    
    #     return redirect('addstudent')
    # else:
    #     f=StudentForm(instance=user)
    #     context={"form":f}
    #     return render(request,"addstudent.html",context)
    
        
def student_delete(request,id):
    d=Student.objects.get(id=id)
    d.delete()
    return redirect('/studentlist')
                                