"""Public copy for the personal site. Facts only, in Kazakh, Russian, and English."""

LANGS = ("kk", "ru", "en")
HTML_LANG = {"kk": "kk", "ru": "ru", "en": "en"}
PAGES = ("home", "education", "projects", "activities", "contact")
EMAIL = "l_taubay@kbtu.kz"

UI = {
    "kk": {
        "skip": "Мазмұнға өту",
        "nav": "Беттер",
        "lang": "Тіл",
        "home": "Басты бет",
        "education": "Білім",
        "projects": "Жобалар",
        "activities": "Белсенділік",
        "contact": "Байланыс",
        "privacy": "Құпиялылық",
        "open": "Сайт",
        "source": "Код",
        "new_tab": "жаңа бетте ашылады",
        "updated": "Жаңартылды: 1 желтоқсан 2026",
        "footer": "Жария парақша. Баға, телефон және үй мекенжайы жоқ.",
        "send": "Хатты ашу",
        "noscript": "Форма өрістерді JavaScript арқылы тексереді. Скрипт өшірулі болса, жоғарыдағы поштаны қолданыңыз.",
        "skills": "Дағдылар",
        "work_kicker": "Жария жұмыс",
        "err_name": "Аты-жөнін кемінде екі таңбамен жазыңыз.",
        "err_email": "Электрондық поштаны толық жазыңыз.",
        "err_message": "Хабарлама 10-нан 1000 таңбаға дейін болсын.",
        "success": "Хат бағдарламасы ашылады. Хабарлама бұл сайтта сақталмайды.",
        "subject": "Сайттан хабарлама",
        "name": "Аты-жөні",
        "email": "Электрондық пошта",
        "message": "Хабарлама",
        "not_found": "Бет табылмады",
        "not_found_text": "Мұндай бет жоқ. Тілді таңдап, басты бетке оралыңыз.",
    },
    "ru": {
        "skip": "К содержанию",
        "nav": "Страницы",
        "lang": "Язык",
        "home": "Главная",
        "education": "Учёба",
        "projects": "Проекты",
        "activities": "Деятельность",
        "contact": "Контакты",
        "privacy": "Конфиденциальность",
        "open": "Сайт",
        "source": "Код",
        "new_tab": "откроется в новой вкладке",
        "updated": "Обновлено: 1 декабря 2026",
        "footer": "Публичная страница. Без оценок, телефона и домашнего адреса.",
        "send": "Открыть письмо",
        "noscript": "Форма проверяет поля через JavaScript. Если скрипт выключен, используйте почту выше.",
        "skills": "Навыки",
        "work_kicker": "Публичная работа",
        "err_name": "Укажите имя хотя бы из двух символов.",
        "err_email": "Укажите полный адрес электронной почты.",
        "err_message": "Сообщение должно быть от 10 до 1000 символов.",
        "success": "Откроется почтовая программа. Сообщение на этом сайте не сохраняется.",
        "subject": "Сообщение с сайта",
        "name": "Имя",
        "email": "Электронная почта",
        "message": "Сообщение",
        "not_found": "Страница не найдена",
        "not_found_text": "Такой страницы нет. Выберите язык и вернитесь на главную.",
    },
    "en": {
        "skip": "Skip to content",
        "nav": "Pages",
        "lang": "Language",
        "home": "Home",
        "education": "Education",
        "projects": "Projects",
        "activities": "Activities",
        "contact": "Contact",
        "privacy": "Privacy",
        "open": "Site",
        "source": "Source",
        "new_tab": "opens in a new tab",
        "updated": "Updated 1 December 2026",
        "footer": "Public page. No grades, phone number, or home address.",
        "send": "Open email",
        "noscript": "The form checks the fields with JavaScript. If scripting is off, use the email address above.",
        "skills": "Skills",
        "work_kicker": "Public work",
        "err_name": "Enter a name of at least two characters.",
        "err_email": "Enter a complete email address.",
        "err_message": "The message must be between 10 and 1000 characters.",
        "success": "Your email app will open. This site does not store the message.",
        "subject": "Message from the website",
        "name": "Name",
        "email": "Email",
        "message": "Message",
        "not_found": "Page not found",
        "not_found_text": "That page is not on this site. Choose a language and return home.",
    },
}

