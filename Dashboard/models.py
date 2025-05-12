from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser
from django.db import models
from django.utils import timezone

 

class CustomUserManager(BaseUserManager):
    def create_user(self, email,phone_number=None,first_name=None,last_name=None,password=None,user_type=None,role=None,
                    **extra_fields):
        if not email:
            raise ValueError('The email must be set')
        email = self.normalize_email(email)
        user = self.model(
            email=email,
            first_name = first_name,
            last_name = last_name,
            phone_number = phone_number,
            role=role,
            user_type=user_type,
            **extra_fields
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    def create_audiologist(self,email,phone_number=None,first_name=None,last_name=None,password=None,user_type=None,role=None,**extra_fields):
        if not email:
            raise ValueError('The email must be set')
        email = self.normalize_email(email)
        user = self.model(
            email=email,
            first_name=first_name,
            last_name=last_name,
            phone_number=phone_number,
            role="audiologist",
            user_type="Admin",
            **extra_fields
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    
   
    def create_superuser(self,email,password=None,role=None,user_type=None,**extra_fields):
        if not email:
            raise ValueError('Superuser must have an email')
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('is_audiologist',False)
        extra_fields.setdefault('is_patient',False)
        extra_fields.setdefault('is_supplier',False)
        return self.create_user(email=email,password=password,phone_number=None,role="Admin",user_type="Admin",**extra_fields)
   
    

    def create_audiologist(self, email, phone_number, first_name, last_name, password=None, user_type=None, **extra_fields):
        user = self.create_user(
            email=email,
            first_name=first_name,
            last_name=last_name,
            phone_number=phone_number,
            password=password,
            user_type="Admin",
            **extra_fields
        )
        user.is_audiologist = True 
        user.is_active = True
        user.save(using=self._db)
        return user
    


class CustomUser(AbstractBaseUser):
    USER_TYPE_CHOICES = (
        ('admin', 'Admin'),
        ('audiologist', 'Audiologist'),
        ('patient', 'Patient'),
        ('supplier', 'Supplier'),
        
    )

    ROLE_CHOICES = (
        ('audiologist', 'Audiologist'),
        ('admin', 'Admin'),
    )
    first_name = models.CharField(max_length=100, null=True, blank=True)
    last_name = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField(verbose_name='Email', max_length=255, unique=True, null=True, blank=True)
    phone_number = models.CharField(max_length=100, null=True, blank=True, unique=True)
    profile_pic = models.FileField(upload_to='profile_pics/', null=True, blank=True)
    is_active = models.BooleanField(default=True)
    is_superuser = models.BooleanField(default=False)
    is_patient = models.BooleanField(default=False)
    is_supplier = models.BooleanField(default=False) 
    is_audiologist = models.BooleanField(default=False)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES,null=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    user_type = models.CharField(max_length=200, choices=USER_TYPE_CHOICES, null=True, blank=True)

    objects = CustomUserManager()
    USERNAME_FIELD = 'email'
    EMAIL_FIELD = 'email'
    REQUIRED_FIELDS = []  

    REQUIRED_FIELDS = []  
    def __str__(self):
        return self.email  
    def get_all_permissions(self, obj=None):
        return []
    

class Audiologistmenu(models.Model):
    user= models.ForeignKey(CustomUser,on_delete=models.CASCADE,null=True,blank=True)
    Dashboard = models.CharField(max_length=10,default=0)
    manage_audiologist =models.CharField(max_length=255,default=0)
    Manage_Patients = models.CharField(max_length=10,default=0)
    Manage_Appointments = models.CharField(max_length=10,default=0)
    Hearing_Tests = models.CharField(max_length=10,default=0)
    Suppliers = models.CharField(max_length=10,default=0)
    Hearing_Aids_Catalog = models.CharField(max_length=10,default=0)
    Fit_Configure = models.CharField(max_length=10,default=0)
    Real_Time_Simulation = models.CharField(max_length=10,default=0)
    Follow_Up_Reminders = models.CharField(max_length=10,default=0)
    Manage_Performance   = models.CharField(max_length=10,default=0)
    Logout = models.CharField(max_length=10,default=0)
   

class Audiologist(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE,null=True)
    qualifications = models.TextField()
    specialization = models.CharField(max_length=100)
    experience_years = models.PositiveIntegerField()
    clinic_address = models.TextField()
    license_number = models.CharField(max_length=50, unique=True, null=True, blank=True)
    available_days = models.CharField(max_length=100, null=True, blank=True)
    available_time = models.CharField(max_length=50, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class Patient(models.Model):
    GENDER_CHOICES = (
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    )
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE,null=True)
    patient_genid = models.CharField(max_length=20, unique=True, blank=True)  
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    address = models.TextField()
    city = models.CharField(max_length=100,blank=True, null=True)
    state = models.CharField(max_length=100,blank=True, null=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES,null=True)
    country = models.CharField(max_length=100,blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

   



class Appointment(models.Model):
    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('rescheduled', 'Rescheduled'),
    ]
    
    APPOINTMENT_TYPE_CHOICES = [
        ('consultation', 'Consultation'),
        ('hearing_test', 'Hearing Test'),
        ('fitting', 'Hearing Aid Fitting'),
        ('follow_up', 'Follow-up'),
        ('adjustment', 'Hearing Aid Adjustment'),
        ('repair', 'Repair Service'),
    ]

    audiologist = models.ForeignKey(Audiologist, on_delete=models.CASCADE, blank=True, null=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE) 
    appointment_no = models.CharField(max_length=20, unique=True, blank=True)
    appointment_date = models.DateField()
    start_time = models.TimeField(blank=True, null=True)
    end_time = models.TimeField(blank=True, null=True)
    duration = models.PositiveIntegerField(blank=True, null=True, help_text="Duration in minutes")
    type = models.CharField(max_length=50, choices=APPOINTMENT_TYPE_CHOICES, default='consultation')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    notes = models.TextField(blank=True, null=True)
    symptoms = models.TextField(blank=True, null=True, help_text="Patient-reported symptoms")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)    

class HearingTest(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    audiologist = models.ForeignKey(CustomUser, on_delete=models.CASCADE,null=True)
    test_date = models.DateTimeField(auto_now_add=True,null=True)
    left_ear_threshold = models.IntegerField( null=True)  
    right_ear_threshold = models.IntegerField( null=True) 
    left_ear_frequency = models.IntegerField( null=True)  
    right_ear_frequency = models.IntegerField( null=True)  
    test_notes = models.TextField(blank=True, null=True)
    min_gain = models.IntegerField(null=True)
    max_gain = models.IntegerField(null=True)
    audiogram_chart = models.FileField(upload_to='audiograms/', blank=True, null=True)
    hearing_loss_range = models.CharField(max_length=50, null=True, choices=[('Mild', 'Mild'), ('Moderate', 'Moderate'), ('Severe', 'Severe'), ('Profound', 'Profound')])
    created_at = models.DateTimeField(auto_now_add=True,null=True)
    updated_at = models.DateTimeField(auto_now=True,null=True)

class Supplier(models.Model):
    fullname = models.CharField(max_length=100, null=True)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE,null=True)
    address = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)   
    created_at = models.DateTimeField(auto_now_add=True)

