from django.shortcuts import render

def home(request):
    resume_data = {
        "fullname": "Abdulaziz Rahmonaliyev",
        "address": "Tashkent, Uzbekistan",
        "email": "example@gmail.com",
        "phone": "+998 (90) 000 0000",
        "summary": "Experienced Python Backend Developer with 7+ months of expertise in building scalable web applications, \
        REST APIs, and automation tools using Django, DRF, and SQL. Passionate about clean code, \
        performance optimization, and building impactful software solutions for real-world problems. \
        Looking for relocation or remote opportunities to have an international experience. ",
        "skills": ["Python", "Django", "Django REST Framework"],
        "education": [
            {"degree": "Najot Ta'lim Tashkent Python Backend Development" , "year": "2025 July -- Present"}
        ],
        "projects": "Online Shop Backend \
                    Django REST Framework \
	                Built a RESTful backend for an online store with role-based user access, \
	                enabling secure management of products for 3 user types and reducing manual errors by 25%. \
                    Implemented three user roles (Admin, Seller, Buyer), enabling secure and role-specific access to the system, \
                    reducing unauthorized actions. \
                    Developed API endpoints for sellers to upload and manage products, streamlining product \
                    management and improving operational efficiency. \
                    Created shopping cart functionality and simulated payment logic, enhancing user experience \
                    and enabling end-to-end purchase flow.\
                    Designed APIs for browsing products and completing purchases, supporting\
                     smooth and scalable e-commerce operations. \
                    Tested endpoints using Postman and documented APIs with Swagger, ensuring reliability, \
                    maintainability, and easy onboarding for developers.\
                    \
                    \
                    ERP System \
                    Django | Team Lead | Group Project \
                    Developed a scalable backend system for managing student and academic data using Django, \
                    supporting 100+ concurrent users and streamlining administrative workflows by 40%. \
                    Designed and implemented the overall system architecture and core backend components, \
                    improving system scalability and maintainability. \
                    Developed Head of Department (HOD) functionality with role-based access, \
                    enhancing security and role-specific workflows. \
                    Coordinated a team of peers, assigned tasks, and reviewed contributions, \
                    resulting in 20% faster project delivery. \
                    Ensured integration of modules and codebase consistency, \
                    reducing bugs and improving system reliability. ",
        "languages": "Uzbek - Native , English - Advanced"

    }
    return render(request, 'home.html', {"resume": resume_data})
