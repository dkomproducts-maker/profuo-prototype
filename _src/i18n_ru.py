"""Russian text for the Profuo prototype. build.py writes the English screens, then translates every piece of
visible text through this file into ../ru/. A piece with no translation is reported, so nothing stays in English
by accident. Add new English text here whenever build.py gains a new string."""
import re, html

NAMES = {
    "Farrukh Rahimov": "Фаррух Рахимов", "Jamshed Saidov": "Джамшед Саидов", "Sitora Karimova": "Ситора Каримова",
    "Bahrom Nazarov": "Бахром Назаров", "Daler Mirzoev": "Далер Мирзоев", "Rustam Hakimov": "Рустам Хакимов",
    "Anvar Sharipov": "Анвар Шарипов", "Ismoil Kurbonov": "Исмоил Курбонов", "Firuz Azizov": "Фируз Азизов",
    "Komron Yusupov": "Комрон Юсупов", "Parviz Odinaev": "Парвиз Одинаев", "Umed Sattorov": "Умед Сатторов",
    "Farid Somonov": "Фарид Сомонов", "Somon Mebel": "Сомон Мебель",
}

T = {
    # navigation and common
    "← All screens": "← Все экраны", "Home": "Главная", "Projects": "Проекты", "People": "Люди", "Reports": "Отчёты",
    "Back": "Назад", "Settings": "Настройки", "Search": "Поиск", "Close": "Закрыть", "Edit": "Изменить",
    "Save": "Сохранить", "Saved": "Сохранено", "All": "Все", "Total": "Итого", "Yes": "Да", "None": "Нет",
    "Add": "Добавить", "Optional": "Необязательно", "Later": "Позже", "Waiting": "Ожидает", "waiting": "ожидает",
    "TJS": "смн", "Income": "Доход", "Expenses": "Расходы", "Expense": "Расход", "Profit": "Прибыль",
    "Manager": "Менеджер", "Managers": "Менеджеры", "Worker": "Работник", "Workers": "Работники",
    "Project": "Проект", "Client": "Клиент", "Date": "Дата", "Note": "Заметка", "Name": "Название",
    "Status": "Статус", "Active": "В работе", "Closed": "Закрыт", "Amount": "Сумма", "Team": "Команда",
    "Owner": "Владелец", "owner": "владелец", "Period": "Период", "Filter": "Фильтр", "Entries": "Записи",
    "Entry": "Запись", "Language": "Язык", "Phone": "Телефон", "Role": "Роль", "Password": "Пароль",
    # welcome and sign in
    "Welcome": "Приветствие", "See the profit of every project and every manager.": "Прибыль по каждому проекту и каждому менеджеру.",
    "Continue": "Продолжить", "Sign in": "Войти",
    "Your account is created by the owner of your business.": "Учётную запись создаёт владелец вашего бизнеса.",
    "Phone number": "Номер телефона",
    "Forgot your password? Ask the owner to reset it in Users and roles.": "Забыли пароль? Попросите владельца сбросить его в разделе «Пользователи и роли».",
    "Demo: sign in as a manager": "Демо: войти как менеджер",
    # period
    "This month": "Этот месяц", "Last month": "Прошлый месяц", "This quarter": "Этот квартал", "This year": "Этот год",
    "Custom dates": "Свои даты", "Choose ›": "Выбрать ›", "1–31 Dec 2026": "1–31 дек 2026", "1–30 Nov 2026": "1–30 ноя 2026",
    "Oct–Dec 2026": "окт–дек 2026", "December 2026 ▾": "Декабрь 2026 ▾",
    # home
    "Home (owner)": "Главная (владелец)", "Home (manager)": "Главная (менеджер)", "Profit this month": "Прибыль за месяц",
    "By manager": "По менеджерам", "Needs attention": "Требует внимания", "Latest entries": "Последние записи",
    "expenses above income so far": "расходы пока больше доходов", "Wages still to pay": "Зарплата к выплате",
    "2 entries not sent yet": "2 записи ещё не отправлены", "Saved on this phone": "Сохранено на телефоне",
    "will send when online": "отправится при подключении", "Add entry": "Добавить запись",
    "Company, no manager": "Компания, без менеджера",
    "Rent, electricity and other shared costs": "Аренда, электричество и другие общие расходы",
    "My profit this month": "Моя прибыль за месяц",
    "You see only your own projects and workers. The owner sees everything.": "Вы видите только свои проекты и работников. Владелец видит всё.",
    "My projects": "Мои проекты", "My team": "Моя команда",
    # projects
    "All managers": "Все менеджеры", "not started": "не начат",
    "Sorted by profit, highest first.": "Отсортировано по прибыли, сначала самые прибыльные.",
    "New project": "Новый проект", "Projects, closed": "Проекты, закрытые", "Projects, empty": "Проекты, пусто",
    "No projects yet": "Проектов пока нет",
    "A project is one order or job. Add the first one, then record what you spend and earn on it.": "Проект — это один заказ или работа. Добавьте первый и записывайте по нему расходы и доходы.",
    "Add the first project": "Добавить первый проект", "Edit project": "Изменить проект",
    "Profit so far": "Прибыль на сегодня", "Agreed price": "Цена по договору", "Received from client": "Получено от клиента",
    "Client still owes": "Клиент ещё должен", "No entries yet": "Записей пока нет",
    "Record the first expense or client payment for this project.": "Запишите первый расход или оплату клиента по этому проекту.",
    "For example: Kitchen set, Rudaki 45": "Например: Кухня, Рудаки 45", "Agreed price, TJS": "Цена по договору, смн",
    "Start date": "Дата начала",
    "Opened from an existing project, this screen shows its values and a Close project button.": "Если открыть из существующего проекта, экран показывает его данные и кнопку «Закрыть проект».",
    "Save project": "Сохранить проект", "Project saved": "Проект сохранён", "New or edit project": "Новый проект или изменение",
    # entries
    "New entry": "Новая запись", "Materials": "Материалы", "Wages": "Зарплата", "Transport": "Транспорт",
    "Tools": "Инструменты", "Rent": "Аренда", "Other": "Прочее", "Client payment": "Оплата клиента",
    "Other income": "Прочий доход", "No project (general)": "Без проекта (общее)", "No project": "Без проекта",
    "Not set": "Не указан", "Receipt photo": "Фото чека",
    "Choosing a worker with the Wages category adds this amount to what the worker has earned.": "Если выбрать работника и категорию «Зарплата», сумма добавится к заработку работника.",
    "Use Other income for small sales such as leftover material.": "«Прочий доход» — для мелких продаж, например остатков материала.",
    "Save expense": "Сохранить расход", "Save income": "Сохранить доход", "Record": "История",
    "Entered by": "Кто внёс", "Entered on": "Когда внесено", "Sent to server": "Отправлено на сервер",
    "Edits and deletions are kept in a history the owner can see.": "Изменения и удаления сохраняются в истории, которую видит владелец.",
    "Delete entry": "Удалить запись", "Entry deleted": "Запись удалена", "Entry detail": "Запись подробно",
    "All entries": "Все записи",
    # managers
    "Profit by manager": "Прибыль по менеджерам",
    "Each manager’s profit is the income minus the expenses of their projects, plus any general expenses recorded under their name.": "Прибыль менеджера — это доходы минус расходы его проектов и общие расходы, записанные на него.",
    "General expenses, no project": "Общие расходы, без проекта",
    # people and pay
    "People and pay": "Люди и зарплата", "Add worker": "Добавить работника", "Earned in December": "Заработано в декабре",
    "Advances and paid": "Авансы и выплаты", "Still to pay": "К выплате", "Per piece": "Сдельно", "Per day": "За день",
    "Fixed monthly": "Оклад", "no advance": "без аванса", "to pay": "к выплате",
    "advance not yet earned": "аванс ещё не отработан", "rate set per job": "ставка по каждой работе",
    "Wages become an expense of the project when the work is recorded. Advances and payouts only change what is still to pay.": "Зарплата становится расходом проекта, когда записана работа. Авансы и выплаты меняют только сумму к выплате.",
    "Edit worker": "Изменить работника", "Earned": "Заработано", "Advance not earned": "Аванс не отработан",
    "Record work": "Записать работу", "Give advance": "Выдать аванс", "Pay wages": "Выплатить зарплату",
    "Work recorded": "Записанная работа", "Advances and payouts": "Авансы и выплаты",
    "No work recorded this month.": "В этом месяце работа не записана.", "Nothing paid this month.": "В этом месяце выплат не было.",
    "Advance": "Аванс", "Wages paid": "Зарплата выплачена", "New worker": "Новый работник", "Full name": "Имя и фамилия",
    "Name and surname": "Имя и фамилия", "Pay type": "Тип оплаты", "Rate, TJS": "Ставка, смн",
    "For example 300": "Например 300",
    "Workers do not sign in. Their manager records their work and pay.": "Работники не входят в приложение. Их работу и оплату записывает менеджер.",
    "Save worker": "Сохранить работника", "Worker saved": "Работник сохранён", "New or edit worker": "Новый работник или изменение",
    "Days or pieces": "Дни или штуки", "Wages for this work": "Зарплата за эту работу",
    "Saving adds a Wages expense of this amount to the project and to what the worker has earned.": "При сохранении эта сумма добавится в расходы проекта (категория «Зарплата») и в заработок работника.",
    "Save work": "Сохранить работу", "Work saved": "Работа сохранена", "Pay worker": "Выплата работнику",
    "Pay worker or give advance": "Выплата или аванс работнику",
    "A payout lowers what is still to pay. It does not add a new expense.": "Выплата уменьшает сумму к выплате. Новый расход не создаётся.",
    "An advance is money given before the work is recorded. It is taken off later wages.": "Аванс — деньги, выданные до записи работы. Он вычитается из будущей зарплаты.",
    "Save payment": "Сохранить выплату", "Payment saved": "Выплата сохранена",
    # reports
    "Profit by project": "Прибыль по проектам", "Income, expenses and profit for each project": "Доходы, расходы и прибыль по каждому проекту",
    "Each manager’s own figures": "Показатели каждого менеджера", "Expenses by category": "Расходы по категориям",
    "Where the money goes": "Куда уходят деньги", "Wages sheet": "Ведомость зарплаты",
    "Earned, advances and still to pay per worker": "Заработано, авансы и к выплате по каждому работнику",
    "Every income and expense in date order": "Все доходы и расходы по датам",
    "PDF saved to Files": "PDF сохранён в Файлы", "Excel file saved to Files": "Файл Excel сохранён в Файлы",
    "General, no project": "Общее, без проекта", "Paid": "Выплачено", "To pay": "К выплате", "Report": "Отчёт",
    "profit by project": "прибыль по проектам", "expenses by category": "расходы по категориям", "wages sheet": "ведомость зарплаты",
    # settings
    "Business name, currency": "Название, валюта", "Set up": "Настройка", "Users and roles": "Пользователи и роли",
    "Owner and 3 managers": "Владелец и 3 менеджера", "Categories": "Категории", "6 expense, 2 income": "6 расходных, 2 доходных",
    "Modules": "Модули", "Switch parts of the app on or off": "Включение и отключение частей приложения",
    "This phone": "Этот телефон", "Sending and offline": "Отправка и работа без сети", "2 entries waiting": "2 записи ожидают",
    "Sign out": "Выйти", "a Tidycedar app": "приложение Tidycedar", "Business": "Бизнес", "Business name": "Название бизнеса",
    "Currency": "Валюта", "TJS, somoni": "TJS, сомони", "UZS, sum": "UZS, сум", "KZT, tenge": "KZT, тенге",
    "USD, dollar": "USD, доллар", "Month starts on day": "Месяц начинается с числа",
    "One business uses one currency. Changing it does not convert amounts already entered.": "У одного бизнеса одна валюта. При смене уже введённые суммы не пересчитываются.",
    "Business settings": "Настройки бизнеса", "sees everything": "видит всё",
    "own projects and workers": "свои проекты и работники", "Add user": "Добавить пользователя",
    "sees and edits everything.": "видит и меняет всё.",
    "sees and edits only their own projects, entries and workers. Workers do not sign in.": "видит и меняет только свои проекты, записи и работников. Работники не входят в приложение.",
    "New user": "Новый пользователь", "Set a first password": "Задайте первый пароль",
    "Give the phone number and password to the person. They can change the password after signing in. Opened for an existing user, this screen also has Reset password and Remove access.": "Передайте человеку номер телефона и пароль. После входа он сможет сменить пароль. Для существующего пользователя на этом экране есть также «Сбросить пароль» и «Закрыть доступ».",
    "Save user": "Сохранить пользователя", "User saved": "Пользователь сохранён", "New or edit user": "Новый пользователь или изменение",
    "Expense categories": "Категории расходов", "Income categories": "Категории доходов", "+ Add category": "+ Добавить категорию",
    "Wages and Client payment cannot be removed: the pay and client figures depend on them.": "«Зарплата» и «Оплата клиента» нельзя удалить: от них зависят расчёты зарплаты и клиентов.",
    "Income, expenses and profit per project": "Доходы, расходы и прибыль по проектам",
    "Separate figures and access for each manager": "Отдельные показатели и доступ для каждого менеджера",
    "Workers and pay": "Работники и зарплата", "Work records, advances and wages": "Записи работы, авансы и зарплата",
    "Client balances": "Расчёты с клиентами", "Agreed price and what each client still owes": "Цена по договору и долг каждого клиента",
    "Stock": "Склад", "Materials in the workshop": "Материалы в цеху", "Customer debts": "Долги покупателей",
    "Sales on credit, without interest": "Продажи в долг, без процентов", "In use": "Используются", "Not built yet": "Пока не сделано",
    "Switching a module off hides its screens and fields. The data is kept.": "При отключении модуля его экраны и поля скрываются. Данные сохраняются.",
    "Each user chooses their own language. Category and project names stay as they were typed.": "Каждый пользователь выбирает свой язык. Названия категорий и проектов остаются такими, как их ввели.",
    # sending and states
    "Glue and screws": "Клей и саморезы", "Taxi to supplier": "Такси к поставщику",
    "No internet connection. You can keep adding entries; they are saved on this phone.": "Нет интернета. Можно продолжать добавлять записи: они сохраняются на телефоне.",
    "Try now": "Отправить сейчас", "Still offline. Will retry by itself.": "Сети всё ещё нет. Повторит само.",
    "Last sent: today, 14:05. Entries are sent in the order they were made. The totals on other phones change only after sending.": "Последняя отправка: сегодня, 14:05. Записи отправляются в порядке создания. Итоги на других телефонах меняются только после отправки.",
    "Waiting to be sent": "Ожидают отправки", "State": "Состояние", "loading": "загрузка", "error": "ошибка",
    "Could not load": "Не удалось загрузить",
    "Check the internet connection. What you saved on this phone is safe.": "Проверьте интернет. То, что вы сохранили на телефоне, в безопасности.",
    "Try again": "Повторить",
    # board
    "App prototype": "Прототип приложения", "Start the prototype →": "Открыть прототип →",
    "Owner: home and managers": "Владелец: главная и менеджеры", "Manager’s view": "Вид менеджера", "States": "Состояния",
    "Sample data: an invented furniture workshop, December 2026, amounts in somoni. Fonts load from Google Fonts, so the first open needs an internet connection. Screens and data are generated by": "Данные условные: вымышленный мебельный цех, декабрь 2026, суммы в сомони. Шрифты загружаются из Google Fonts, поэтому при первом открытии нужен интернет. Экраны и данные создаёт",
    "; the screen list and build notes are in": "; список экранов и заметки для разработки — в",
    # sample projects and notes
    "Kitchen set, Rudaki 45": "Кухня, Рудаки 45", "Wardrobes, Hotel Sarez": "Шкафы, отель «Сарез»",
    "Bedroom set, Somoni St": "Спальня, ул. Сомони", "TV wall, Zarafshon": "ТВ-стенка, Зарафшон",
    "Reception desk, clinic": "Стойка ресепшн, клиника", "School cabinets ×40": "Школьные шкафы ×40",
    "Café tables ×16": "Столы для кафе ×16", "Shop shelving": "Стеллажи для магазина", "Office doors ×24": "Офисные двери ×24",
    "Advance from client": "Аванс от клиента", "MDF boards ×22": "Плиты МДФ ×22", "Delivery van": "Доставка, фургон",
    "Cutting and edging": "Раскрой и кромка", "Second payment from client": "Вторая оплата от клиента",
    "Fittings and handles": "Фурнитура и ручки", "Leftover board sold": "Продан остаток плиты",
    "Laminated boards ×60": "Ламинированные плиты ×60", "Mirrors ×12": "Зеркала ×12", "Two van trips": "Два рейса фургона",
    "Offcuts sold": "Проданы обрезки", "Boards and veneer": "Плиты и шпон", "Final payment": "Окончательная оплата",
    "Boards and LED strip": "Плиты и LED-лента", "Full payment": "Полная оплата", "Boards and laminate": "Плиты и ламинат",
    "Stone top": "Каменная столешница", "Delivery": "Доставка", "Laminated boards ×90": "Ламинированные плиты ×90",
    "Locks ×40": "Замки ×40", "Cutting, 40 cabinets": "Раскрой, 40 шкафов", "Leftover laminate sold": "Продан остаток ламината",
    "Metal frames and boards": "Металлокаркасы и плиты", "Door blanks ×24": "Дверные полотна ×24",
    "Hinges and locks": "Петли и замки", "Painting, 24 doors": "Покраска, 24 двери",
    "Rework after measuring error": "Переделка из-за ошибки замера", "Saw blades": "Пильные диски", "Drill set": "Набор свёрл",
    "Workshop rent, December": "Аренда цеха, декабрь", "Electricity": "Электричество", "Assembly": "Сборка",
}
KEEP = {"Profuo", "Profuo 1.0", "English", "PDF", "Excel", "password", "_src/build.py", "../screens.md", "."}

