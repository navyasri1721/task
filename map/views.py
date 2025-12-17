from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def colleges(request):
    return render(request, 'colleges.html')

def college_logo(request, college):
    logos = {
        'svecw': 'map/logo.png',
        'vit': 'map/logo.png',
        'bvrit': 'map/logo.png',
    }

    logo = logos.get(college)
    return render(request, 'college_logo.html', {
        'college': college.upper(),
        'logo': logo
    })
def students(request):
    students = [
        {'sno': 1, 'name': 'Madhu', 'branch': 'CSE', 'age': 20},
        {'sno': 2, 'name': 'Ramya', 'branch': 'ECE', 'age': 17},
        {'sno': 3, 'name': 'Hamsa', 'branch': 'IT', 'age': 22},
    ]
    return render(request, 'students.html', {'students': students})

