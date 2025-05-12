from django.shortcuts import render,redirect
from django.views import View
from django.contrib import messages
from Dashboard.models import *
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth import update_session_auth_hash
from django.http import HttpResponse
from Dashboard.admin import* 
import random
import string
from django.template.loader import get_template
from xhtml2pdf import pisa
import matplotlib.pyplot as plt
from io import BytesIO
from django.core.files.base import ContentFile
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
import uuid
import json
import io
import base64
from django.db.models import CharField
from django.db.models.functions import Cast 
from django.contrib.auth.hashers import make_password

# Create your views here.
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
# class IndexView(View):
#     def get(self, request):
#         totapatients = Patient.objects.all().count()
#         totalappointments = Appointment.objects.all().count()
#         totalsuppliers = Supplier.objects.all().count()
#         totalaudiologist = Audiologist.objects.all().count()
#         recent_patients = Patient.objects.order_by('-created_at')[:10]
#         users = request.user.id
#         print(users)
#         user_instance = CustomUser.objects.get(id=users)
#         if user_instance.is_superuser:
#             is_superuser = 'is_superuser'
#             selected_permissions = None  
#         else:
#             is_superuser = 'not_superuser'  
#         return render(request, 'dashboard/index.html', {
#             'is_superuser': is_superuser,
#             'total_patients':totapatients,
#                         'total_appointments':totalappointments,
#                         'total_suppliers':totalsuppliers,
#                         'recent_patients':recent_patients,
#                         'active1': 'active',
#                         'totalaudiologist':totalaudiologist
           
#         })
    

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class IndexView(View):
    def get(self, request):
        if not request.user.is_authenticated:
            return redirect('admin_login')

        context = {
            'active1': 'active',
        }

        # Common data
        totapatients = Patient.objects.count()
        totalappointments = Appointment.objects.count()
        totalsuppliers = Supplier.objects.count()
        totalaudiologist = Audiologist.objects.count()
        recent_patients = Patient.objects.order_by('-created_at')[:10]

        if request.user.is_superuser:
            print("Admin user")
            context.update({
                'is_superuser': True,
                'total_patients': totapatients,
                'total_appointments': totalappointments,
                'total_suppliers': totalsuppliers,
                'totalaudiologist': totalaudiologist,
                'recent_patients': recent_patients,
            })
            return render(request, 'dashboard/index.html', context)

        totalaudiologist = Audiologist.objects.count()
        if request.user.is_audiologist:
            print("Audiologist user")
            context.update({
                'is_audiologist': True,
                'totalaudiologist': totalaudiologist,
            })
            return render(request, 'dashboard/index.html', context)
           
        messages.error(request, 'Unauthorized access.')
        return redirect('admin_login')

    
class AdminLogin(View):
    def get(self,request):
        if request.user.is_authenticated:
            return redirect('index')
        return render(request,'dashboard/admin-login.html')
    def post(self, request):
        email = request.POST.get('email')
        print(email,'hjsdffg')
        password = request.POST.get('password')
        print(password,'hjsdffg')
        user = authenticate(request=request,email=email,password=password) 
        print(user,'hjsdffg')
        if user:
            user_data= CustomUser.objects.filter(email=email).first()
            if user_data.is_superuser == True:
                login(request,user)
                messages.success(request,'Login Successfully')
                return redirect('index')
        messages.error(request, 'Wrong email  and Password')
        return render(request, 'dashboard/admin-login.html')
    

# class Audiologist_login(View):
#     def get(self,request):
#         if request.user.is_authenticated:
#             return redirect('index')
#         return render(request,'dashboard/audiologist_login.html')
#     def post(self, request):
#         email = request.POST.get('email')
#         password = request.POST.get('password')
#         user = authenticate(request=request,email=email,password=password) 
#         print(user,'user')
#         if user:
#             user_data= CustomUser.objects.filter(email=email).first()
#             if user_data.is_audiologist == True:
#                 login(request,user)
#                 messages.success(request,'Audiologist Login Successfully')
#                 return redirect('index')
#         messages.error(request, 'Wrong email  and Password')
#         return render(request, 'dashboard/audiologist_login.html')
    

class Audiologist_login(View):
    def get(self,request):
        return render(request,'dashboard/audiologist_login.html')
    def post(self,request):
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = CustomUser.objects.all()
        user =  authenticate(email=email,password=password)
        if user is not None:
            if user.is_audiologist==True:
                if CustomUser.objects.filter(email=email,is_audiologist=True):
                    login(request,user)
                    messages.success(request,"login successfully")
                    return redirect('index')
                else:
                    messages.error(request,'Invalid email or password')
            else:
                    messages.error(request,'Sorry You are not audiologist member')
        else:
            messages.error(request, 'Invalid email or password')
        return render(request,'dashboard/audiologist_login.html')



               


@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')   
class AdminUpdateProfile(View):
    def get(self,request):
        if request.user.is_superuser:
            admindata = CustomUser.objects.filter(id=request.user.id,is_superuser=True)
            return render(request,'dashboard/admin-profile.html',{'admindata':admindata})   
        messages.error(request, "You are not authorized to access this page.")
        return redirect('index')  

    def post(self, request):
        id = request.user.id
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        profile_pic = request.FILES.get('profile_pic')
        print(profile_pic,'profile_pic')
        user = CustomUser.objects.get(id=id)
        user.first_name = first_name
        user.last_name = last_name
        user.email = email
        user.phone_number = phone_number
        if profile_pic:
            user.profile_pic = profile_pic  
       
        user.save()
        messages.success(request,'User Profile Updated Successfully!!')
        return redirect('index')      
    
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class Admin_changepassword(View):
    def get(self,request):
        return render(request,'dashboard/admin-reset-password.html')
    def post(self,request):
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        if new_password == confirm_password:
            user = CustomUser.objects.get(id=request.user.id)
            user.set_password(new_password)
            user.save()
            update_session_auth_hash(request,user)
            messages.success(request, 'Password changed successfully.')
            return redirect('index') 
        else:
            messages.error(request, 'New password and confirm password do not match.')
            return render(request, 'dashboard/admin-reset-password.html')  

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class AdminLogoutView(View):
    def get(self, request):
            logout(request)
            messages.success(request, 'Logout successfully.')
            return redirect('admin_login')    
    



