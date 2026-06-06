from django.shortcuts import render
from .models import BMI

def bmi_calculator(request):
    result = None
    category = None
    error = None
    name = ''
    weight_input = ''
    height_input = ''

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        weight_input = request.POST.get('weight', '').strip()
        height_input = request.POST.get('height', '').strip()

        try:
            weight = float(weight_input)
            height = float(height_input)
        except (TypeError, ValueError):
            error = "Please enter valid numeric values for weight and height."
        else:
            if height <= 0 or weight <= 0:
                error = "Height and weight must be greater than zero."
            else:
                height_m = height / 100
                bmi = round(weight / (height_m ** 2), 2)

                if bmi < 18.5:
                    category = "Underweight"
                elif bmi < 25:
                    category = "Normal weight"
                elif bmi < 30:
                    category = "Overweight"
                else:
                    category = "Obese"

                BMI.objects.create(
                    name=name,
                    height=height,
                    weight=weight,
                    bmi=bmi,
                    category=category
                )
                result = bmi

    history = BMI.objects.all().order_by('-created_at')[:5]

    return render(request, 'bmi.html', context={
        'result': result,
        'category': category,
        'history': history,
        'error': error,
        'name': name,
        'weight_input': weight_input,
        'height_input': height_input,
    })