TITLES = {
    "kk": {
        "home": "Лайла Таубай",
        "education": "Білім",
        "projects": "Жобалар",
        "activities": "Белсенділік",
        "contact": "Байланыс",
    },
    "ru": {
        "home": "Лайла Таубай",
        "education": "Учёба",
        "projects": "Проекты",
        "activities": "Деятельность",
        "contact": "Контакты",
    },
    "en": {
        "home": "Laila Taubay",
        "education": "Education",
        "projects": "Projects",
        "activities": "Activities",
        "contact": "Contact",
    },
}

DESCRIPTIONS = {
    "kk": {
        "home": "Лайла Таубай, KBTU Information Systems студенті. Жеке сайт: оқу, жобалар және байланыс.",
        "education": "KBTU, SITE, Information Systems, Шымкенттегі мектептер және өтілген пәндер.",
        "projects": "MathWay, Chess AI Trainer және Python ойындары.",
        "activities": "Тағылымдама, медаль, ICPC, футбол, YouTube және оқу жоспары.",
        "contact": "Университет поштасы, кәсіби сілтемелер және құпиялылық туралы қысқаша мәлімет.",
    },
    "ru": {
        "home": "Лайла Таубай, студентка Information Systems в KBTU. Учёба, проекты и контакты.",
        "education": "KBTU, SITE, Information Systems, школы в Шымкенте и пройденные предметы.",
        "projects": "MathWay, Chess AI Trainer и игры на Python.",
        "activities": "Стажировки, медаль, ICPC, футбол, YouTube и планы.",
        "contact": "Университетская почта, профессиональные ссылки и короткая заметка о конфиденциальности.",
    },
    "en": {
        "home": "Laila Taubay, an Information Systems student at KBTU. Study, projects, and contact.",
        "education": "KBTU, SITE, Information Systems, schools in Shymkent, and completed subjects.",
        "projects": "MathWay, Chess AI Trainer, and Python games.",
        "activities": "Internships, a medal, ICPC, football, YouTube, and study plans.",
        "contact": "University email, professional links, and a short privacy statement.",
    },
}

HOME = {
    "kk": {
        "kicker": "Information Systems · KBTU · Алматы",
        "intro": "Мен Лайла Таубаймын. Алматыдағы Қазақстан-Британ техникалық университетінде (KBTU), ақпараттық технологиялар және инженерия мектебінде (SITE), Information Systems мамандығы бойынша үшінші курста оқимын. 2026 жылдың жазында AlfaCenter-де full-stack әзірлеуші болып, Umay-да QA болып тағылымдамадан өттім. Жобаларымда оқу өнімдерін жасаймын: MathWay және Chess AI Trainer. Бакалавриаттан кейін магистратурада оқығым келеді. Жұмысқа тұрсам, EdTech саласында жұмыс істегім келеді.",
        "facts": [
            ("Қазір", "KBTU, SITE, Information Systems, 3-курс, 2024–2028."),
            ("Мектеп", "Шымкент: №25 гимназия, 2018–2024, және №28 мектеп, 2014–2018."),
            ("Кейін", "Магистратура: ML Engineering немесе AI Engineering. Жұмыс іздесем, EdTech."),
        ],
        "work_title": "Таңдаулы жұмыс",
    },
    "ru": {
        "kicker": "Information Systems · KBTU · Алматы",
        "intro": "Я Лайла Таубай. Учусь на третьем курсе Information Systems в Казахстанско-Британском техническом университете (KBTU), в школе информационных технологий и инженерии (SITE), в Алматы. Летом 2026 года проходила стажировку full-stack разработчиком в AlfaCenter и стажировку QA в Umay. В своих проектах я делаю учебные продукты: MathWay и Chess AI Trainer. После бакалавриата хочу в магистратуру. Если пойду работать, хочу в EdTech.",
        "facts": [
            ("Сейчас", "KBTU, SITE, Information Systems, 3 курс, 2024–2028."),
            ("Школа", "Шымкент: гимназия №25, 2018–2024, и школа №28, 2014–2018."),
            ("Дальше", "Магистратура: ML Engineering или AI Engineering. Если работать, то в EdTech."),
        ],
        "work_title": "Избранные проекты",
    },
    "en": {
        "kicker": "Information Systems · KBTU · Almaty",
        "intro": "I am Laila Taubay, a third-year Information Systems student at the Kazakh-British Technical University (KBTU), School of Information Technology and Engineering (SITE), in Almaty. In summer 2026 I interned as a full-stack developer at AlfaCenter and as a QA intern at Umay. My projects are learning products: MathWay and Chess AI Trainer. After my bachelor’s degree I want to do a master’s. If I take a job, I want it to be in EdTech.",
        "facts": [
            ("Now", "KBTU, SITE, Information Systems, third year, 2024–2028."),
            ("School", "Shymkent: Gymnasium No. 25, 2018–2024, and School No. 28, 2014–2018."),
            ("Next", "A master’s in ML Engineering or AI Engineering. If I work, I want EdTech."),
        ],
        "work_title": "Selected work",
    },
}