@method_decorator(login_required(login_url='/dashboard/admin-login'), name='dispatch')
class AudiologistList(View):
    def get(self, request):
        audiologist_list = CustomUser.objects.filter(is_audiologist=True, is_superuser=False).order_by('id')
        audiologistdata = Audiologist.objects.filter(user__in=audiologist_list).select_related('user')
        # print(audiologistdata,'audiologistdata')
        context = {
            'audiologist_list': audiologist_list,
            'audiologistdata': audiologistdata,
            'active11': 'active'
        }
        return render(request, 'Audiologist/List-audioloist.html', context)

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch') 
class AddAudiologistList(View):
    def get(self,request):
        if request.user.is_authenticated:
            audiologistdata = CustomUser.objects.filter(is_audiologist=True, user_type="Audiologist")
            is_superuser = request.user.is_superuser
            if is_superuser:
                context = {
                    'is_superuser': is_superuser
                }
            return render(request, 'Audiologist/Add-audioloist.html', 
                          {'audiologistdata': audiologistdata,'active11': 'active',**context})    
          
        return redirect('admin_login')
    
    def post(self, request):
        
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        profile_pic = request.FILES.get('profile_pic')
        qualifications = request.POST.get('qualifications')
        specialization = request.POST.get('specialization')
        experience_years = request.POST.get('experience_years')
        clinic_address = request.POST.get('clinic_address')
        available_days = request.POST.get('available_days')
        available_time = request.POST.get('available_time')
        license_number = request.POST.get('license_number')
        password = request.POST.get('password')
        if CustomUser.objects.filter(email=email).exists():
            admin_message = f"A user email address '{email}' already exists. Please use another email id to create an account."
            messages.error(request, admin_message)
            return redirect('audiologist_list')
        elif CustomUser.objects.filter(phone_number=phone_number).exists():
            messages.error(request, f'Phone number already exists {phone_number}')
            return redirect('audiologist_list')
        user = CustomUser.objects.create(
                first_name=first_name,
                last_name =last_name,
                email = email,
                phone_number = phone_number,
                profile_pic = profile_pic,
                
                
                user_type="Audiologist",
            )
        user.is_audiologist = True
        user.set_password(password)  # 🔒 this hashes the password
        user.is_active = True
        user.save()

      
        


        Audiologist.objects.create(
                user=user,
                qualifications = qualifications,
                specialization = specialization,
                experience_years = experience_years,
                clinic_address = clinic_address,
                available_days = available_days,
                available_time = available_time,
                license_number=license_number,
            )

       
        # Save Audiologist menu preferences
        selected_permissions = request.POST.getlist('permissions_checkbox')
        audiologist_menu = Audiologistmenu()
        audiologist_menu.user = user
        audiologist_menu.Dashboard = 'Dashboard' in selected_permissions and '1' or '0'
        audiologist_menu.manage_audiologist = 'manage_audiologist' in selected_permissions and '1' or '0'
        audiologist_menu.Manage_Patients = 'Manage_Patients' in selected_permissions and '1' or '0'
        audiologist_menu.Manage_Appointments = 'Manage_Appointments' in selected_permissions and '1' or '0'
        audiologist_menu.Hearing_Tests = 'Hearing_Tests' in selected_permissions and '1' or '0'
        audiologist_menu.Suppliers = 'Suppliers' in selected_permissions and '1' or '0'
        audiologist_menu.Hearing_Aids_Catalog ='Hearing_Aids_Catalog' in selected_permissions and '1' or '0'
        audiologist_menu.Fit_Configure = 'Fit_Configure' in selected_permissions and '1' or '0'
        audiologist_menu.Real_Time_Simulation = 'Real_Time_Simulation' in selected_permissions and '1' or '0'
        audiologist_menu.Follow_Up_Reminders  = 'Follow_Up_Reminders' in selected_permissions and '1' or '0'
        audiologist_menu.Manage_Performance ='Manage_Performance' in selected_permissions and '1' or '0'
        audiologist_menu.Logout ='Logout' in selected_permissions and '1' or '0'
        audiologist_menu.save()
        return redirect('audiologist_list')
     
   

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class EditAudiologistList(View):
    def get(self,request,id):
        audiologistdata = Audiologist.objects.get(id=id)
        audiouser = audiologistdata.user 
        audiologist_menu = Audiologistmenu.objects.get(user=audiouser.id) 
        print(audiologist_menu,'audiologist_menu')
        
        return render(request,'Audiologist/Edit-audioloist.html',
                            {'audiologistdata':audiologistdata,'audiologist_menu':audiologist_menu,'audiouser': audiouser, 
                             'active11': 'active'})
   
        
    def post(self,request,id):
        audiologistdata = Audiologist.objects.get(id=id)  
        audiouser = audiologistdata.user 
        print(audiouser)
        audiologist_menu = Audiologistmenu.objects.get(user=audiouser.id) 
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        profile_pic = request.FILES.get('profile_pic')
        print("Profile pic path:", audiouser.profile_pic.url if audiouser.profile_pic else "No pic")
        qualifications = request.POST.get('qualifications')
        specialization = request.POST.get('specialization')
        experience_years = request.POST.get('experience_years')
        clinic_address = request.POST.get('clinic_address')
        available_days = request.POST.get('available_days')
        available_time = request.POST.get('available_time')
        license_number = request.POST.get('license_number')
        password = request.POST.get('password')
        selected_permissions = request.POST.getlist('permissions_checkbox')
        
          # Hash and save the password
        try:
            audiouser.first_name = first_name
            audiouser.last_name = last_name
            audiouser.email = email
            audiouser.phone_number = phone_number
            if profile_pic:
                audiouser.profile_pic = profile_pic
            if password:
                audiouser.password = make_password(password)    
            audiouser.save()
            audiologistdata.qualifications=qualifications
            audiologistdata.specialization=specialization
            audiologistdata.experience_years=experience_years
            audiologistdata.user = audiouser
            audiologistdata.clinic_address=clinic_address
            audiologistdata.available_days=available_days
            audiologistdata.available_time=available_time
            audiologistdata.license_number=license_number
            audiologistdata.save()
            # Update staff_menu
       

            audiologist_menu = Audiologistmenu.objects.get(user=audiouser.id)
            print(audiologist_menu,'audiologist_menu')
            audiologist_menu.Dashboard = 'Dashboard' in selected_permissions and '1' or '0'
            audiologist_menu.manage_audiologist = 'manage_audiologist' in selected_permissions and '1' or '0'
            audiologist_menu.Manage_Patients = 'Manage_Patients' in selected_permissions and '1' or '0'
            audiologist_menu.Manage_Appointments = 'Manage_Appointments' in selected_permissions and '1' or '0'
            
            audiologist_menu.Hearing_Tests = 'Hearing_Tests' in selected_permissions and '1' or '0'
            audiologist_menu.Suppliers = 'Hearing_Aids_Catalog' in selected_permissions and '1' or '0'
            audiologist_menu.Hearing_Aids_Catalog = 'payments' in selected_permissions and '1' or '0'
            audiologist_menu.Fit_Configure = 'Fit_Configure' in selected_permissions and '1' or '0'
            audiologist_menu.Real_Time_Simulation = 'Real_Time_Simulation' in selected_permissions and '1' or '0'
            audiologist_menu.Follow_Up_Reminders  = 'Follow_Up_Reminders' in selected_permissions and '1' or '0'
        
            audiologist_menu.Manage_Performance ='Manage_Performance' in selected_permissions and '1' or '0'
            audiologist_menu.Logout ='Logout' in selected_permissions and '1' or '0'
            audiologist_menu.save()
            messages.success(request, 'Audiologist profile updated successfully!')
            return redirect('audiologist_list')  
        except Exception as e:
            messages.error(request, f"Error updating Audiologist: {str(e)}")
            return redirect('edit_audiologist', id=id)     
         
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')       
class DeleteAudiologistList(View):
    def get(self,request,id):
        audiologistdata = Audiologist.objects.get(id=id)
        audiologistdata.delete()    
        messages.success(request, 'Audiologist Deleted successfully!')
        return redirect('audiologist_list') 
    
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class DelailsAudiologistList(View):
    def get(self,request,id):
        audiologistdata = Audiologist.objects.get(id=id)
        audiouser = audiologistdata.user 
        audiologist_menu = Audiologistmenu.objects.get(user=audiouser.id) 
        return render(request,'Audiologist/Deails-audioloist.html',{'audiologistdata':audiologistdata,'audiologist_menu':audiologist_menu,'audiouser': audiouser, 
                            'active11': 'active'})
    
    def post(self,request,id):
        audiologistdata = Audiologist.objects.get(id=id)  
        audiouser = audiologistdata.user 
        audiologist_menu = Audiologistmenu.objects.get(user=audiouser.id) 
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        profile_pic = request.FILES.get('profile_pic')
        print("Profile pic path:", audiouser.profile_pic.url if audiouser.profile_pic else "No pic")
        qualifications = request.POST.get('qualifications')
        specialization = request.POST.get('specialization')
        experience_years = request.POST.get('experience_years')
        clinic_address = request.POST.get('clinic_address')
        available_days = request.POST.get('available_days')
        available_time = request.POST.get('available_time')
        license_number = request.POST.get('license_number')
        password = request.POST.get('password')
        selected_permissions = request.POST.getlist('permissions_checkbox')
        
          # Hash and save the password
        try:
            audiouser.first_name = first_name
            audiouser.last_name = last_name
            audiouser.email = email
            audiouser.phone_number = phone_number
            if profile_pic:
                audiouser.profile_pic = profile_pic
            if password:
                audiouser.password = make_password(password)    
            audiouser.save()
            audiologistdata.qualifications=qualifications
            audiologistdata.specialization=specialization
            audiologistdata.experience_years=experience_years
            audiologistdata.user = audiouser
            audiologistdata.clinic_address=clinic_address
            audiologistdata.available_days=available_days
            audiologistdata.available_time=available_time
            audiologistdata.license_number=license_number
            audiologistdata.save()
            # Update staff_menu
           
            audiologist_menu = Audiologistmenu.objects.get(user=audiouser.id)
            audiologist_menu.Dashboard = 'Dashboard' in selected_permissions and '1' or '0'
            audiologist_menu.manage_audiologist = 'manage_audiologist' in selected_permissions and '1' or '0'
            audiologist_menu.Manage_Patients = 'Manage_Patients' in selected_permissions and '1' or '0'
            audiologist_menu.Manage_Appointments = 'Manage_Appointments' in selected_permissions and '1' or '0'
            
            audiologist_menu.Hearing_Tests = 'Hearing_Tests' in selected_permissions and '1' or '0'
            audiologist_menu.Suppliers = 'Hearing_Aids_Catalog' in selected_permissions and '1' or '0'
            audiologist_menu.Hearing_Aids_Catalog = 'payments' in selected_permissions and '1' or '0'
            audiologist_menu.Fit_Configure = 'Fit_Configure' in selected_permissions and '1' or '0'
            audiologist_menu.Real_Time_Simulation = 'Real_Time_Simulation' in selected_permissions and '1' or '0'
            audiologist_menu.Follow_Up_Reminders  = 'Follow_Up_Reminders' in selected_permissions and '1' or '0'
        
            audiologist_menu.Manage_Performance ='Manage_Performance' in selected_permissions and '1' or '0'
            audiologist_menu.Logout ='Logout' in selected_permissions and '1' or '0'
            audiologist_menu.save()
            return redirect('audiologist_list')  
        except Exception as e:
            messages.error(request, f"Error updating Audiologist: {str(e)}")
            return redirect('details_audiologistdata', id=id)   
        
      
                 
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class PatientList(View):
    def get(self,request):
        Patientdata = Patient.objects.all()
        return render(request,'PatientList/Patient-details.html',{'Patientdata':Patientdata,'active2':'active'})

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')    
class AddPatient(View):
    def get(self, request):
        patientdata = CustomUser.objects.filter(is_patient=True, user_type="Patient")
        return render(request, 'PatientList/Add-patient.html', {'patientdata': patientdata,'active2':'active'})

    def post(self, request):
        email = request.POST.get('email', '').strip()
        phone_number = request.POST.get('phone_number', '').strip()
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        dob = request.POST.get('date_of_birth', '').strip()
        gender = request.POST.get('gender', '').strip()
        address = request.POST.get('address', '').strip()
        city = request.POST.get('city', '').strip()
        state = request.POST.get('state', '').strip()
        country = request.POST.get('country', '').strip()
        patient_genid = self.generate_patient_genid()

        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists!')
            return redirect('add_patient')

        if CustomUser.objects.filter(phone_number=phone_number).exists():
            messages.error(request, 'Phone number already exists!')
            return redirect('add_patient')

        try:
            user = CustomUser.objects.create(
                email=email,
                phone_number=phone_number,
                user_type="Patient",
                is_patient=True
            )

            Patient.objects.create(
                user=user,
                first_name=first_name,
                last_name=last_name,
                date_of_birth=dob,
                gender=gender,
                address=address,
                city=city,
                state=state,
                country=country,
                patient_genid=patient_genid
            )

            messages.success(request, 'Patient added successfully!')
            return redirect('patient_list')

        except Exception as e:
            messages.error(request, f'An error occurred: {str(e)}')
            return redirect('add_patient')
    def generate_patient_genid(self):
        prefix = "PAT"
        while True:
            random_str = ''.join(random.choices(string.digits, k=11))
            patient_genid = f"{prefix}{random_str}"
            if not Patient.objects.filter(patient_genid=patient_genid).exists():
                return patient_genid


        
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class EditPatient(View):
    def get(self,request,id):
        Patientdata = Patient.objects.get(id=id) 
        users = Patientdata.user
        print(users,'hh88') 
        return render(request,'PatientList/edit-patient.html',{'Patientdata':Patientdata,
                                                               'users': users, 'active2':'active'})
    
        
    def post(self, request, id):
        Patientdata = Patient.objects.get(id=id)  
        users = Patientdata.user 

        # Normalize and strip all incoming data
        First_name = request.POST.get('first_name', '').strip()
        Last_name = request.POST.get('last_name', '').strip()
        DOB = request.POST.get('date_of_birth', '').strip()
        user_email = request.POST.get('user_email')
        print(user_email)
        user_phone = request.POST.get('user_phone')
        print(user_phone)
        Address = request.POST.get('address', '').strip()
        gender = request.POST.get('gender', '').strip()
        city = request.POST.get('city', '').strip()
        state = request.POST.get('state', '').strip()
        country = request.POST.get('country', '').strip()

        # Uniqueness checks
        if CustomUser.objects.filter(email=user_email).exclude(id=users.id).exists():
            messages.error(request, 'Email already exists!')
            return redirect('edit_patient', id=id)

       

        try:
            # Update CustomUser
            users.email = user_email
            users.phone_number = user_phone
            users.save()

            # Update Patient data
            Patientdata.first_name = First_name
            Patientdata.last_name = Last_name
            Patientdata.date_of_birth = DOB
            Patientdata.address = Address
            Patientdata.gender = gender
            Patientdata.city = city
            Patientdata.state = state
            Patientdata.country = country
            Patientdata.save()

            messages.success(request, 'Patient profile updated successfully!')
            return redirect('patient_list')

        except Exception as e:
            messages.error(request, f"Error updating Patient: {str(e)}")
            return redirect('edit_patient', id=id)

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')       
class DeletePatient(View):
    def get(self,request,id):
        Patientdata = Patient.objects.get(id=id)
        Patientdata.delete()    
        messages.success(request, 'Patient Deleted successfully!')
        return redirect('patient_list') 

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class PatientDetailCombinedView(View):
    def get(self, request, id):
        patient = Patient.objects.get(id=id)
        tests = HearingTest.objects.filter(patient=patient).order_by('-test_date')
        hearing_tests = HearingTest.objects.filter(patient=patient).order_by('-test_date').first()
       
        
        
        context = {
            'Patientdata': patient,
            'active2': 'active',
            'tests': tests,  # history 
            'hearing_tests':hearing_tests
            
        }
        return render(request, 'PatientList/details-patient.html', context)

    def post(self, request, id):
        patient = Patient.objects.get(id=id)
        
        # Get form data
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        dob = request.POST.get('date_of_birth')
        user_email = request.POST.get('user_email')
        user_phone = request.POST.get('user_phone')
        address = request.POST.get('address')

        try:
            user = CustomUser.objects.get(email=user_email, phone_number=user_phone)
        except CustomUser.DoesNotExist:
            messages.error(request, 'User with the provided email and phone does not exist.')
            return redirect('edit_patient', id=id)

        # Update patient
        patient.first_name = first_name
        patient.last_name = last_name
        patient.date_of_birth = dob
        patient.user = user
        patient.address = address
        patient.save()

        messages.success(request, 'Patient data edited successfully!')
        return redirect('patient_list')
    
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')    
class PatientExportView(View):
    def get(self, request):
        patients = Patient.objects.all().order_by('-user')
        test_reports = HearingTest.objects.select_related('patient')
        fit_configs = FittingConfiguration.objects.select_related('patient')
        reminders = FollowUpReminder.objects.select_related('patient')
        performances = HearingAidPerformanceLog.objects.select_related('patient')
        
        patient_reports = {}
        for report in test_reports:
            patient_reports.setdefault(report.patient.id, []).append(report)

        
        patient_fittings = {}
        for fit in fit_configs:
            patient_fittings.setdefault(fit.patient.id, []).append(fit)

        patient_reminders = {}
        for reminder in reminders:
            patient_reminders.setdefault(reminder.patient.id, []).append(reminder)

        patient_performances = {}
        for performance in performances:
            patient_performances.setdefault(performance.patient.id, []).append(performance)    
    
        context = {
            'patients': patients,
            'patient_reports': patient_reports,
            'patient_fittings': patient_fittings,
            'patient_reminders':patient_reminders,
            'patient_performances':patient_performances,
        }

        template_path = 'PatientList/patient_pdf_template.html'
        template = get_template(template_path)
        html = template.render(context)

        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="PatientExport.pdf"'

        pisa_status = pisa.CreatePDF(html, dest=response)

        if pisa_status.err:
            return HttpResponse(f'Error generating PDF: <pre>{html}</pre>')
        return response

