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









# ✅ 2. Custom Middleware
# Write logic that runs on every request/response

# Use cases:

# Logging

# Authentication checks

# Rate limiting

# Example:

# python
# Copy
# Edit
# class CustomMiddleware:
#     def __init__(self, get_response):
#         self.get_response = get_response

#     def __call__(self, request):
#         # Before view
#         response = self.get_response(request)
#         # After view
#         return response
