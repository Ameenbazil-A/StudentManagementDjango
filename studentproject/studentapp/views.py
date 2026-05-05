from django.shortcuts import render,redirect,HttpResponse
from django.contrib.auth import authenticate,logout,login
from .models import User,Teacher,Student


# Create your views here.

def home(request):
    return render(request,"home.html")
def register(request):
    if request.method=="POST":
        FIRSTNAME=request.POST['FIRSTNAME']
        LASTNAME=request.POST['LASTNAME']
        EMAIL=request.POST['EMAIL']
        ADDRESS=request.POST['ADDRESS']
        PHONE_NUMBER=request.POST['PHONE_NUMBER']
        GUARDIAN=request.POST['GUARDIAN']
        USERNAME=request.POST['USERNAME']
        PASSWORD=request.POST['PASSWORD']
        new_user=User.objects.create_user(first_name=FIRSTNAME,last_name=LASTNAME,email=EMAIL,username=USERNAME,password=PASSWORD,usertype='student',is_active=False)
        new_user.save()
        x=Student.objects.create(student_id=new_user,address=ADDRESS,phone_number=PHONE_NUMBER,guardian=GUARDIAN)
        x.save()
        return redirect(logins)
        # return HttpResponse("registration successful")
        
        
    else:
        return render(request,"register.html")
    
    
def teacher_register(request):
    if request.method=="POST":
        FIRSTNAME=request.POST['FIRSTNAME']
        LASTNAME=request.POST['LASTNAME']
        EMAIL=request.POST['EMAIL']
        ADDRESS=request.POST['ADDRESS']
        PHONE_NUMBER=request.POST['PHONE_NUMBER']
        SALARY=request.POST['SALARY']
        EXPERIENCE=request.POST['EXPERIENCE']
        USERNAME=request.POST['USERNAME']
        PASSWORD=request.POST['PASSWORD']
        new_user=User.objects.create_user(first_name=FIRSTNAME,last_name=LASTNAME,email=EMAIL,username=USERNAME,password=PASSWORD,usertype='teacher',is_staff=True ,is_active=True)
        new_user.save()
        x=Teacher.objects.create(teacher_id=new_user,address=ADDRESS,phone_number=PHONE_NUMBER,salary=SALARY,experience= EXPERIENCE)
        x.save()
        return redirect(logins)
        # return HttpResponse("registration successful")
        
        
    else:
        return render(request,"teacher_register.html")
    
def logins(request):
    if request.method=="POST":
        USERNAME=request.POST['USERNAME']
        PASSWORD=request.POST['PASSWORD']
        userpass=authenticate(request,username=USERNAME,password=PASSWORD)
        if userpass is not None and userpass.is_superuser==1:
            return redirect('admins')
        elif userpass is not None and userpass.is_staff==1:
            login(request,userpass)
            request.session['teach_id']=userpass.id
            return redirect("teacherhome")
        elif userpass is not None and userpass.is_active==1:
            login(request,userpass)
            request.session['stud_id']=userpass.id
            return redirect("studenthome")
        else:
            return HttpResponse("invalid login")
    else:
        return render(request,"login.html")    
    
def admins(request):
    return render(request,"admins.html")

def studenthome(request):
    return render(request,"studenthome.html")

def teacherhome(request):
    return render(request,"teacherhome.html")

def adminview_teacher(request):
    x=Teacher.objects.all()
    return render(request,"adminview_teacher.html",{"data":x})

def adminview_student(request):
    x=Student.objects.all()
    return render(request,"adminview_student.html",{"data":x})

def student_delete(request,id):
    stud=Student.objects.get(id=id)
    user_id=stud.student_id.id
    stud.delete()
    user=User.objects.get(id=user_id)
    user.delete()
    return redirect(adminview_student)

def teacher_delete(request,id):
    teach=Teacher.objects.get(id=id)
    user_id=teach.teacher_id.id
    teach.delete()
    user=User.objects.get(id=user_id)
    user.delete()
    return redirect(adminview_teacher)


def approve_student(request,id):
    stud=Student.objects.select_related('student_id').get(id=id)
    stud.student_id.is_active=True
    stud.student_id.save()
    return redirect(adminview_student)

def logouts(request):
    if "stud_id" in request.session:
        del request.session['stud_id']
    else:
        if "teach_id" in request.session:
            del request.session['teach_id']
    logout(request)     
    return redirect(logins)

def edit_teacher_profile(request):
    teach=request.session.get('teach_id')
    teacher=Teacher.objects.get(teacher_id_id=teach)
    user=User.objects.get(id=teach)
    return render(request,'update_teacher.html',{'view':teacher,'data':user})

def update_teacher(request,id):
    if request.method =="POST":
        tea=Teacher.objects.get(id=id)
        uid=tea.teacher_id_id
        user=User.objects.get(id=uid)
        user.first_name=request.POST["first_name"]
        user.last_name=request.POST["last_name"]
        user.email=request.POST["email"]
        user.save()
        tea.address=request.POST["address"]
        tea.phone_number=request.POST["phone_number"]
        tea.salary=request.POST["salary"]
        tea.experience=request.POST["experience"]
        tea.save()
        return redirect('teacherhome')

def edit_student_profile(request):
    stud=request.session.get('stud_id')
    student=Student.objects.get(student_id_id=stud)
    user=User.objects.get(id=stud)
    return render(request,'update_student.html',{'view':student,'data':user})


def update_student(request,id):
    if request.method =="POST":
        stu=Student.objects.get(id=id)
        uid=stu.student_id_id
        user=User.objects.get(id=uid)
        user.first_name=request.POST["first_name"]
        user.last_name=request.POST["last_name"]
        user.email=request.POST["email"]
        user.save()
        stu.address=request.POST["address"]
        stu.phone_number=request.POST["phone_number"]
        stu.guardian=request.POST["guardian"]
        stu.save()
        return redirect('studenthome')



def studentview_teacher(request):
    x=Teacher.objects.all()
    return render(request,"studentview_teacher.html",{"data":x})

def teacherview_student(request):
    x=Student.objects.all()
    return render(request,"teacherview_student.html",{"data":x})



def index(request):
    return render(request,"index.html")