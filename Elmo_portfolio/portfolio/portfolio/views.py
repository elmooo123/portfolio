from django.shortcuts import render

def home(request):
    context = {
        'name': 'ELMO TENDENCIA',
        'tagline': 'Ctrl+C, Ctrl+V, Engineering Degree',
        'roles': ['IT Student', 'Graphic Designer', 'Developer'],
    }
    return render(request, 'portfolio/home.html', context)

def about(request):
    skills = [
        {'name': 'Graphic Design', 'icon': '🎨', 'level': 85},
        {'name': 'Adobe Photoshop', 'icon': '🖼️', 'level': 80},
        {'name': 'Adobe Illustrator', 'icon': '✏️', 'level': 75},
        {'name': 'Adobe InDesign', 'icon': '📄', 'level': 70},
        {'name': 'HTML/CSS', 'icon': '🌐', 'level': 70},
        {'name': 'PHP', 'icon': '🔧', 'level': 60},
        {'name': 'C++', 'icon': '💻', 'level': 55},
        {'name': 'Video Editing', 'icon': '🎬', 'level': 65},
    ]
    context = {
        'bio': "I am an Information Technology (IT) student with a strong interest in both technology and creativity. I have skills in graphic design, where I enjoy creating visually appealing designs and digital content. Alongside this, I am learning programming, basic networking, and computer systems.",
        'goal': "My goal is to become a professional graphic or UI/UX designer, improve my skills, and build a successful career in the creative IT industry.",
        'skills': skills,
        'school': 'Negros Oriental State University (NORSU)',
        'degree': 'Bachelor of Science in Information Technology',
        'year': '2023 - Present',
    }
    return render(request, 'portfolio/about.html', context)

def projects(request):
    project_list = [
        {
            'title': 'iServe-SAS',
            'subtitle': 'Web Platform for Student Affairs',
            'description': 'A centralized web platform that streamlines and digitalizes student services such as lost and found management, ID and gatepass appointment scheduling, student concern reporting, and student organization registration.',
            'tags': ['PHP', 'MySQL', 'HTML/CSS'],
            'icon': '🏫',
            'color': '#00f5ff',
            'github': '#',
            'category': 'Web Dev',
        },
        {
            'title': '2D Monster Art',
            'subtitle': 'Adobe Illustrator Design',
            'description': 'Created simple 2D monsters in Adobe Illustrator by combining basic shapes, using bright colors, and adding details like eyes, teeth, and textures. Applied strokes, gradients, and shadows for depth.',
            'tags': ['Adobe Illustrator', 'Vector Art', 'Design'],
            'icon': '👾',
            'color': '#ff6b6b',
            'github': '#',
            'category': 'Design',
        },
        {
            'title': 'Hangman Game',
            'subtitle': 'C++ Console Game',
            'description': 'A digital adaptation of the classic word-guessing game featuring logic-based gameplay where players must guess hidden words within a limited number of attempts before the complete figure is drawn.',
            'tags': ['C++', 'Game Logic', 'Console'],
            'icon': '🎮',
            'color': '#a855f7',
            'github': '#',
            'category': 'Programming',
        },
    ]
    return render(request, 'portfolio/projects.html', {'projects': project_list})

def contact(request):
    context = {
        'email': 'elmotendencia474@gmail.com',
        'facebook': 'https://www.facebook.com/elmo.tendencia.3',
    }
    return render(request, 'portfolio/contact.html', context)
