from django.db import models
from pyexpat.errors import messages


# Create your models here.
class EmployeeDetails(models.Model):
    employee_id = models.CharField( max_length=100,primary_key=True)
    employee_name = models.CharField( max_length=100)
    employee_location = models.CharField(max_length=100)
    empoyee_phone = models.CharField( max_length=100)
    employee_email = models.CharField(max_length=100)

    def str(self):
        return self.employee_name
    def update_employee(request):
        employees=EmployeeDetails.objects.all()
        selected_emp=None
        message=None
        if request.method == "POST":
            empid = request.POST.get("emp_id")
            selected_emp = EmployeeDetails.objects.filter(empid=empid).first()
            if "fetch" in request.POST:
                pass
            elif "update" in request.POST and selected_emp:
                selected_emp