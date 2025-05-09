from django.urls import path
from .views import *
from django.contrib.auth import views as auth_views



urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('admin-login/', AdminLogin.as_view(), name='admin_login'),
    path('audiologist-login/', Audiologist_login.as_view(), name='audiologist_login'),
    
    path('password_reset/', auth_views.PasswordResetView.as_view(), name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),
    path('admin-update-profile/', AdminUpdateProfile.as_view(), name='admin_update_profile'),
    path('admin-change-password/', Admin_changepassword.as_view(), name='admin_change_password'),
    
     
    path('audiologist-list/',AudiologistList.as_view(),name='audiologist_list'),
    path('add-audiologist/',AddAudiologistList.as_view(),name='add_audiologist'),  
    path('edit-audiologist/<int:id>',EditAudiologistList.as_view(),name='edit_audiologist'),
    path('delete-audiologist/<int:id>',DeleteAudiologistList.as_view(),name='delete_audiologist'),  
    path('details-audiologist/<int:id>',DelailsAudiologistList.as_view(),name='details_audiologistdata'), 


    path('patient-list/',PatientList.as_view(),name='patient_list'),
    path('add-patient/',AddPatient.as_view(),name='add_patient'),  
    path('edit-patient/<int:id>',EditPatient.as_view(),name='edit_patient'),
    path('delete-patient/<int:id>',DeletePatient.as_view(),name='delete_patient'),  
    path('details-patient/<int:id>',PatientDetailCombinedView.as_view(),name='details_patient'), 
    path('patient-export',PatientExportView.as_view(),name='patient_exportdata'),
    path('Compatible/<int:patient_id>',CompatibleHearingAidsView.as_view(),name='Compatibledata'), 
    path('report/<int:patient_id>/', HearingTestReportView.as_view(), name='generate_report'),
    path('patient/<int:patient_id>/', FittingReportPDFView.as_view(), name='fittind_data'),

    path('appointment-list/',AppointmentList.as_view(),name='appointment_list'),
    path('add-appointment/',AddAppointment.as_view(),name='add_appointment'),  
    path('edit-apointment/<int:id>',EditAppointment.as_view(),name='edit_apointment'),
    path('delete-appointment/<int:id>',DeleteAppointment.as_view(),name='delete_appointment'),  
    path('details-appointment/<int:id>',DetailsAppointment.as_view(),name='details_appointment'),

    path('hearingtest-list/',HearingTestList.as_view(),name='hearingtest_list'),
    path('add-hearingTest/',AddHearingTest.as_view(),name='add_hearingTest'),  
    path('edit-hearing-test/<int:id>',EditHearingTest.as_view(),name='edit_hearing_test'),
    path('delete-hearing-test/<int:id>',DeleteHearingTest.as_view(),name='delete_hearing_test'),  
    path('details-hearing-test/<int:id>',DetailsHearingTest.as_view(),name='details_hearing_test'),


    path('supplier-list/',SupplierList.as_view(),name='supplier_list'),
    path('add-supplier/',AddSupplierList.as_view(),name='add_supplier'),  
    path('edit-supplier/<int:supplier_id>',EditSupplierList.as_view(),name='edit_supplier'),
    path('delete-supplier/<int:id>',DeleteSupplierList.as_view(),name='delete_supplier'),
    path('active-inactive-supplier/<int:id>/', SupplierActiveInactive.as_view(), name='active_inactive_supplier'),


    path('hearing_aid-list/',HearingAidList.as_view(),name='hearing_aid_list'),
    path('add-hearing-aid/',AddHearingAidView.as_view(),name='add_hearing_aid'),  
    path('edit-hearing_aid/<int:id>',EditHearingAidView.as_view(),name='edit_hearing_aid'),
    path('delete-hearing-aid/<int:id>',DeleteHearingAidView.as_view(),name='delete_hearing_aid'), 
    path('details-hearing-aid/<int:id>',DetailsHearingAidView.as_view(),name='details_hearing_aid'),
    path('catalog/<int:patient_id>/', CompatibleHearingAidsView.as_view(), name='compatible_catalog'),
   
   
    path('fitting-configuration-list/', FittingConfigurationList.as_view(),name='fitting_configuration_list'),
    path('fitting-configuration-create/', FittingConfigurationCreateView.as_view(), name='fitting_confi_add'),
    path('fitting-configuration-delete/<int:id>/', FittingConfigurationDeleteView.as_view(), name='fitting_confi_delete'),
    path('fitting-configuration-update/<int:id>',FittingConfigurationupdateView.as_view(),name='fitting_confi_update'),
    path('fitting-configuration-details/<int:id>',FittingConfigurationDetails.as_view(),name='fitting_data_confi_details'),
    
    path('realtime-simulation-list/', RealTimeSimulationList.as_view(),name='realtime_simulation_list'),
    path('realtime-simulation-add/', AddRealTimeSimulation.as_view(),name='realtime_simulation_add'),
    path('edit-realtime-simulation/<int:id>',UpdateRealTimeSimulation.as_view(),name='edit_simulation'), 
    path('delete-realtime-simulation/<int:id>',DeleteRealTimeSimulation.as_view(),name='delete_simulation'), 
  

    path('followup-reminder-list/',FollowUpReminderList.as_view(),name='followup_reminder_list'),
    path('add-followup-reminder/',AddFollowUpReminder.as_view(),name='add_followup_reminder'),  
    path('edit-followup-reminder/<int:id>',UpdateFollowUpReminder.as_view(),name='edit_followup_reminder'),
    path('delete-followup-reminder/<int:id>',DeleteFollowUpReminder.as_view(),name='delete_followup_reminder'), 

    path('hearing-performance-list/',HearingAidPerformanceList.as_view(),name='hearing_performance_listdata'),
    path('add-hearing-performance/',AddHearingAidPerformance.as_view(),name='add_hearing_performance'),  
    path('edit-hearing-performance/<int:id>',EditHearingAidPerformance.as_view(),name='edit_hearing_performance'),
    path('delete-hearing-performance/<int:id>',DeletesHearingAidPerformance.as_view(),name='delete_hearing_performance'),  
    path('details-hearing-performance/<int:id>',DetailsHearingAidPerformance.as_view(),name='details_hearing_performance'),  

    path('admin-logout/',AdminLogoutView.as_view(),name='admin_logout'),
    
] 

 
   
    