EDU = {
    "kk": {
        "kicker": "Оқу",
        "university_h": "Университет",
        "university": "Қазақстан-Британ техникалық университеті (KBTU), ақпараттық технологиялар және инженерия мектебі (SITE), Information Systems мамандығы, 3-курс, 24BD тобы, Алматы, 2024–2028.",
        "school_h": "Университетке дейінгі мектеп",
        "schools": [
            "Т. Рысқұлов атындағы №25 мектеп-гимназия, Шымкент, 2018–2024.",
            "Фариза Оңғарсынова атындағы №28 жалпы орта білім беретін мектеп, Шымкент, 2014–2018.",
        ],
        "subjects_h": "Өтілген пәндер",
        "subjects_note": "Сипаттама пәннің тақырыбын айтады, жеке бағаны емес.",
        "courses_h": "Қысқа курстар",
    },
    "ru": {
        "kicker": "Образование",
        "university_h": "Университет",
        "university": "Казахстанско-Британский технический университет (KBTU), школа информационных технологий и инженерии (SITE), специальность Information Systems, 3 курс, группа 24BD, Алматы, 2024–2028.",
        "school_h": "Школа до университета",
        "schools": [
            "Школа-гимназия №25 имени Т. Рыскулова, Шымкент, 2018–2024.",
            "Общеобразовательная средняя школа №28 имени Фаризы Оңғарсыновой, Шымкент, 2014–2018.",
        ],
        "subjects_h": "Пройденные предметы",
        "subjects_note": "Описание называет тему курса, а не личную оценку.",
        "courses_h": "Короткие курсы",
    },
    "en": {
        "kicker": "Education",
        "university_h": "University",
        "university": "Kazakh-British Technical University (KBTU), School of Information Technology and Engineering (SITE), Information Systems, third year, group 24BD, Almaty, 2024–2028.",
        "school_h": "School before university",
        "schools": [
            "School-Gymnasium No. 25 named after T. Ryskulov, Shymkent, 2018–2024.",
            "General Secondary School No. 28 named after Fariza Ongarsynova, Shymkent, 2014–2018.",
        ],
        "subjects_h": "Completed subjects",
        "subjects_note": "Each line describes the course topic, not a personal grade.",
        "courses_h": "Short courses",
    },
}

SUBJECTS = {
    "kk": [
        ("Databases", "Дерекқорлардың құрылымы және оларды жобалау."),
        ("Algorithms and Data Structures", "Алгоритмдер және деректерді ұйымдастыру тәсілдері."),
        ("Statistics", "Деректерді жинау, сипаттау және талдау."),
        ("Web Development", "Веб-беттер мен веб-қосымшалар жасау."),
        ("Discrete Structures", "Информатикаға арналған дискретті математика."),
        ("Calculus II", "Математикалық талдаудың жалғасы."),
    ],
    "ru": [
        ("Databases", "Как устроены базы данных и как их проектируют."),
        ("Algorithms and Data Structures", "Алгоритмы и способы организации данных."),
        ("Statistics", "Сбор, описание и анализ данных."),
        ("Web Development", "Создание веб-страниц и веб-приложений."),
        ("Discrete Structures", "Дискретная математика для информатики."),
        ("Calculus II", "Продолжение математического анализа."),
    ],
    "en": [
        ("Databases", "How databases are structured and designed."),
        ("Algorithms and Data Structures", "Algorithms and ways of organizing data."),
        ("Statistics", "Collecting, describing, and analyzing data."),
        ("Web Development", "Building web pages and web applications."),
        ("Discrete Structures", "Discrete mathematics for computing."),
        ("Calculus II", "The continuation of calculus."),
    ],
}