def is_hearing_aid_compatible(patient: Patient, hearing_aid: HearingAidModel) -> bool:
    """
    Check if a hearing aid's gain range supports the patient's latest hearing test gain range.
    """
    hearing_test = HearingTest.objects.filter(patient=patient).order_by('-test_date').first()
    if not hearing_test:
        return False
    if (
        hearing_test.min_gain is not None and hearing_test.max_gain is not None and
        hearing_aid.min_gain is not None and hearing_aid.max_gain is not None
    ):
        return (
            hearing_aid.min_gain <= hearing_test.min_gain and #Comparing min_gain: 10 <= 12 --> True
            hearing_aid.max_gain >= hearing_test.max_gain#Comparing min_gain: 13 >= 10 --> True
        )
    return False

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class CompatibleHearingAidsView(View):
    def get(self, request, patient_id):
        try:
            patient = Patient.objects.get(id=patient_id)  
        except Patient.DoesNotExist:
            messages.error(request,"Patient not found")
            return redirect('patient_list')

        hearing_aids = HearingAidModel.objects.all()

        compatible_aids = [
            aid for aid in hearing_aids if is_hearing_aid_compatible(patient, aid)
        ]

        return render(request, 'PatientList/compatible_aids.html', {
            'patient': patient,
            'compatible_aids': compatible_aids,
        })    

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class HearingTestReportView(View):

    @staticmethod
    def render_to_pdf(template_src, context_dict={}):
        template = get_template(template_src)
        html = template.render(context_dict)
        response = HttpResponse(content_type='application/pdf')
        pisa_status = pisa.CreatePDF(html, dest=response)
        if pisa_status.err:
            return HttpResponse('PDF generation error <pre>' + html + '</pre>')
        return response

    def create_audiogram_chart(self, left_threshold, left_frequency, right_threshold, right_frequency):
        fig, ax = plt.subplots()

        # Plotting the audiogram data
        ax.plot(left_frequency, left_threshold, 'bo-', label='Left Ear', markersize=5)
        ax.plot(right_frequency, right_threshold, 'ro-', label='Right Ear', markersize=5)

        # Set labels and title
        ax.set_xlabel('Frequency (Hz)')
        ax.set_ylabel('Threshold (dB)')
        ax.set_title('Audiogram Chart')
        ax.legend()

        # Save the plot to a BytesIO object
        img_stream = io.BytesIO()  # BytesIO used to handle binary data in memory as a file-like object.
        plt.savefig(img_stream, format='png')
        img_stream.seek(0)

        # Convert the image data to base64
        img_base64 = base64.b64encode(img_stream.getvalue()).decode('utf-8')
        img_url = f'data:image/png;base64,{img_base64}'
        return img_url

    def get(self, request, patient_id):
        patient = Patient.objects.get(id=patient_id)
        test = HearingTest.objects.filter(patient=patient).select_related('audiologist').order_by('-updated_at').first()
        
        if not test:
            messages.error(request,"No hearing test records found for this patient.")
            return redirect('patient_list')

        # Generate the audiogram chart
        left_threshold = [test.left_ear_threshold]  
        left_frequency = [test.left_ear_frequency]  
        right_threshold = [test.right_ear_threshold]  
        right_frequency = [test.right_ear_frequency]  
        
        audiogram_chart = self.create_audiogram_chart(left_threshold, left_frequency, right_threshold, right_frequency)

        context = {
            'patient': patient,
            'hearing_tests': [test],
            'audiogram_chart': audiogram_chart,
        }

        return self.render_to_pdf('PatientList/report_template.html', context)
    
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class FittingReportPDFView(View):
    def get(self, request, patient_id):
        
        patient = Patient.objects.get(id=patient_id)
        fittings = (
            FittingConfiguration.objects
            .filter(patient=patient)
            .select_related('hearing_aid', 'audiologist')
            .prefetch_related('simulations', 'reports')
        )
        print(fittings,'fittings')
        if not fittings:
            messages.error(request,"No fittings records found for this patient.")
            return redirect('patient_list')

        context = {
            'patient': patient,
            'fittings': fittings,
            'now': timezone.now()
        }

        template = get_template('PatientList/fitting_report.html')
        html = template.render(context)

        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{patient.first_name}_fitting_report.pdf"'

        pisa_status = pisa.CreatePDF(html, dest=response)

        if pisa_status.err:
            return HttpResponse(f'PDF generation error: <pre>{html}</pre>')
        return response
   
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class AppointmentList(View):
    def get(self,request):
        appointmentdata = Appointment.objects.all()
        return render(request,'Manage-Appoinment/Appointment-list.html',{'appointmentdata':appointmentdata,'active3':'active'})


