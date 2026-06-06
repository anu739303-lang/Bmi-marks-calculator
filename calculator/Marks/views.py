from multiprocessing import context

from django.shortcuts import render
from.models import Student

def marks_tracker(request):
    result = None
    error = None
    name = ''
   
    if request.method == 'POST':
        name = request.POST.get('name')
        roll_number = request.POST.get('roll_number')
        maths = float(request.POST.get('maths'))
        science = float(request.POST.get('science'))
        english = float(request.POST.get('english'))

       
    
        if any(mark > 100 or mark < 0 for mark in [maths, science, english]):
                error = "Marks must be between 0 and 100."
        else:
                total = maths + science + english
                percentage = round(total / 3,2)

                if percentage >= 90:
                    grade = "A+"
                elif percentage >= 75:
                    grade = "A"
                elif percentage >= 60:
                    grade = "B"
                elif percentage >= 45:
                    grade = "C"
                elif percentage >= 35:    
                    grade = "D"
                else:
                    grade = "F"

                student = Student.objects.create(
                    name=name,
                    roll_number=roll_number,
                    maths=maths,
                    science=science,
                    english=english,
                    total=total,
                    percentage=percentage,
                    grade=grade
                )
                result = student

    history = Student.objects.all().order_by('-created_at')[:5]

    return render(request,  'marks.html', {
        'result': result,
        'error': error,
        'history': history,
    })

# Create your views here.
