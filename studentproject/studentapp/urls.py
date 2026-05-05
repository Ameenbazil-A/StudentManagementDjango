from django.urls import path
from studentapp import views

urlpatterns = [
    path('',views.home),
    path('home',views.home),
    

    path('register',views.register),
    path('teacher_register',views.teacher_register),
    path('logins',views.logins),
    path('admins',views.admins,name='admins'),
    path('studenthome',views.studenthome,name='studenthome'),
    path('teacherhome',views.teacherhome,name='teacherhome'),
    path('adminview_teacher',views.adminview_teacher),
    path('adminview_student',views.adminview_student),
    path('student_delete/<int:id>',views.student_delete),
    path('teacher_delete/<int:id>',views.teacher_delete),
    path('approve_student/<int:id>',views.approve_student),
    path('logouts',views.logouts),
    path('edit_teacher_profile',views.edit_teacher_profile,name='edit_teacher_profile'),
    path('update_teacher/<int:id>',views.update_teacher,name='update_teacher'),

    path('studentview_teacher',views.studentview_teacher),
    path('teacherview_student',views.teacherview_student),

    path('edit_student_profile',views.edit_student_profile,name='student_profile'),
    path('update_student/<int:id>',views.update_student,name='update_student'),


    path('index',views.index),








    
    
    
]