COURSES = {
    "kk": [
        "Power BI for Beginners: Sales Data Exploration. Coursera / Huawei ICT Academy.",
        "Search and AI. CRA Training Program.",
        "AI Basics: Overview of AI. CRA Training Program.",
    ],
    "ru": [
        "Power BI for Beginners: Sales Data Exploration. Coursera / Huawei ICT Academy.",
        "Search and AI. CRA Training Program.",
        "AI Basics: Overview of AI. CRA Training Program.",
    ],
    "en": [
        "Power BI for Beginners: Sales Data Exploration. Coursera / Huawei ICT Academy.",
        "Search and AI. CRA Training Program.",
        "AI Basics: Overview of AI. CRA Training Program.",
    ],
}

PROJECTS = {
    "kk": [
        {
            "title": "MathWay",
            "text": "Математикадан бейнесабақтарға арналған оқу платформасы: сабақ торы, тест, көшбасшылар тақтасы және профиль. Жария репозиторийдің негізгі тілі TypeScript.",
            "meta": "TypeScript, React, JavaScript",
            "links": [
                ("site", "https://math-way-peach.vercel.app"),
                ("source", "https://github.com/Laila0410/MathWay"),
            ],
        },
        {
            "title": "Chess AI Trainer",
            "text": "Шахмат жаттықтыратын веб-платформа. AI жүрісті талдап, позиция бойынша кері байланыс береді.",
            "meta": "Next.js, TypeScript, Supabase",
            "links": [
                ("site", "https://chess-a-itrainer.vercel.app"),
                ("source", "https://github.com/Laila0410/chessAItrainer"),
            ],
        },
        {
            "title": "Python Games",
            "text": "Python және Pygame арқылы жасалған бірнеше бағдарлама: Snake, Paint, Racer және Clock. Бір жария репозиторийі жоқ, сондықтан сілтеме қойылмаған.",
            "meta": "Python, Pygame",
            "links": [],
        },
    ],
    "ru": [
        {
            "title": "MathWay",
            "text": "Учебная платформа с видеоуроками по математике: сетка уроков, тесты, таблица лидеров и профиль. Основной язык публичного репозитория — TypeScript.",
            "meta": "TypeScript, React, JavaScript",
            "links": [
                ("site", "https://math-way-peach.vercel.app"),
                ("source", "https://github.com/Laila0410/MathWay"),
            ],
        },
        {
            "title": "Chess AI Trainer",
            "text": "Веб-платформа для тренировки шахмат. AI разбирает ход и даёт обратную связь по позиции.",
            "meta": "Next.js, TypeScript, Supabase",
            "links": [
                ("site", "https://chess-a-itrainer.vercel.app"),
                ("source", "https://github.com/Laila0410/chessAItrainer"),
            ],
        },
        {
            "title": "Python Games",
            "text": "Несколько программ на Python и Pygame: Snake, Paint, Racer и Clock. Одного публичного репозитория нет, поэтому ссылка не поставлена.",
            "meta": "Python, Pygame",
            "links": [],
        },
    ],
    "en": [
        {
            "title": "MathWay",
            "text": "A learning platform for mathematics video lessons, with a lesson grid, quizzes, a leaderboard, and a profile. The public repository’s main language is TypeScript.",
            "meta": "TypeScript, React, JavaScript",
            "links": [
                ("site", "https://math-way-peach.vercel.app"),
                ("source", "https://github.com/Laila0410/MathWay"),
            ],
        },
        {
            "title": "Chess AI Trainer",
            "text": "A web platform for chess practice. The AI analyzes a move and gives feedback on the position.",
            "meta": "Next.js, TypeScript, Supabase",
            "links": [
                ("site", "https://chess-a-itrainer.vercel.app"),
                ("source", "https://github.com/Laila0410/chessAItrainer"),
            ],
        },
        {
            "title": "Python Games",
            "text": "Several programs built with Python and Pygame: Snake, Paint, Racer, and Clock. There is no single public repository, so this page does not invent a link.",
            "meta": "Python, Pygame",
            "links": [],
        },
    ],
}