@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class AddAppointment(View):
    def get(self, request):
        patients = Patient.objects.all()
        audiologists = Audiologist.objects.all()
        context = {
            'patients': patients,
            'audiologists': audiologists,
            'active3': 'active'
        }
        return render(request, 'Manage-Appoinment/Add-Appointment.html', context)
    
    def post(self, request):
        try:
            patient_id = request.POST.get('patient')
            audiologist_id = request.POST.get('audiologist')
            appointment_date = request.POST.get('appointment_date')
            start_time = request.POST.get('start_time')
            end_time = request.POST.get('end_time')
            duration = request.POST.get('duration')
            appointment_type = request.POST.get('type')
            notes = request.POST.get('notes')
            symptoms = request.POST.get('symptoms')
            appointment_no = self.generate_appointment_no()

            patient = Patient.objects.get(id=patient_id)
            audiologist = Audiologist.objects.get(id=audiologist_id) if audiologist_id else None

            appointment = Appointment(
                patient=patient,
                audiologist=audiologist,
                appointment_date=appointment_date,
                start_time=start_time,
                end_time=end_time,
                duration=duration,
                notes=notes,
                type=appointment_type,
                symptoms=symptoms,appointment_no=appointment_no
            )
            appointment.save()

            messages.success(request, 'Appointment added successfully!')
            return redirect('appointment_list')

        except Patient.DoesNotExist:
            messages.error(request, 'Patient not found')
        except Audiologist.DoesNotExist:
            messages.error(request, 'Audiologist not found')
        except Exception as e:
            messages.error(request, f'Error creating appointment: {str(e)}')

        return redirect('add_appointment')
    def generate_appointment_no(self):
        prefix = "APT"
        while True:
            random_str = ''.join(random.choices(string.digits, k=11))
            appointment_no = f"{prefix}{random_str}"
            if not Appointment.objects.filter(appointment_no=appointment_no).exists():
                return appointment_no



class EditAppointment(View):
    def get(self,request,id):
        appointdata = Appointment.objects.get(id=id)  
        patients = Patient.objects.all()
        return render(request,'Manage-Appoinment/Edit-Appointment.html',{'appointdata':appointdata,'patients':patients,'active3':'active'})
    
    def post(self,request,id):
        appointdata = Appointment.objects.get(id=id)
        patient_id = request.POST.get('patient')
        patient = Patient.objects.get(id=patient_id)
       
        Appointment_date = request.POST.get('appointment_date')
        Reason = request.POST.get('reason')
        Status = request.POST.get('status')
        Notes = request.POST.get('notes')
        appointdata.patient=patient
        appointdata.appointment_date=Appointment_date
        appointdata.reason=Reason
        appointdata.status=Status
        appointdata.notes=Notes
        appointdata.save()
        messages.success(request, 'Appointment updated successfully!')
        return redirect('appointment_list')

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')    
class DeleteAppointment(View):
    def get(self,request,id):
        appointdata = Appointment.objects.get(id=id)
        appointdata.delete()
        messages.success(request,'Delete appointment successfully')
        return redirect('appointment_list')

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')    
class DetailsAppointment(View):
    def get(self,request,id):
        appointdata = Appointment.objects.get(id=id)  
        patients = Patient.objects.all()
        return render(request,'Manage-Appoinment/details-appointment.html',{'appointdata':appointdata,'patients':patients,'active3':'active'})
    
    def post(self,request,id):
        appointdata = Appointment.objects.get(id=id)
        patient_id = request.POST.get('patient')
        patient = Patient.objects.get(id=patient_id)
       
        Appointment_date = request.POST.get('appointment_date')
        Reason = request.POST.get('reason')
        Status = request.POST.get('status')
        Notes = request.POST.get('notes')
        appointdata.patient=patient
        appointdata.appointment_date=Appointment_date
        appointdata.reason=Reason
        appointdata.status=Status
        appointdata.notes=Notes
        appointdata.save()
        messages.success(request, 'Appointment Edit data successfully!')
        return redirect('appointment_list')  
    
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class HearingTestList(View):
    def get(self,request):
        hearingtestdata = HearingTest.objects.all()
        return render(request,'HearingTest/Hearing-test-list.html',{'hearingtestdata':hearingtestdata,'active4':'active'})