class HearingAidModel(models.Model):
    STYLE_CHOICES = [
        ('behind-the-ear', 'Behind-the-Ear'),
        ('in-the-ear', 'In-the-Ear'),
        ('completely-in-canal', 'Completely-in-Canal'),
        ('in-the-canal', 'In-the-Canal'),
        ('receiver-in-canal', 'Receiver-in-Canal'),
    ]

    supplier = models.ForeignKey('Supplier', on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    style = models.CharField(max_length=30, choices=STYLE_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    brand = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    min_gain = models.PositiveIntegerField(null=True, blank=True)
    max_gain = models.PositiveIntegerField(null=True, blank=True)
    image = models.ImageField(upload_to='hearing_aid_models/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

  

class FittingConfiguration(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="fittings")
    hearing_aid = models.ForeignKey(HearingAidModel, on_delete=models.CASCADE, null=True, blank=True)
    audiologist = models.ForeignKey(CustomUser,on_delete=models.CASCADE,null=True,blank=True)
    frequency = models.IntegerField(null=True,blank=True)
    gain = models.FloatField(null=True,blank=True)
    configuration_date = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class RealTimeSimulation(models.Model):
    fitting_profile = models.ForeignKey(FittingConfiguration, on_delete=models.CASCADE, related_name='simulations')
    environment = models.CharField(max_length=100)  
    feedback = models.TextField()
    simulated_at = models.DateTimeField(auto_now_add=True)


class FittingReport(models.Model):
    fitting_configuration = models.ForeignKey(FittingConfiguration, on_delete=models.CASCADE, null=True, blank=True, related_name='reports')
    reprt_title = models.TextField()
    recommendations = models.TextField(blank=True)
    created_at = models.DateField(auto_now_add=True)
    
class FollowUpReminder(models.Model):
    REMINDER_TYPES = [
        ('call', 'Call'),
        ('visit', 'Visit'),
        ('checkup', 'Check-Up'),
    ]
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled'),
    ]
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='followups')
    audiologist = models.ForeignKey(CustomUser, on_delete=models.CASCADE,null=True, related_name='scheduled_followups')  
    scheduled_date = models.DateField()
    reminder_type = models.CharField(max_length=20, null=True, choices=REMINDER_TYPES)
    notes = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateField(auto_now_add=True)


class HearingAidPerformanceLog(models.Model):
    PERFORMANCE_RATING_CHOICES = [
        (1, 'Very Poor'),
        (2, 'Poor'),
        (3, 'Average'),
        (4, 'Good'),
        (5, 'Excellent'),
    ]
    audiologist = models.ForeignKey('CustomUser', on_delete=models.CASCADE, null=True, blank=True)
    hearing_aid = models.ForeignKey(HearingAidModel, on_delete=models.CASCADE,blank=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE,blank=True)
    log_date = models.DateTimeField(default=timezone.now)
    battery_level = models.IntegerField(null=True, blank=True)
    volume_adjustments = models.IntegerField(default=0)
    performance_rating = models.IntegerField(
        choices=PERFORMANCE_RATING_CHOICES,
        null=True,
        blank=True
    )
    adjustments = models.TextField(blank=True, null=True)
    user_feedback = models.TextField(blank=True)


    
    

    