for en, ru in NAMES.items():
    T[en] = ru
    T[en.split()[0]] = ru.split()[0]
    T["".join(x[0] for x in en.split()[:2]).upper()] = "".join(x[0] for x in ru.split()[:2]).upper()

def pl(n, one, few, many):
    n = int(n)
    if n % 10 == 1 and n % 100 != 11:
        return one
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return few
    return many

NUM = r"[\d  ]+"
PATTERNS = [
    (rf"^(\d+) Dec$", lambda m: f"{m[1]} дек"),
    (rf"^(\d+) Dec 2026$", lambda m: f"{m[1]} дек 2026"),
    (rf"^(\d+) Dec, (\d+:\d+)$", lambda m: f"{m[1]} дек, {m[2]}"),
    (rf"^Today, (\d+) Dec$", lambda m: f"Сегодня, {m[1]} дек"),
    (rf"^since (\d+) Dec$", lambda m: f"с {m[1]} дек"),
    (rf"^(\d+) entries$", lambda m: f"{m[1]} {pl(m[1], 'запись', 'записи', 'записей')}"),
    (rf"^(\d+) active projects$", lambda m: f"{m[1]} {pl(m[1], 'проект в работе', 'проекта в работе', 'проектов в работе')}"),
    (rf"^(\d+) workers$", lambda m: f"{m[1]} {pl(m[1], 'работник', 'работника', 'работников')}"),
    (rf"^of ({NUM})$", lambda m: f"из {m[1]}"),
    (rf"^({NUM}) in$", lambda m: f"доход {m[1]}"),
    (rf"^advance ({NUM})$", lambda m: f"аванс {m[1]}"),
    (rf"^still to pay ({NUM})$", lambda m: f"к выплате {m[1]}"),
    (rf"^({NUM}) TJS a day$", lambda m: f"{m[1]} смн в день"),
    (rf"^({NUM}) TJS a month$", lambda m: f"{m[1]} смн в месяц"),
    (rf"^Total expenses: ({NUM}) TJS\.$", lambda m: f"Всего расходов: {m[1]} смн."),
    (rf"^(.+), (\d+) days$", lambda m: f"{tr(m[1])}, {m[2]} дн."),
    (rf"^Hanging doors$", lambda m: "Навеска дверей"),
    (rf"^(.+)’s team$", lambda m: f"Команда: {tr(m[1])}"),
    (rf"^(.+)’s figures$", lambda m: f"{tr(m[1])}: показатели"),
    (rf"^Clickable prototype with sample data\. (\d+) screens; (\d+) shown here, the rest are reached by tapping\.$",
     lambda m: f"Кликабельный прототип с условными данными. Экранов: {m[1]}; здесь показано {m[2]}, остальные открываются по нажатию."),
]
PLAIN = re.compile(r"^[\d\s +−\-–%.,:/×▾✓›←→●▮·()]*$")
MISSING = set()