@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class AddHearingTest(View):
    def get(self, request):
        patients = Patient.objects.all()
        audiologists = CustomUser.objects.filter(is_superuser=True)
        return render(request, 'HearingTest/Add-hearing-test-list.html', {
            'patients': patients,
            'audiologists': audiologists,
            'active4': 'active'
        })

    def post(self, request):
        try:
            patient_id = request.POST.get('patient')
            audiologist_id = request.POST.get('audiologist')
            left_ear_threshold = int(request.POST.get('left_ear_threshold', 0))
            right_ear_threshold = int(request.POST.get('right_ear_threshold', 0))
            left_ear_frequency = int(request.POST.get('left_ear_frequency', 0))
            right_ear_frequency = int(request.POST.get('right_ear_frequency', 0))
            test_notes = request.POST.get('test_notes', '')
            min_gain = request.POST.get('min_gain') or 0
            max_gain = request.POST.get('max_gain') or 0

            
            try:
                patient = Patient.objects.get(id=patient_id)
            except Patient.DoesNotExist:
                messages.error(request, 'Patient does not exist.')
                return redirect('add_hearingTest')

            audiologist = None
            if audiologist_id:
                try:
                    audiologist = CustomUser.objects.get(id=audiologist_id)
                except CustomUser.DoesNotExist:
                    messages.warning(request, 'Audiologist not found. Proceeding without assigning.')

            
            avg_threshold = (left_ear_threshold + right_ear_threshold) / 2
            if avg_threshold <= 25:
                hearing_loss_range = 'Mild'
            elif avg_threshold <= 50:
                hearing_loss_range = 'Moderate'
            elif avg_threshold <= 75:
                hearing_loss_range = 'Severe'
            else:
                hearing_loss_range = 'Profound'

            # Generate audiogram chart 
            fig, ax = plt.subplots(figsize=(6, 4))
            ax.plot([left_ear_frequency, right_ear_frequency], [left_ear_threshold, right_ear_threshold], marker='o')
            ax.set_title('Audiogram Chart')
            ax.set_xlabel('Frequency (Hz)')
            ax.set_ylabel('Threshold (dB HL)')
            ax.invert_yaxis()

            buf = BytesIO()
            fig.savefig(buf, format='png')
            buf.seek(0)
            audiogram_chart_file = ContentFile(buf.read())
            buf.close()

           
            hearing_test = HearingTest(
                patient=patient,
                audiologist=audiologist,
                left_ear_threshold=left_ear_threshold,
                right_ear_threshold=right_ear_threshold,
                left_ear_frequency=left_ear_frequency,
                right_ear_frequency=right_ear_frequency,
                test_notes=test_notes,
                min_gain=min_gain,
                max_gain=max_gain,
                hearing_loss_range=hearing_loss_range,
            )
            filename = f"audiogram_{uuid.uuid4().hex}.png"
            hearing_test.audiogram_chart.save(filename, audiogram_chart_file)
            hearing_test.save()

            messages.success(request, 'Hearing test added successfully!')
            return redirect('hearingtest_list')

        except Exception as e:
            messages.error(request, f"An error occurred: {str(e)}")
            return redirect('add_hearingTest')

           
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')   
class EditHearingTest(View):
    def get(self, request, id):
        try:
            hearing_test = HearingTest.objects.get(id=id)
            audiologists = CustomUser.objects.filter(is_superuser=True)
            patients = Patient.objects.all()
            hearing_loss_choices = HearingTest._meta.get_field('hearing_loss_range').choices

            # Handling the thresholds to ensure they are correctly formatted
            left_ear_data = (
                [int(x) for x in hearing_test.left_ear_threshold.split(',')]
                if isinstance(hearing_test.left_ear_threshold, str)
                else [hearing_test.left_ear_threshold] if hearing_test.left_ear_threshold is not None else []
            )

            right_ear_data = (
                [int(x) for x in hearing_test.right_ear_threshold.split(',')]
                if isinstance(hearing_test.right_ear_threshold, str)
                else [hearing_test.right_ear_threshold] if hearing_test.right_ear_threshold is not None else []
            )

            return render(request, 'HearingTest/Edit-hearing-test-list.html', {
                'hearing_test': hearing_test,
                'audiologists': audiologists,
                'patients': patients,
                'left_ear_data': left_ear_data,
                'right_ear_data': right_ear_data,
                'hearing_loss_choices': hearing_loss_choices,
                'active4': 'active'
            })
        except HearingTest.DoesNotExist:
            messages.error(request, 'Hearing test not found!')
            return redirect('hearingtest_list')

    def post(self, request, id):
        try:
            hearing_test = HearingTest.objects.get(id=id)

            # Retrieve Audiologist and Patient IDs
            audiologist_id = request.POST.get('audiologist', None)
            patient_id = request.POST['patient']

            hearing_test.audiologist = CustomUser.objects.get(id=audiologist_id) if audiologist_id else None
            hearing_test.patient = Patient.objects.get(id=patient_id) if patient_id else None

            # Threshold and Frequency values
            try:
                left_ear_threshold = int(request.POST['left_ear_threshold'])
                right_ear_threshold = int(request.POST['right_ear_threshold'])
                left_ear_frequency = int(request.POST['left_ear_frequency'])
                right_ear_frequency = int(request.POST['right_ear_frequency'])
                
            except ValueError:
                messages.error(request, 'Invalid threshold or frequency value!')
                return self.get(request, id)

            # Update threshold and frequency values
            hearing_test.left_ear_threshold = left_ear_threshold
            hearing_test.right_ear_threshold = right_ear_threshold
            hearing_test.left_ear_frequency = left_ear_frequency
            hearing_test.right_ear_frequency = right_ear_frequency

            # Notes
            hearing_test.min_gain = request.POST.get('min_gain')
            hearing_test.max_gain = request.POST.get('max_gain', '')
            hearing_test.test_notes = request.POST.get('test_notes', '')

            
            

            # Recalculate hearing loss range
            avg_threshold = (left_ear_threshold + right_ear_threshold) / 2
            if avg_threshold <= 25:
                hearing_test.hearing_loss_range = 'Mild'
            elif avg_threshold <= 50:
                hearing_test.hearing_loss_range = 'Moderate'
            elif avg_threshold <= 75:
                hearing_test.hearing_loss_range = 'Severe'
            else:
                hearing_test.hearing_loss_range = 'Profound'

            # Generate Audiogram Chart
            fig, ax = plt.subplots(figsize=(6, 4))
            ax.plot(
                [left_ear_frequency, right_ear_frequency],
                [left_ear_threshold, right_ear_threshold],
                marker='o'
            )
            ax.set_title('Audiogram Chart')
            ax.set_xlabel('Frequency (Hz)')
            ax.set_ylabel('Threshold (dB HL)')
            ax.invert_yaxis()

            buf = BytesIO()
            fig.savefig(buf, format='png')
            buf.seek(0)
            audiogram_chart_file = ContentFile(buf.read())

            filename = f"audiogram_{uuid.uuid4().hex}.png"
            hearing_test.audiogram_chart.save(filename, audiogram_chart_file, save=False)

            # Save the updated hearing test
            hearing_test.save()

            messages.success(request, 'Hearing test updated successfully!')
            return redirect('hearingtest_list')

        except HearingTest.DoesNotExist:
            messages.error(request, 'Hearing test not found!')
            return redirect('hearingtest_list')
        except CustomUser.DoesNotExist:
            messages.error(request, 'Selected audiologist not found!')
            return self.get(request, id)
        except Patient.DoesNotExist:
            messages.error(request, 'Selected patient not found!')
            return self.get(request, id)
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
            return self.get(request, id)

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')       
class DeleteHearingTest(View):
    def get(self,request,id):
        hearingdata = HearingTest.objects.get(id=id)
        hearingdata.delete()
        messages.success(request,'Delete Hearing test data successfully')
        return redirect('hearingtest_list')

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class DetailsHearingTest(View):
    def get(self, request, id):
        hearing_test = HearingTest.objects.get(id=id)
        audiologists = CustomUser.objects.filter(is_superuser=True)
        patients = Patient.objects.all()
        hearing_loss_choices = HearingTest._meta.get_field('hearing_loss_range').choices

        # Convert thresholds to list
        left_ear_data = (
            [int(x) for x in hearing_test.left_ear_threshold.split(',')]
            if isinstance(hearing_test.left_ear_threshold, str)
            else [hearing_test.left_ear_threshold] if hearing_test.left_ear_threshold is not None else []
        )

        right_ear_data = (
            [int(x) for x in hearing_test.right_ear_threshold.split(',')]
            if isinstance(hearing_test.right_ear_threshold, str)
            else [hearing_test.right_ear_threshold] if hearing_test.right_ear_threshold is not None else []
        )

        return render(request, 'HearingTest/Details-hearing-test.html', {
            'hearing_test': hearing_test,
            'audiologists': audiologists,
            'patients': patients,
            'left_ear_data': left_ear_data,
            'right_ear_data': right_ear_data,
            'hearing_loss_choices': hearing_loss_choices,
            'active4': 'active'
        })

    def post(self, request, id):
        hearing_test = HearingTest.objects.get(id=id)

        try:
            audiologist_id = request.POST.get('audiologist')
            patient_id = request.POST.get('patient')

            if audiologist_id:
                hearing_test.audiologist = CustomUser.objects.get(id=audiologist_id)
            if patient_id:
                hearing_test.patient = Patient.objects.get(id=patient_id)

            
            try:
                left_ear_threshold = int(request.POST['left_ear_threshold'])
                right_ear_threshold = int(request.POST['right_ear_threshold'])
                left_ear_frequency = int(request.POST['left_ear_frequency'])
                right_ear_frequency = int(request.POST['right_ear_frequency'])
            except ValueError:
                messages.error(request, 'Invalid threshold or frequency input!')
                return self.get(request, id)

            hearing_test.left_ear_threshold = left_ear_threshold
            hearing_test.right_ear_threshold = right_ear_threshold
            hearing_test.left_ear_frequency = left_ear_frequency
            hearing_test.right_ear_frequency = right_ear_frequency

          
            hearing_test.min_gain = request.POST.get('min_gain')
            hearing_test.max_gain = request.POST.get('max_gain', '')
            hearing_test.test_notes = request.POST.get('test_notes', '')

            
            features_json = request.POST.get('features', '').strip()
            try:
                hearing_test.features = json.loads(features_json) if features_json else []
            except json.JSONDecodeError:
                hearing_test.features = []

            # Hearing loss range
            avg_threshold = (left_ear_threshold + right_ear_threshold) / 2
            if avg_threshold <= 25:
                hearing_test.hearing_loss_range = 'Mild'
            elif avg_threshold <= 50:
                hearing_test.hearing_loss_range = 'Moderate'
            elif avg_threshold <= 75:
                hearing_test.hearing_loss_range = 'Severe'
            else:
                hearing_test.hearing_loss_range = 'Profound'

            # Audiogram chart
            fig, ax = plt.subplots(figsize=(6, 4))
            ax.plot(
                [left_ear_frequency, right_ear_frequency],
                [left_ear_threshold, right_ear_threshold],
                marker='o'
            )
            ax.set_title('Audiogram Chart')
            ax.set_xlabel('Frequency (Hz)')
            ax.set_ylabel('Threshold (dB HL)')
            ax.invert_yaxis()

            buf = BytesIO()
            fig.savefig(buf, format='png')
            buf.seek(0)
            chart_file = ContentFile(buf.read())
            filename = f"audiogram_{uuid.uuid4().hex}.png"
            hearing_test.audiogram_chart.save(filename, chart_file, save=False)

            hearing_test.save()
            messages.success(request, 'Hearing test updated successfully!')
            return redirect('hearingtest_list')

        except CustomUser.DoesNotExist:
            messages.error(request, 'Selected audiologist not found.')
        except Patient.DoesNotExist:
            messages.error(request, 'Selected patient not found.')
        except Exception as e:
            messages.error(request, f'Unexpected error: {str(e)}')

        return self.get(request, id)

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class SupplierList(View):
    def get(self,request):
        supplierdata = Supplier.objects.all()
        return render(request,'Suppliers/ListSupplier.html',{'supplierdata':supplierdata,'active5':'active'})
    
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')    
class AddSupplierList(View):
    def get(self,request):
        supplierdata = CustomUser.objects.filter(is_supplier=True, user_type="Supplier")
        return render(request,'Suppliers/AddSupplier.html',{'supplierdata':supplierdata,'active5':'active'}) 

    def post(self, request):
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        user = CustomUser.objects.create(
                email=email,
                phone_number=phone_number,
                user_type="Supplier",
                is_supplier =True,
        )
        user.save()
        
        fullname = request.POST.get('fullname')
        address = request.POST.get('address')

        try:
            Supplier.objects.create(
                user=user,
                fullname=fullname,
                address=address,
            )
            messages.success(request, f"Supplier '{fullname}' was added successfully.")
            return redirect('supplier_list')
    

        except Exception as e:
            messages.error(request, f"Failed to add supplier: {str(e)}")
            return redirect('add_supplier')    
    
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class EditSupplierList(View):
    def get(self, request, supplier_id):
        supplier = Supplier.objects.get(id=supplier_id)
        supplieruser = supplier.user
        print(supplieruser,'hhh')
        return render(request, 'Suppliers/EditSupplier.html', {
            'supplier': supplier,
            'supplieruser': supplieruser,'active5':'active'
        })

    def post(self, request, supplier_id):
        supplier = Supplier.objects.get(id=supplier_id)
        supplieruser = supplier.user
        fullname = request.POST.get('fullname')
        address = request.POST.get('address')
        user_email = request.POST.get('user_email')
        user_phone = request.POST.get('user_phone')

        try:
            
            supplieruser.email = user_email
            supplieruser.phone_number = user_phone
            supplieruser.save()
            supplier.fullname = fullname
            supplier.address = address
            supplier.save()

            messages.success(request, 'Supplier details have been updated successfully!')
            return redirect('supplier_list')

        except Exception as e:
            # Handle errors
            messages.error(request, f"An error occurred while updating the supplier: {str(e)}")
            return redirect('edit_supplier', supplier_id=supplier_id) 

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class DeleteSupplierList(View):
    def get(self,request,id):
        supplierdata = Supplier.objects.get(id=id)
        supplierdata.delete()
        messages.success(request,'Delete supplier  data successfully')
        return redirect('supplier_list')
   
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')   
class SupplierActiveInactive(View):
    def post(self,request,id):
        try:
            supplierdata = Supplier.objects.get(id=id)
            supplier = CustomUser.objects.get(id=supplierdata.user.id, user_type='Supplier')
            supplier.is_active = not supplier.is_active
            supplier.save()
            return redirect('supplier_list')
        
        except (Supplier.DoesNotExist, CustomUser.DoesNotExist):
            return redirect('supplier_list')    
    
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')               
class HearingAidList(View):
    def get(self,request):
        hearingAiddata = HearingAidModel.objects.all()
        type_filter = request.GET.get('style')
        brand_filter = request.GET.get('brand')
        price_filter = request.GET.get('price')
        if type_filter:
            hearingAiddata = hearingAiddata.filter(style=type_filter)

        if brand_filter:
            hearingAiddata = hearingAiddata.filter(brand__icontains=brand_filter)

        if price_filter:
            hearingAiddata = hearingAiddata.annotate(
                price_str=Cast('price', CharField())
            ).filter(price_str__startswith=price_filter)
        return render(request,'HearingAid/List-HearingAid.html',{'hearingAiddata':hearingAiddata,'active6':'active'})

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class AddHearingAidView(View):
    def get(self, request):
        supplierdata = Supplier.objects.all()
        return render(request, 'HearingAid/Add-HearingAid.html', {'supplierdata': supplierdata,'active6':'active'})

    def post(self, request):
        supplier_id = request.POST.get('supplier')
        name = request.POST.get('name')
        style = request.POST.get('style')
        price = request.POST.get('price')
        brand = request.POST.get('brand')
        min_gain = request.POST.get('min_gain')
        max_gain = request.POST.get('max_gain')
        description = request.POST.get('description')
        image = request.FILES.get('image')  

    

        try:
            supplier = Supplier.objects.get(id=supplier_id)
            HearingAidModel.objects.create(
                supplier=supplier,
                name=name,
                style=style,
                price=price,
                brand=brand,
                min_gain=min_gain,
                max_gain=max_gain,
                description=description,
                image=image
            )
            messages.success(request, 'Hearing aid model added successfully!')
            return redirect('hearing_aid_list')
        except Supplier.DoesNotExist:
            messages.error(request, 'Selected supplier does not exist.')
            return redirect('add_hearing_aid')

        except Exception as e:
            messages.error(request, f'An unexpected error occurred: {e}')
            return redirect('add_hearing_aid')

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')        
class EditHearingAidView(View):
    def get(self, request,id):
        aidmodeldata = HearingAidModel.objects.get(id=id)
        supplierdata = Supplier.objects.all()
        return render(request, 'HearingAid/Edit-HearingAid.html', {'aidmodeldata': aidmodeldata,'supplierdata':supplierdata,'active6':'active'})

    def post(self, request,id):
        aidmodeldata = HearingAidModel.objects.get(id=id)
        supplier_id = request.POST.get('supplier')
        supplier_instance = Supplier.objects.get(id=supplier_id)
        name = request.POST.get('name')
        style = request.POST.get('style')
        price = request.POST.get('price')
        brand = request.POST.get('brand')
        description = request.POST.get('description')
        min_gain = request.POST.get('min_gain')
        max_gain = request.POST.get('max_gain')
        image = request.FILES.get('image')  # Image upload
        if image:  # Update image only if a new one is uploaded 
            aidmodeldata.image = image

      
        aidmodeldata.supplier = supplier_instance
        aidmodeldata.name=name
        aidmodeldata.style=style
        aidmodeldata.price=price
        aidmodeldata.brand=brand
        aidmodeldata.min_gain=min_gain
        aidmodeldata.max_gain=max_gain
        aidmodeldata.description=description
        aidmodeldata.save()
        messages.success(request, 'Hearing aid model updated successfully!')
        return redirect('hearing_aid_list') 
    
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')    
class DeleteHearingAidView(View):
    def get(self,request,id):
        aidmodeldata = HearingAidModel.objects.get(id=id)
        aidmodeldata.delete()
        messages.success(request,'Delete Hearing aid model successfully')
        return redirect('hearing_aid_list') 

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class DetailsHearingAidView(View):
    def get(self, request,id):
        aidmodeldata = HearingAidModel.objects.get(id=id)
        supplierdata = Supplier.objects.all()
        return render(request, 'HearingAid/DetailsHearingAid.html', {'aidmodeldata': aidmodeldata,'supplierdata':supplierdata,'active6':'active'})

    def post(self, request,id):
        aidmodeldata = HearingAidModel.objects.get(id=id)
        supplier_id = request.POST.get('supplier')
        supplier_instance = Supplier.objects.get(id=supplier_id)
        name = request.POST.get('name')
        style = request.POST.get('style')
        price = request.POST.get('price')
        brand = request.POST.get('brand')
        description = request.POST.get('description')
        min_gain = request.POST.get('min_gain')
        max_gain = request.POST.get('max_gain')
        image = request.FILES.get('image')  # Image upload
        if image:  # Update image only if a new one is uploaded 
            aidmodeldata.image = image

      
        aidmodeldata.supplier = supplier_instance
        aidmodeldata.name=name
        aidmodeldata.style=style
        aidmodeldata.price=price
        aidmodeldata.brand=brand
        aidmodeldata.min_gain=min_gain
        aidmodeldata.max_gain=max_gain
        aidmodeldata.description=description
        aidmodeldata.save()
        messages.success(request, 'Hearing aid model updated successfully!')
        return redirect('hearing_aid_list')        

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class FittingConfigurationList(View):
    def get(self,request):
        fittingdata = FittingConfiguration.objects.all()
        return render(request,'FitAndConfigrations/fittinglist.html',{'fittingdata':fittingdata,'active7':'active'})

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class FittingConfigurationCreateView(View):
    def get(self, request):
        patients = Patient.objects.all()
        hearing_aids = HearingAidModel.objects.all()
        audiologists = CustomUser.objects.filter(is_superuser=True)

        context = {
            'patients': patients,
            'hearing_aids': hearing_aids,
            'audiologists': audiologists,
            'active7':'active'
        }
        return render(request, 'FitAndConfigrations/add_fitting_configuration.html', context)

    def post(self, request):
        try:
            patient_id = request.POST.get('patient')
            hearing_aid_id = request.POST.get('hearing_aid')
            audiologist_id = request.POST.get('audiologist')

            frequency = request.POST.get('frequency')  
            gain = request.POST.get('gain')
            notes = request.POST.get('notes', '')
            

            patient = Patient.objects.get(id=patient_id)
            hearing_aid = HearingAidModel.objects.get(id=hearing_aid_id) if hearing_aid_id else None
            audiologist = CustomUser.objects.get(id=audiologist_id) if audiologist_id else None

            FittingConfiguration.objects.create(
                patient=patient,
                hearing_aid=hearing_aid,
                audiologist=audiologist,
                frequency=frequency,
                gain=gain,
                notes=notes,
            )

            messages.success(request, "Fitting configuration saved successfully.")
            return redirect('fitting_configuration_list')
        except Exception as e:
            messages.error(request, f"Error saving configuration: {e}")
            return redirect('fitting_confi_add')


