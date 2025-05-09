from Dashboard.models import *

from django.contrib.auth import authenticate,logout, login as dj_login

def permission(request):
    if request.user.is_authenticated:
        email = request.user
        audiologistmenu = Audiologistmenu.objects.filter(user=email).first()          
        is_audiologist = email.is_audiologist
        selected_permissions = []
        if audiologistmenu and audiologistmenu.Dashboard == '1':
            selected_permissions.append('Dashboard')
        if audiologistmenu  and audiologistmenu.manage_audiologist == '1':
            selected_permissions.append('manage_audiologist')
        if audiologistmenu and audiologistmenu.Manage_Patients =='1':
            selected_permissions.append('Manage_Patients')
        if audiologistmenu and audiologistmenu.manage_audiologist=='1':
            selected_permissions.append('manage_audiologist')    
        if audiologistmenu and audiologistmenu.Manage_Appointments =='1':
            selected_permissions.append('Manage_Appointments')
        if audiologistmenu and audiologistmenu.Hearing_Tests =='1':
            selected_permissions.append('Hearing_Tests')    
        if audiologistmenu and audiologistmenu.Suppliers =='1':
            selected_permissions.append('Suppliers')
        if audiologistmenu  and audiologistmenu.Hearing_Aids_Catalog == '1':
            selected_permissions.append('Hearing_Aids_Catalog')
        if audiologistmenu and audiologistmenu.Fit_Configure =='1':
            selected_permissions.append('Fit_Configure')
        if audiologistmenu and audiologistmenu.Real_Time_Simulation =='1':
            selected_permissions.append('Real_Time_Simulation')
        if audiologistmenu and audiologistmenu.Follow_Up_Reminders =='1':
            selected_permissions.append('Follow_Up_Reminders')
        if audiologistmenu and audiologistmenu.Manage_Performance=='1':
            selected_permissions.append('Manage_Performance')    
       
               
        context = {
            'is_audiologist': is_audiologist,
            'selected_permissions': selected_permissions
        }
        return context
    else:
        context="abc"
        return {"context":context}