def tr(s):
    """Translate one piece of visible text."""
    if s in T:
        return T[s]
    if s in KEEP or PLAIN.match(s) or not re.search(r"[A-Za-z]", s):
        return s
    if s.endswith(" ›"):
        return tr(s[:-2]) + " ›"
    if s.endswith(" ·"):
        return tr(s[:-2]) + " ·"
    if s.startswith("· "):
        return "· " + tr(s[2:])
    if " · " in s:
        return " · ".join(tr(p) for p in s.split(" · "))
    for pat, fn in PATTERNS:
        m = re.match(pat, s)
        if m:
            return fn(m)
    MISSING.add(s)
    return s

ATTRS = ("placeholder", "aria-label", "title", "data-toast", "data-label-expense", "data-label-income")

def translate_html(doc):
    out = []
    for tok in re.split(r"(<[^>]+>)", doc):
        if tok.startswith("<"):
            def attr(m):
                return f'{m[1]}="{html.escape(tr(html.unescape(m[2])))}"'
            tok = re.sub(r'\b(%s)="([^"]*)"' % "|".join(ATTRS), attr, tok)
            if tok.startswith("<input") and 'type="text"' in tok:
                tok = re.sub(r'\b(value)="([^"]*)"', attr, tok)
            out.append(tok)
            continue
        core = " ".join(html.unescape(tok).split())
        if not core:
            out.append(tok)
            continue
        lead = tok[: len(tok) - len(tok.lstrip())]
        trail = tok[len(tok.rstrip()):]
        out.append(lead + html.escape(tr(core), quote=False) + trail)
    return "".join(out).replace('<html lang="en">', '<html lang="ru">')