@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class FittingConfigurationupdateView(View):
    def get(self, request, id):
        fittingConfi = FittingConfiguration.objects.get(id=id)
        patients = Patient.objects.all()
        hearing_aids = HearingAidModel.objects.all()
        audiologists = CustomUser.objects.filter(is_superuser=True)
        context = {
            'fittingConfi': fittingConfi,
            'patients': patients,
            'hearing_aids': hearing_aids,
            'audiologists': audiologists,
            'active7':'active'
        }
        return render(request, 'FitAndConfigrations/edit-fitting-confugrations.html', context)

    def post(self, request, id):
        fittingConfi = FittingConfiguration.objects.get(id=id)
        patient_id = request.POST.get('patient')
        hearing_aid_id = request.POST.get('hearing_aid')
        audiologist_id = request.POST.get('audiologist')
        gain = request.POST.get('gain')
        frequency = request.POST.get('frequency')
        fittingConfi.patient = Patient.objects.get(id=patient_id)
        fittingConfi.hearing_aid = HearingAidModel.objects.get(id=hearing_aid_id)
        fittingConfi.audiologist = CustomUser.objects.get(id=audiologist_id)

        
        fittingConfi.gain = gain
        fittingConfi.frequency = frequency
        fittingConfi.notes = request.POST.get('notes', '')

        fittingConfi.save()
        messages.success(request, "Fitting configuration updated successfully.")
        return redirect('fitting_configuration_list')