SKILLS = {
    "kk": [
        ("Тілдер", "C++, Python, JavaScript, TypeScript"),
        ("Frontend", "React, Next.js, HTML, CSS"),
        ("Backend және деректер", "Python, Supabase, SQL"),
        ("Құралдар", "Git, GitHub, Vercel"),
    ],
    "ru": [
        ("Языки", "C++, Python, JavaScript, TypeScript"),
        ("Frontend", "React, Next.js, HTML, CSS"),
        ("Backend и данные", "Python, Supabase, SQL"),
        ("Инструменты", "Git, GitHub, Vercel"),
    ],
    "en": [
        ("Languages", "C++, Python, JavaScript, TypeScript"),
        ("Frontend", "React, Next.js, HTML, CSS"),
        ("Backend and data", "Python, Supabase, SQL"),
        ("Tools", "Git, GitHub, Vercel"),
    ],
}

ACT = {
    "kk": {
        "kicker": "Тәжірибе және жоспар",
        "exp_h": "Тағылымдама",
        "jobs": [
            ("Full-Stack Developer Intern, AlfaCenter", "10.06.2026–10.07.2026. Зерттеуге бағытталған бағдарламалық жобалардың frontend және backend бөлігіне қатыстым."),
            ("QA Intern, Umay", "10.06.2026–10.07.2026. Қазақстандық e-commerce платформасының функционалдығын тексеруге қатыстым."),
        ],
        "ach_h": "Жетістіктер",
        "achs": [
            "Елбасы медалі, күміс. «Ел үміті» бағдарламасының белгісі: 14–29 жастағы жастардың өзін-өзі дамытуы, отансүйгіштік және белсенді азаматтық ұстаным.",
            "ICPC, I дәрежелі диплом. Студенттер арасындағы халықаралық командалық бағдарламалау олимпиадасы.",
        ],
        "extra_h": "Сабақтан тыс",
        "extras": [
            "Университеттің футбол командасының ойыншысымын.",
            "Оқу YouTube-арнам бар.",
        ],
        "plans_h": "Оқу және жұмыс жоспары",
        "plans": "Магистратурада оқығым келеді. Бағытты әлі таңдаған жоқпын: ML Engineering және AI Engineering арасында ойланамын. Жұмысқа тұрсам, EdTech саласында оқу өнімдерін жасағым келеді.",
        "hobby_h": "Қызығушылық",
        "hobbies": "Жасанды интеллект, data science, backend және full-stack әзірлеу.",
    },
    "ru": {
        "kicker": "Опыт и планы",
        "exp_h": "Стажировки",
        "jobs": [
            ("Full-Stack Developer Intern, AlfaCenter", "10.06.2026–10.07.2026. Участвовала во frontend и backend исследовательских программных проектов."),
            ("QA Intern, Umay", "10.06.2026–10.07.2026. Проверяла функциональность казахстанской e-commerce платформы."),
        ],
        "ach_h": "Достижения",
        "achs": [
            "Медаль Елбасы, серебро. Знак программы «Ел үміті» для молодёжи 14–29 лет: системное саморазвитие, патриотизм и активная гражданская позиция.",
            "ICPC, диплом I степени. Международная командная олимпиада по программированию среди студентов.",
        ],
        "extra_h": "Вне учёбы",
        "extras": [
            "Играю в футбольной команде университета.",
            "Веду образовательный канал на YouTube.",
        ],
        "plans_h": "Планы на учёбу и работу",
        "plans": "Хочу в магистратуру. Направление ещё не выбрала: думаю между ML Engineering и AI Engineering. Если выйду на работу, хочу делать учебные продукты в EdTech.",
        "hobby_h": "Интересы",
        "hobbies": "Искусственный интеллект, data science, backend и full-stack разработка.",
    },
    "en": {
        "kicker": "Experience and plans",
        "exp_h": "Internships",
        "jobs": [
            ("Full-Stack Developer Intern, AlfaCenter", "10 June 2026 – 10 July 2026. I contributed to the frontend and backend of research-oriented software projects."),
            ("QA Intern, Umay", "10 June 2026 – 10 July 2026. I tested functionality of a Kazakhstan e-commerce platform."),
        ],
        "ach_h": "Achievements",
        "achs": [
            "Elbasy medal, silver. A distinction of the El Úmiti programme for people aged 14–29, aimed at self-development, patriotism, and an active civic stance.",
            "ICPC, first-degree diploma. The international collegiate team programming contest.",
        ],
        "extra_h": "Extracurricular",
        "extras": [
            "I play on the university football team.",
            "I run an educational YouTube channel.",
        ],
        "plans_h": "Study and work plans",
        "plans": "I want to do a master’s degree. I have not chosen the field yet: I am deciding between ML Engineering and AI Engineering. If I take a job, I want to build learning products in EdTech.",
        "hobby_h": "Interests",
        "hobbies": "Artificial intelligence, data science, backend development, and full-stack development.",
    },
}

