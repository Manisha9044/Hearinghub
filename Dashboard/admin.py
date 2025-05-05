from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import *
from import_export import resources, fields

# # Register your models here.
# class PatientUser(resources.ModelResource):
#     class Meta:
#         model = Patient
#         fields = ['first_name','last_name','date_of_birth','city','address','state','gender', 'user.eamil','user.phone_number',
#                   'country','created_at']


class PatientUser(resources.ModelResource):
    user_email = fields.Field(column_name='Email')
    user_phone = fields.Field(column_name='Phone Number')

    class Meta:
        model = Patient
        fields = ['first_name', 'last_name', 'date_of_birth', 'city', 'address', 'state', 'gender', 
                  'country', 'created_at', 'user_email', 'user_phone']

    def dehydrate_user_email(self, patient):
        return patient.user.email if patient.user else ''

    def dehydrate_user_phone(self, patient):
        return patient.user.phone_number if patient.user else ''