@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')    
class FittingConfigurationDetails(View):
    def get(self, request, id):
        fittingConfi = FittingConfiguration.objects.get(id=id)
        patients = Patient.objects.all()
        hearing_aids = HearingAidModel.objects.all()
        audiologists = CustomUser.objects.filter(is_superuser=True)
        context = {
            'fittingConfi': fittingConfi,
            'patients': patients,
            'hearing_aids': hearing_aids,
            'audiologists': audiologists,
            
        }
        return render(request, 'FitAndConfigrations/details-fitting-confugrations.html', context)

    def post(self, request, id):
        fittingConfi = FittingConfiguration.objects.get(id=id)

        patient_id = request.POST.get('patient')
        hearing_aid_id = request.POST.get('hearing_aid')
        audiologist_id = request.POST.get('audiologist')
        gain = request.POST.get('gain')
        frequency = request.POST.get('frequency')
        fittingConfi.patient = Patient.objects.get(id=patient_id)
        fittingConfi.hearing_aid = HearingAidModel.objects.get(id=hearing_aid_id)
        fittingConfi.audiologist = CustomUser.objects.get(id=audiologist_id)

        
        fittingConfi.gain = gain
        fittingConfi.frequency = frequency
        fittingConfi.notes = request.POST.get('notes', '')

        fittingConfi.save()
        messages.success(request, "Fitting configuration updated successfully.")
        return redirect('fitting_configuration_list')

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')            
class FittingConfigurationDeleteView(View):
    def get(self, request,id):
        data = FittingConfiguration.objects.get(id=id)
        data.delete()
        messages.success(request, "Fitting configuration delete successfully.")
        return redirect('fitting_configuration_list')

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class RealTimeSimulationList(View):
    def get(self,request):
        simulationdata = RealTimeSimulation.objects.all()
        return render(request,'RealTimeSimulation/list-realtime.html',
                      {'simulationdata':simulationdata,'active8':'active'})

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')    
class AddRealTimeSimulation(View):
    def get(self,request):
        fitting_profile = FittingConfiguration.objects.all()
        return render(request,'RealTimeSimulation/add-realtime.html',{'fitting_profile':fitting_profile,'active8':'active'})   
  
    def post(self, request):
        fitting_id = request.POST.get('fitting_profile')
        environment = request.POST.get('environment')
        feedback = request.POST.get('feedback')

        fitting_instance = FittingConfiguration.objects.get(id=fitting_id)

        RealTimeSimulation.objects.create(
            fitting_profile=fitting_instance,
            environment=environment,
            feedback=feedback
        )
        messages.success(request, "Realtime simulation added successfully.")

        return redirect('realtime_simulation_list') 

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')    
class UpdateRealTimeSimulation(View):
    def get(self, request, id):
        simulation = RealTimeSimulation.objects.get(id=id)
        fitting_profile = FittingConfiguration.objects.all()  
        context = {
            'simulation': simulation,
            'fitting_profile': fitting_profile,
            'active8': 'active'
        }
        return render(request, 'RealTimeSimulation/edit-realtime.html', context)

    def post(self, request, id):
        simulation = RealTimeSimulation.objects.get(id=id)
        fitting_id = request.POST.get('fitting_profile')
        environment = request.POST.get('environment')
        feedback = request.POST.get('feedback')
        fitting_instance = FittingConfiguration.objects.get(id=fitting_id)
        simulation.fitting_profile = fitting_instance
        simulation.environment = environment
        simulation.feedback = feedback
        simulation.save()  

        messages.success(request, "RealTime simulation updated successfully.")
        return redirect('realtime_simulation_list')   


