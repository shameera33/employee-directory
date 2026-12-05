from django.shortcuts import render

def employee(request):
    employees = [
        {
            'name': 'Stella',
            'job_title': 'Python Developer',
            'salary': 30000,
            'is_full_time': True
        },
        {
            'name': 'Sara',
            'job_title': 'Web Designer',
            'salary': 25000,
            'is_full_time': False
        },
        {
            'name': 'Rahul',
            'job_title': 'Software Tester',
            'salary': 28000,
            'is_full_time': True
        }
    ]

    return render(request, 'employee.html', {'employees': employees})