CONTACT = {
    "kk": {
        "kicker": "Байланыс",
        "intro": "Жазу үшін университет поштасын қолданыңыз. Телефон мен үй мекенжайын жарияламаймын.",
        "full_name": "Толық аты: Таубай Лайла Асылхақызы.",
        "form_h": "Хат жазу",
        "form_note": "Форма хатты тексереді де, пошта бағдарламасын ашады. Сервер хабарламаны сақтамайды. Құпия сөз бен құжат жібермеңіз.",
        "privacy_h": "Құпиялылық",
        "privacy": [
            "Жария: аты-жөнім, KBTU және мектеп туралы мәлімет, жобалар, тағылымдама мерзімі, жетістіктер және жоғарыдағы кәсіби сілтемелер.",
            "Жарияланбайды: баға, студенттік нөмір, телефон, үй мекенжайы, құжат сканы және басқа адамдардың суреті.",
            "Хат формасы хабарламаны дерекқорға жазбайды. Сыртқы сілтемелер тек GitHub, LinkedIn, YouTube, Codeforces, Telegram және менің жобаларыма апарады.",
        ],
    },
    "ru": {
        "kicker": "Контакты",
        "intro": "Пишите на университетскую почту. Телефон и домашний адрес я не публикую.",
        "full_name": "Полное имя: Таубай Лайла Асылхақызы.",
        "form_h": "Написать",
        "form_note": "Форма проверяет поля и открывает почтовую программу. Сервер сообщение не хранит. Не отправляйте пароли и документы.",
        "privacy_h": "Конфиденциальность",
        "privacy": [
            "Публично: имя, учёба в KBTU и школе, проекты, сроки стажировок, достижения и профессиональные ссылки выше.",
            "Не публикуется: оценки, номер студенческого, телефон, домашний адрес, сканы документов и фотографии других людей.",
            "Форма не записывает сообщение в базу. Внешние ссылки ведут только на GitHub, LinkedIn, YouTube, Codeforces, Telegram и мои проекты.",
        ],
    },
    "en": {
        "kicker": "Contact",
        "intro": "Write to the university email. I do not publish a phone number or a home address.",
        "full_name": "Full name: Laila Taubay Assylkhakyzy.",
        "form_h": "Write",
        "form_note": "The form checks the fields and opens an email app. The server does not store the message. Do not send passwords or documents.",
        "privacy_h": "Privacy",
        "privacy": [
            "Public: my name, KBTU and school study, projects, internship dates, achievements, and the professional links above.",
            "Not published: grades, student ID, phone number, home address, scans of documents, and photographs of other people.",
            "The form does not write the message to a database. External links go only to GitHub, LinkedIn, YouTube, Codeforces, Telegram, and my projects.",
        ],
    },
}

LINKS = [
    ("email", "mailto:l_taubay@kbtu.kz", "l_taubay@kbtu.kz"),
    ("GitHub", "https://github.com/Laila0410", "github.com/Laila0410"),
    ("LinkedIn", "https://www.linkedin.com/in/laila-taubay-505905348/", "LinkedIn"),
    ("YouTube", "https://www.youtube.com/@LailaTaubay", "youtube.com/@LailaTaubay"),
    ("Codeforces", "https://codeforces.com/profile/LailaTaubay", "Codeforces"),
    ("Telegram", "https://t.me/lailalandd", "@lailalandd"),
]

DOOR = {
    "title": "Laila Taubay",
    "description": "Personal website of Laila Taubay in Kazakh, Russian, and English.",
    "lines": [
        ("kk", "kk/index.html", "Қазақша", "Жеке сайт"),
        ("ru", "ru/index.html", "Русский", "Личный сайт"),
        ("en", "en/index.html", "English", "Personal site"),
    ],
}