@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class DeleteRealTimeSimulation(View):
    def get(self,request,id):
        Simulation = RealTimeSimulation.objects.get(id=id)
        Simulation.delete()
        messages.success(request,'Delete realtime simulation data successfully')
        return redirect('realtime_simulation_list')      

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class FollowUpReminderList(View):
    def get(self,request):
        Reminderdata = FollowUpReminder.objects.all()
        return render(request,'FollowUpReminder/followup_list.html',
                      {'Reminderdata':Reminderdata,'active9':'active'}) 

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class AddFollowUpReminder(View):
    def get(self, request):
        patients = Patient.objects.all()
        audiologists = CustomUser.objects.filter(is_superuser=True)
        return render(request, 'FollowUpReminder/followup_add.html', {
            'patients': patients,
            'audiologists': audiologists,'active9':'active'}) 

    def post(self, request):
        patient_id = request.POST.get('patient')
        audiologist_id = request.POST.get('audiologist')
        scheduled_date = request.POST.get('scheduled_date')
        notes = request.POST.get('notes', '')
        reminder_type = request.POST.get('reminder_type')
        status = request.POST.get('status')


        if not patient_id or not scheduled_date:
            messages.error(request, "Patient and Scheduled Date are required.")
            return redirect('add_followup_reminder')
        patient = Patient.objects.get(id=patient_id)
        audiologist = CustomUser.objects.get(id=audiologist_id) if audiologist_id else None

        FollowUpReminder.objects.create(
            patient=patient,
            audiologist=audiologist,
            scheduled_date=scheduled_date,
            notes=notes,
            reminder_type=reminder_type,
            status=status,
            
        )
        messages.success(request, "Follow-up reminder added successfully.")
        return redirect('followup_reminder_list')  

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')    
class UpdateFollowUpReminder(View):
    def get(self, request, id):
        reminder = FollowUpReminder.objects.get(id=id)
        patients = Patient.objects.all()
        audiologists = CustomUser.objects.filter(is_superuser=True)
        return render(request, 'FollowUpReminder/followup_edit.html', {
            'patients': patients,
            'audiologists': audiologists,
            'active9': 'active',
            'reminder': reminder
        })

    def post(self, request, id):
        reminder = FollowUpReminder.objects.get(id=id)
        patient_id = request.POST.get('patient')
        audiologist_id = request.POST.get('audiologist')
        scheduled_date = request.POST.get('scheduled_date')
        notes = request.POST.get('notes', '')
        reminder_type = request.POST.get('reminder_type')
        status = request.POST.get('status')

        patient = Patient.objects.get(id=patient_id) 
        audiologist = None
        if audiologist_id:
            audiologist = CustomUser.objects.get(id=audiologist_id)

        reminder.patient = patient
        reminder.audiologist = audiologist
        reminder.scheduled_date = scheduled_date
        reminder.notes = notes
        reminder.reminder_type = reminder_type
        reminder.status = status
        reminder.save()

        messages.success(request, "Follow-up reminder updated successfully.")
        return redirect('followup_reminder_list')     

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class DeleteFollowUpReminder(View):
    def get(self, request, id):
        reminder = FollowUpReminder.objects.get(id=id)
        reminder.delete()  
        messages.success(request, "Follow-up reminder deleted successfully.")
        return redirect('followup_reminder_list')   
    

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class HearingAidPerformanceList(View):
    def get(self,request):
        Performancedata = HearingAidPerformanceLog.objects.all()
        return render(request,'Hearing-Performance/list-performance.html',
                      {'Performancedata':Performancedata,'active10':'active'})     
    

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')
class AddHearingAidPerformance(View):
    def get(self, request):
        patients = Patient.objects.all()
        hearingmodels = HearingAidModel.objects.all()
        audiologists = CustomUser.objects.filter(is_superuser=True)
        return render(request, 'Hearing-Performance/Add-performance.html', {
            'patients': patients,
            'audiologists': audiologists,
            'hearingmodels': hearingmodels,
            'active10': 'active'
        })

    def post(self, request):
        patient_id = request.POST.get('patient')
        audiologist_id = request.POST.get('audiologist')
        hearing_aid_id = request.POST.get('hearing_aid')
        log_date = request.POST.get('log_date') or timezone.now()
        battery_level = request.POST.get('battery_level') or None
        volume_adjustments = request.POST.get('volume_adjustments') or 0
        performance_rating = request.POST.get('performance_rating') or None
        adjustments = request.POST.get('adjustments')
        user_feedback = request.POST.get('user_feedback')

        if not patient_id or not audiologist_id:
            messages.error(request, "Patient and Audiologist are required.")
            return redirect('add_followup_reminder')

        try:
            patient = Patient.objects.get(id=patient_id)
            audiologist = CustomUser.objects.get(id=audiologist_id)
            hearing_aid = HearingAidModel.objects.get(id=hearing_aid_id)
        except (Patient.DoesNotExist, CustomUser.DoesNotExist, HearingAidModel.DoesNotExist):
            messages.error(request, "Invalid Patient, Audiologist, or Hearing Aid.")
            return redirect('add_followup_reminder')

        HearingAidPerformanceLog.objects.create(
            patient=patient,
            audiologist=audiologist,
            hearing_aid=hearing_aid,
            log_date=log_date,
            battery_level=int(battery_level) if battery_level else None,
            volume_adjustments=int(volume_adjustments),
            performance_rating=int(performance_rating) if performance_rating else None,
            adjustments=adjustments,
            user_feedback=user_feedback
        )

        messages.success(request, "Hearing aid performance added successfully.")
        return redirect('hearing_performance_listdata')
    
@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')    
class EditHearingAidPerformance(View):
    def get(self, request, id):
        try:
            hearingperformance = HearingAidPerformanceLog.objects.get(id=id)
        except HearingAidPerformanceLog.DoesNotExist:
            messages.error(request, "Hearing performance log not found.")
            return redirect('hearing_performance_listdata')
        
        patients = Patient.objects.all()
        hearingmodels = HearingAidModel.objects.all()
        audiologists = CustomUser.objects.filter(is_superuser=True)
        
        return render(request, 'Hearing-Performance/Edit-performance.html', {
            'patients': patients,
            'audiologists': audiologists,
            'hearingmodels': hearingmodels,
            'hearingperformance': hearingperformance,
            'active10': 'active'
        })

    def post(self, request, id):
        patient_id = request.POST.get('patient')
        audiologist_id = request.POST.get('audiologist')
        hearing_aid_id = request.POST.get('hearing_aid')
        log_date = request.POST.get('log_date') or timezone.now()
        battery_level = request.POST.get('battery_level') or None
        volume_adjustments = request.POST.get('volume_adjustments', 0)
        performance_rating = request.POST.get('performance_rating') or None
        adjustments = request.POST.get('adjustments')
        user_feedback = request.POST.get('user_feedback')

       
        if not patient_id or not audiologist_id or not hearing_aid_id:
            messages.error(request, "Patient, Audiologist, and Hearing Aid are required.")
            return redirect('add_followup_reminder')

        try:
            patient = Patient.objects.get(id=patient_id)
            audiologist = CustomUser.objects.get(id=audiologist_id)
            hearing_aid = HearingAidModel.objects.get(id=hearing_aid_id)
        except (Patient.DoesNotExist, CustomUser.DoesNotExist, HearingAidModel.DoesNotExist):
            messages.error(request, "Invalid Patient, Audiologist, or Hearing Aid.")
            return redirect('add_followup_reminder')

        
        try:
            hearingperformance = HearingAidPerformanceLog.objects.get(id=id)
            hearingperformance.patient = patient
            hearingperformance.audiologist = audiologist
            hearingperformance.hearing_aid = hearing_aid
            hearingperformance.log_date = log_date
            hearingperformance.battery_level = battery_level
            hearingperformance.volume_adjustments = volume_adjustments
            hearingperformance.performance_rating = performance_rating
            hearingperformance.adjustments = adjustments
            hearingperformance.user_feedback = user_feedback
            hearingperformance.save()
        except HearingAidPerformanceLog.DoesNotExist:
            messages.error(request, "Hearing performance log not found.")
            return redirect('hearing_performance_listdata')

        messages.success(request, "Hearing aid performance updated successfully.")
        return redirect('hearing_performance_listdata')

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')    
class DeletesHearingAidPerformance(View):
    def get(self, request, id):
        hearingperformance = HearingAidPerformanceLog.objects.get(id=id) 
        hearingperformance.delete()  
        messages.success(request, "Hearing aid performance deleted successfully.")
        return redirect('hearing_performance_listdata') 

@method_decorator(login_required(login_url="/dashboard/admin-login"),name='dispatch')    
class DetailsHearingAidPerformance(View):
    def get(self, request, id):
        hearingperformance = HearingAidPerformanceLog.objects.get(id=id)
        patients = Patient.objects.all()
        hearingmodels = HearingAidModel.objects.all()
        audiologists = CustomUser.objects.filter(is_superuser=True)
        
        return render(request, 'Hearing-Performance/Details-performance.html', {
            'patients': patients,
            'audiologists': audiologists,
            'hearingmodels': hearingmodels,
            'hearingperformance': hearingperformance,
            'active10': 'active'
        })

    def post(self, request, id):
        patient_id = request.POST.get('patient')
        audiologist_id = request.POST.get('audiologist')
        hearing_aid_id = request.POST.get('hearing_aid')
        log_date = request.POST.get('log_date') or timezone.now()
        battery_level = request.POST.get('battery_level') or None
        volume_adjustments = request.POST.get('volume_adjustments', 0)
        performance_rating = request.POST.get('performance_rating') or None
        adjustments = request.POST.get('adjustments')
        user_feedback = request.POST.get('user_feedback')

        
        patient = Patient.objects.get(id=patient_id)
        audiologist = CustomUser.objects.get(id=audiologist_id)
        hearing_aid = HearingAidModel.objects.get(id=hearing_aid_id)
        
        hearingperformance = HearingAidPerformanceLog.objects.get(id=id)
        hearingperformance.patient = patient
        hearingperformance.audiologist = audiologist
        hearingperformance.hearing_aid = hearing_aid
        hearingperformance.log_date = log_date
        hearingperformance.battery_level = battery_level
        hearingperformance.volume_adjustments = volume_adjustments
        hearingperformance.performance_rating = performance_rating
        hearingperformance.adjustments = adjustments
        hearingperformance.user_feedback = user_feedback
        hearingperformance.save()
        return redirect('hearing_performance_listdata')    
    

