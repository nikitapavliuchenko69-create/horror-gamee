
"""
╔══════════════════════════════════════════════╗
║     БУДИНОК НА КРАЮ ЗАБУТТЯ                  ║
║     Текстова гра жахів                       ║
╚══════════════════════════════════════════════╝
"""

import time
import sys
import os
import random

class C:
    RED     = "\033[91m"
    DRED    = "\033[31m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    CYAN    = "\033[96m"
    DCYAN   = "\033[36m"
    WHITE   = "\033[97m"
    GRAY    = "\033[90m"
    PURPLE  = "\033[95m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    BLINK   = "\033[5m"
    RESET   = "\033[0m"


def clear():
    os.system("cls" if os.name == "nt" else "clear")

def slow_print(text: str, delay: float = 0.03):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def horror_print(text: str, delay: float = 0.05):
    slow_print(f"{C.DRED}{text}{C.RESET}", delay)

def narrate(text: str, delay: float = 0.025):
    slow_print(f"{C.GRAY}{text}{C.RESET}", delay)

def shout(text: str):
    slow_print(f"{C.RED}{C.BOLD}{text}{C.RESET}", 0.07)

def whisper(text: str):
    slow_print(f"{C.PURPLE}{C.DIM}{text}{C.RESET}", 0.04)

def system_msg(text: str):
    slow_print(f"{C.CYAN}{text}{C.RESET}", 0.02)

def separator():
    print(f"{C.GRAY}{'─' * 50}{C.RESET}")

def pause(seconds: float = 1.5):
    time.sleep(seconds)

def choice_menu(options: list[str]) -> int:
    separator()
    for i, opt in enumerate(options, 1):
        slow_print(f"  {C.YELLOW}[{i}]{C.RESET} {C.WHITE}{opt}{C.RESET}", 0.01)
    separator()
    while True:
        try:
            inp = input(f"{C.DCYAN}> {C.RESET}").strip()
            n = int(inp)
            if 1 <= n <= len(options):
                return n
            else:
                system_msg(f"Введіть число від 1 до {len(options)}.")
        except ValueError:
            system_msg("Будь ласка, введіть число.")

def random_creak():
    creaks = [
        "Десь скрипнула половиця...",
        "З темряви донісся тихий стогін...",
        "Щось холодне торкнулося твого плеча...",
        "Свічка задрижала без жодного вітерцю...",
        "Тіні на стіні ворухнулися самі по собі...",
    ]
    if random.random() < 0.4:
        print()
        whisper(random.choice(creaks))
        pause(0.8)

class GameState:
    def __init__(self):
        self.name = ""
        self.sanity = 100       # 0–100
        self.has_key = False
        self.has_flashlight = False
        self.read_diary = False
        self.visited_basement = False
        self.mirror_broken = False
        self.ending = None

    def lose_sanity(self, amount: int, reason: str = ""):
        self.sanity = max(0, self.sanity - amount)

        if reason:
            slow_print(f"  {C.RED}[-{amount} розуму]{C.RESET} {C.DIM}{reason}{C.RESET}", 0.02)

        if self.sanity <= 20 and self.sanity > 0:
            whisper("Твій розум тріщить по швах...")

        if self.sanity <= 0:
            ending_insanity(self)

    def gain_sanity(self, amount: int):
        self.sanity = min(100, self.sanity + amount)
        slow_print(f"  {C.GREEN}[+{amount} розуму]{C.RESET}", 0.02)

    def show_status(self):
        bar_len = 20
        filled = int(self.sanity / 100 * bar_len)
        color = C.GREEN if self.sanity > 60 else C.YELLOW if self.sanity > 30 else C.RED
        bar = color + "█" * filled + C.GRAY + "░" * (bar_len - filled) + C.RESET
        print(f"\n  {C.GRAY}Розум: [{bar}{C.GRAY}] {color}{self.sanity}%{C.RESET}")
        items = []
        if self.has_key:        items.append("🗝 ключ")
        if self.has_flashlight: items.append("🔦 ліхтарик")
        if self.read_diary:     items.append("📖 щоденник")
        if items:
            print(f"  {C.GRAY}Предмети: {C.DCYAN}{', '.join(items)}{C.RESET}")
        print()


def show_title():
    clear()
    title = r"""
  ╔══════════════════════════════════════════════╗
  ║                                              ║
  ║    Б У Д И Н О К   Н А   К Р А Ю           ║
  ║           З А Б У Т Т Я                     ║
  ║                                              ║
  ║         Текстова гра жахів                   ║
  ╚══════════════════════════════════════════════╝
"""
    slow_print(f"{C.DRED}{title}{C.RESET}", 0.005)
    whisper("  «Деякі будинки народжуються злими...»")
    print()
    pause(1)

# ─── ПРОЛОГ ───────────────────────────────────────────────
def prologue(gs: GameState):
    clear()
    narrate("═" * 50)
    narrate("                  ПРОЛОГ")
    narrate("═" * 50)
    print()
    narrate("Ніч. Осінній дощ б'є по лобовому склу.")
    pause()
    narrate("Твоя машина зламалась посеред нікуди.")
    pause()
    narrate("Єдиний притулок — старий особняк на пагорбі,")
    narrate("що дивиться на тебе порожніми вікнами.")
    pause(1.5)
    random_creak()
    narrate("Місцеві ніколи не говорять про цей будинок.")
    narrate("А ті, хто заходив — не повертались.")
    pause(2)
    print()
    system_msg("Як тебе звати, мандрівнику?")
    while True:
        gs.name = input(f"{C.DCYAN}> {C.RESET}").strip()
        if gs.name:
            break
        system_msg("Введи своє ім'я.")
    print()
    slow_print(f"  {C.WHITE}Отже, {gs.name}...{C.RESET}", 0.06)
    pause()
    horror_print(f"  Ласкаво просимо до «Вілли Мертвих».")
    pause(2)

def scene_entrance(gs: GameState):
    clear()
    gs.show_status()
    shout("[ ВХІДНІ ДВЕРІ ]")
    print()
    narrate("Масивні дубові двері відчиняються самі,")
    narrate("ніби будинок запрошує тебе всередину.")
    pause()
    narrate("У темному холі пахне цвіллю і чимось солодким —")
    narrate("занадто солодким. Як кров.")
    pause()
    random_creak()
    narrate("Перед тобою три напрямки:")
    print()

    choice = choice_menu([
        "Підійти до сходів (другий поверх)",
        "Зайти до вітальні праворуч",
        "Знайти двері до підвалу",
    ])

    if choice == 1:
        scene_second_floor(gs)
    elif choice == 2:
        scene_living_room(gs)
    elif choice == 3:
        scene_basement_door(gs)

def scene_living_room(gs: GameState):
    clear()
    gs.show_status()
    shout("[ ВІТАЛЬНЯ ]")
    print()
    narrate("Величезна кімната вкрита товстим шаром пилу.")
    narrate("На каміні стоять годинники — усі зупинились о 3:17.")
    pause()
    narrate("На дивані — стара лялька. Вона дивиться на тебе.")
    gs.lose_sanity(5, "лялька моргнула")
    pause()
    narrate("На столі лежить розкрита книга і... ліхтарик.")
    print()

    choice = choice_menu([
        "Взяти ліхтарик",
        "Прочитати книгу",
        "Підійти до ляльки ближче",
        "Повернутись до холу",
    ])

    if choice == 1:
        if not gs.has_flashlight:
            gs.has_flashlight = True
            system_msg("Ти підібрав ліхтарик. Темрява більше не така страшна.")
            gs.gain_sanity(5)
        else:
            narrate("Ліхтарик вже в твоїх руках.")
        pause()
        scene_living_room_continue(gs)

    elif choice == 2:
        narrate("Книга написана незнайомою мовою.")
        narrate("Але малюнки зрозумілі — ритуал виклику.")
        narrate("Ти швидко закриваєш її, але образи вже в голові.")
        gs.lose_sanity(15, "побачив те, чого не мав бачити")
        pause()
        scene_living_room_continue(gs)

    elif choice == 3:
        narrate("Ти підходиш ближче...")
        pause()
        horror_print("Лялька повертає голову і відкриває рот.")
        whisper("  «Виходь. Поки не пізно.»")
        gs.lose_sanity(20, "лялька заговорила")
        pause(2)
        scene_living_room_continue(gs)

    elif choice == 4:
        scene_entrance(gs)

def scene_living_room_continue(gs: GameState):
    check_sanity(gs)
    print()
    narrate("Що далі?")
    choice = choice_menu([
        "Піти до каміну",
        "Повернутись до холу",
    ])
    if choice == 1:
        narrate("За камінним екраном ти знаходиш старий ключ.")
        narrate("Іржавий, але цілий.")
        gs.has_key = True
        system_msg("Отримано: 🗝 ключ від підвалу")
        pause()
        scene_entrance(gs)
    else:
        scene_entrance(gs)

def scene_second_floor(gs: GameState):
    clear()
    gs.show_status()
    shout("[ ДРУГИЙ ПОВЕРХ ]")
    print()
    narrate("Сходи стогнуть під кожним кроком.")
    narrate("На стінах — портрети родини. Очі на всіх")
    narrate("начебто слідкують за тобою.")
    gs.lose_sanity(5, "очі на портретах рухаються")
    pause()
    random_creak()
    narrate("Три двері. Одна з них злегка відчинена.")
    print()

    choice = choice_menu([
        "Зайти у відчинену кімнату",
        "Відкрити двері з написом 'НЕ ВХОДИТИ'",
        "Підійти до дзеркала в кінці коридору",
        "Повернутись вниз",
    ])

    if choice == 1:
        scene_open_room(gs)
    elif choice == 2:
        scene_forbidden_room(gs)
    elif choice == 3:
        scene_mirror(gs)
    elif choice == 4:
        scene_entrance(gs)

def scene_open_room(gs: GameState):
    clear()
    gs.show_status()
    shout("[ ДИТЯЧА КІМНАТА ]")
    print()
    narrate("Дитяча кімната. На ліжку — плюшевий ведмідь.")
    narrate("На підлозі крейдою намальовані кола і символи.")
    pause()
    narrate("На тумбочці — щоденник дитини.")
    print()

    choice = choice_menu([
        "Прочитати щоденник",
        "Стерти символи на підлозі",
        "Вийти",
    ])

    if choice == 1:
        gs.read_diary = True
        narrate("«День 1: Вони приходять вночі. Кажуть, що я одна їх чую.»")
        pause()
        narrate("«День 7: Мама плаче. Тато не вірить.»")
        pause()
        horror_print("«День 12: Вони вже всередині. Підвал — це їхні ворота.»")
        pause()
        narrate("«Зупини ритуал. Знищ дзеркало. Інакше ніхто не вийде.»")
        gs.lose_sanity(10, "слова дитини врізались у пам'ять")
        pause(2)
        scene_second_floor(gs)

    elif choice == 2:
        narrate("Ти починаєш стирати символи...")
        pause()
        horror_print("Раптово щось невидиме штовхає тебе до стіни!")
        gs.lose_sanity(20, "невидима сила")
        pause()
        narrate("Символи відновились самі собою.")
        pause()
        scene_second_floor(gs)

    elif choice == 3:
        scene_second_floor(gs)

def scene_forbidden_room(gs: GameState):
    clear()
    gs.show_status()
    shout("[ ЗАБОРОНЕНА КІМНАТА ]")
    print()
    narrate("Двері відчиняються з жахливим скрипом.")
    narrate("Кімната пуста. Майже.")
    pause()
    narrate("На підлозі — пляма. Темно-бура. Велика.")
    pause()
    horror_print("Зі стелі капає щось червоне.")
    gs.lose_sanity(15, "занадто багато крові")
    pause()
    narrate("На стіні подряпинами виведено:")
    pause(0.5)
    horror_print("  «ВІН ВЖЕ ЗНАЄ, ЩО ТИ ТУТ»")
    gs.lose_sanity(20, "послання на стіні")
    pause(2)
    narrate("Ти вибігаєш з кімнати.")
    pause()
    scene_second_floor(gs)

def scene_mirror(gs: GameState):
    clear()
    gs.show_status()
    shout("[ ДЗЕРКАЛО ]")
    print()
    narrate("Велике антикварне дзеркало у важкій рамі.")
    narrate("Ти дивишся у своє відображення...")
    pause()
    narrate("Відображення посміхається. Ти — ні.")
    gs.lose_sanity(15, "відображення живе своїм життям")
    pause()

    if gs.read_diary:
        narrate("Ти пам'ятаєш слова з щоденника:")
        narrate("«Знищ дзеркало.»")
        print()
        choice = choice_menu([
            "Розбити дзеркало (знадобиться щось важке)",
            "Відвернутись і піти",
        ])
        if choice == 1:
            narrate("Ти хапаєш важкий свічник зі стіни...")
            pause()
            shout("УДАР!")
            narrate("Дзеркало розлітається на тисячу осколків.")
            horror_print("З нього вириває крик — нелюдський, тягучий.")
            gs.mirror_broken = True
            gs.lose_sanity(10, "крик з дзеркала")
            gs.gain_sanity(15)  # але відчуття полегшення
            system_msg("Дзеркало знищено. Щось змінилось у будинку...")
            pause(2)
            scene_second_floor(gs)
        else:
            narrate("Ти відвертаєшся. Але відчуваєш погляд у спину.")
            pause()
            scene_second_floor(gs)
    else:
        narrate("Краще б ти не дивився так довго...")
        whisper("  Відображення підморгує.")
        gs.lose_sanity(10, "занадто довго дивився")
        pause()
        choice = choice_menu([
            "Відійти від дзеркала",
            "Торкнутися поверхні",
        ])
        if choice == 1:
            scene_second_floor(gs)
        else:
            narrate("Твоя рука проходить крізь дзеркало!")
            horror_print("Щось ХАПАЄ тебе з іншого боку!")
            gs.lose_sanity(25, "контакт з тим, що за дзеркалом")
            pause(1.5)
            narrate("Якимось чином ти вириваєшся.")
            pause()
            scene_second_floor(gs)


def scene_basement_door(gs: GameState):
    clear()
    gs.show_status()
    shout("[ ДВЕРІ ДО ПІДВАЛУ ]")
    print()
    narrate("Металеві двері в підлозі. Замкнені на важкий замок.")
    narrate("З-під них тягне холодом і чимось гнилим.")
    pause()
    random_creak()

    if not gs.has_key:
        narrate("Двері замкнені. Тобі потрібен ключ.")
        pause()
        choice = choice_menu([
            "Пошукати ключ в іншому місці",
            "Спробувати вибити двері",
        ])
        if choice == 1:
            scene_entrance(gs)
        else:
            narrate("Ти навалюєшся на двері...")
            pause()
            horror_print("Двері не піддаються, але щось за ними")
            horror_print("починає НАВАЛЮВАТИСЬ З ІНШОГО БОКУ.")
            gs.lose_sanity(20, "воно відчуло тебе")
            pause()
            scene_entrance(gs)
    else:
        narrate("Ключ підходить. Замок клацає.")
        pause()
        horror_print("З темряви внизу дихає щось давнє.")
        print()
        choice = choice_menu([
            "Спуститись у підвал",
            "Залишити двері і піти",
        ])
        if choice == 1:
            scene_basement(gs)
        else:
            narrate("Ти зачиняєш двері назад. Але відчуваєш —")
            narrate("воно вже знає, де ти.")
            gs.lose_sanity(10, "відступив, але не втік")
            pause()
            scene_entrance(gs)

def scene_basement(gs: GameState):
    clear()
    gs.show_status()
    shout("[ ПІДВАЛ ]")
    print()

    if not gs.has_flashlight:
        narrate("Абсолютна темрява. Ти нічого не бачиш.")
        narrate("Щось рухається поруч.")
        horror_print("Ти відчуваєш подих на шиї.")
        gs.lose_sanity(30, "темрява і щось в ній")
        pause(2)
        narrate("Ти панічно видираєшся назад.")
        scene_entrance(gs)
        return

    gs.visited_basement = True
    narrate("Ліхтарик розрізає темряву.")
    narrate("Підвал великий. Кам'яні стіни. Стара піч.")
    pause()
    narrate("В центрі — пентаграма, намальована чимось темним.")
    narrate("Навколо неї — п'ять чорних свічок. Всі горять.")
    gs.lose_sanity(15, "активний ритуал")
    pause()
    horror_print("В кутку ти бачиш ПОСТАТЬ.")
    pause()
    horror_print("Вона повільно обертається...")
    pause(2)

    scene_final_confrontation(gs)

def scene_final_confrontation(gs: GameState):
    clear()
    gs.show_status()
    shout("[ ЗУСТРІЧ ]")
    print()

    narrate("Постать — висока, одягнена в чорне.")
    narrate("Обличчя не видно. Але ти відчуваєш —")
    horror_print("воно посміхається.")
    pause(2)
    whisper("  «Ти прийшов завершити ритуал... або зупинити?»")
    pause()
    whisper("  «Вибір вже зроблено. Ти просто ще не знаєш.»")
    pause(2)
    gs.lose_sanity(10, "його голос розриває свідомість")
    print()

    options = []
    option_map = {}

    if gs.mirror_broken:
        options.append("Нагадати йому — дзеркало знищено")
        option_map[len(options)] = "mirror"

    if gs.read_diary:
        options.append("Використати знання з щоденника — загасити свічки")
        option_map[len(options)] = "diary"

    options.append("Накинутись на постать фізично")
    option_map[len(options)] = "fight"

    options.append("Бігти назовні з усіх сил")
    option_map[len(options)] = "run"

    options.append("Здатись і прийняти долю")
    option_map[len(options)] = "surrender"

    choice = choice_menu(options)
    action = option_map[choice]

    if action == "mirror":
        ending_good(gs)
    elif action == "diary":
        ending_ritual(gs)
    elif action == "fight":
        ending_fight(gs)
    elif action == "run":
        ending_run(gs)
    elif action == "surrender":
        ending_surrender(gs)

def ending_good(gs: GameState):
    clear()
    shout("═" * 50)
    slow_print(f"\n{C.GREEN}{C.BOLD}  КІНЦІВКА: ПЕРЕМОЖЕЦЬ{C.RESET}\n", 0.05)
    shout("═" * 50)
    print()
    narrate("— Дзеркало знищено. Твій зв'язок з цим світом")
    narrate("  розірвано, — говориш ти твердо.")
    pause()
    horror_print("Постать завмирає.")
    pause()
    narrate("Свічки гаснуть одна за одною.")
    narrate("Темрява розсіюється.")
    pause()
    horror_print("Крик — і постать розчиняється в повітрі.")
    pause(2)
    narrate("Ти виходиш з будинку на світанку.")
    narrate("Дощ закінчився. Птахи співають.")
    pause()
    slow_print(f"\n{C.GREEN}  {gs.name} вижив і перемоглий.{C.RESET}\n", 0.04)
    print(f"  {C.CYAN}Залишилось розуму: {gs.sanity}%{C.RESET}")
    print_credits()

def ending_ritual(gs: GameState):
    clear()
    shout("═" * 50)
    slow_print(f"\n{C.YELLOW}{C.BOLD}  КІНЦІВКА: РИТУАЛ ЗУПИНЕНО{C.RESET}\n", 0.05)
    shout("═" * 50)
    print()
    narrate("Ти згадуєш слова з щоденника і кидаєшся")
    narrate("гасити свічки одну за одною...")
    pause()
    horror_print("Постать кричить і рухається до тебе!")
    pause()
    narrate("Остання свічка. Твоя рука тремтить.")
    pause(2)
    narrate("Ти гасиш її.")
    pause()
    shout("ТЬМА. ТИША.")
    pause(2)
    narrate("Ти прокидаєшся біля своєї машини на дорозі.")
    narrate("Будинку на пагорбі — немає.")
    narrate("Тільки порожній схил і ранковий туман.")
    print()
    slow_print(f"\n{C.YELLOW}  {gs.name} розірвав ланцюг.{C.RESET}\n", 0.04)
    print(f"  {C.CYAN}Залишилось розуму: {gs.sanity}%{C.RESET}")
    print_credits()

def ending_fight(gs: GameState):
    clear()
    shout("═" * 50)
    slow_print(f"\n{C.RED}{C.BOLD}  КІНЦІВКА: ХОРОБРИЙ ДУРЕНЬ{C.RESET}\n", 0.05)
    shout("═" * 50)
    print()
    narrate("Ти кидаєшся вперед з криком!")
    pause()
    horror_print("Твої руки проходять крізь постать, як крізь туман.")
    pause()
    narrate("Холод. Неймовірний холод.")
    pause()
    horror_print("«Наївний...» — шепоче воно.")
    pause(2)
    narrate("Ти прокидаєшся на підлозі підвалу.")
    narrate("Свічки горять яскравіше. Ритуал продовжується.")
    narrate("Але тепер ти — його частина.")
    print()
    slow_print(f"\n{C.RED}  {gs.name} став частиною будинку.{C.RESET}\n", 0.04)
    print(f"  {C.GRAY}Наступному гостю буде ще страшніше.{C.RESET}")
    print_credits()

def ending_run(gs: GameState):
    clear()
    shout("═" * 50)
    slow_print(f"\n{C.CYAN}{C.BOLD}  КІНЦІВКА: ВТЕЧА{C.RESET}\n", 0.05)
    shout("═" * 50)
    print()
    narrate("Ти розвертаєшся і біжиш!")
    pause()
    narrate("Сходами вгору, через хол, до дверей—")
    pause()
    horror_print("Двері замкнені.")
    pause(2)
    narrate("Ти б'єш кулаками. Кричиш.")
    pause()
    horror_print("З підвалу лунають кроки. Повільні. Впевнені.")
    pause()
    narrate("Щось каже тобі: воно не поспішає.")
    pause()

    if gs.sanity > 50:
        narrate("Але твій розум ще ясний!")
        narrate("Ти знаходиш вікно і вистрибуєш у ніч.")
        narrate("Падіння. Біль. Земля.")
        pause()
        narrate("Ти живий. Ти біжиш. Ти вільний.")
        print()
        slow_print(f"\n{C.CYAN}  {gs.name} вижив — ледь-ледь.{C.RESET}\n", 0.04)
    else:
        narrate("Твій розум зломлений. Ноги не слухаються.")
        pause()
        horror_print("Кроки зупиняються за твоєю спиною.")
        pause(2)
        whisper("  Більше ніхто не чув про " + gs.name + ".")
        print()
        slow_print(f"\n{C.RED}  {gs.name} зник безвісти.{C.RESET}\n", 0.04)
    print_credits()

def ending_surrender(gs: GameState):
    clear()
    shout("═" * 50)
    slow_print(f"\n{C.PURPLE}{C.BOLD}  КІНЦІВКА: ПРИЙНЯТТЯ{C.RESET}\n", 0.05)
    shout("═" * 50)
    print()
    narrate("Ти опускаєш руки. Закриваєш очі.")
    pause()
    whisper("  «Нарешті...» — шепоче постать.")
    pause(2)
    narrate("Холод огортає тебе, як ковдра.")
    narrate("Дивно... він не такий страшний, як здавалось.")
    pause()
    horror_print("Ти більше не відчуваєш страху.")
    pause()
    narrate("Ти більше нічого не відчуваєш.")
    pause(2)
    whisper("  Будинок отримав нового мешканця.")
    print()
    slow_print(f"\n{C.PURPLE}  {gs.name} знайшов вічний спокій.{C.RESET}\n", 0.04)
    print(f"  {C.GRAY}Або те, що вважають спокоєм тут.{C.RESET}")
    print_credits()

def ending_insanity(gs: GameState):
    clear()
    shout("═" * 50)
    slow_print(f"\n{C.RED}{C.BLINK}{C.BOLD}  КІНЦІВКА: БЕЗУМСТВО{C.RESET}\n", 0.05)
    shout("═" * 50)
    print()
    narrate("Розум не витримав.")
    pause()
    horror_print("Реальність розплавилась.")
    pause()
    slow_print(f"{C.DRED}", 0)
    for _ in range(5):
        words = ["стіни дихають", "обличчя скрізь", "вони дивляться",
                 "не виходь", "ти вже мертвий", "ЦЕ НЕ СОН"]
        print("  " + random.choice(words).upper())
        time.sleep(0.3)
    print(C.RESET)
    pause()
    whisper("  " + gs.name + " сидить у кутку підвалу і посміхається.")
    whisper("  Він дуже щасливий.")
    whisper("  Він ніколи не виходить.")
    print()
    slow_print(f"\n{C.RED}  Розум {gs.name} розпався.{C.RESET}\n", 0.04)
    print_credits()
    sys.exit()

def print_credits():
    print()
    separator()
    slow_print(f"{C.GRAY}         КІНЕЦЬ{C.RESET}", 0.05)
    separator()
    print()
    slow_print(f"{C.DIM}  Дякую за гру. Якщо вижив — вітаємо.{C.RESET}", 0.02)
    slow_print(f"{C.DIM}  Якщо ні — це також нормально.{C.RESET}", 0.02)
    print()
    slow_print(f"{C.GRAY}  «Будинок на краю забуття» — завжди чекає.{C.RESET}", 0.02)
    print()

def check_sanity(gs: GameState):
    if gs.ending == "insanity" or gs.sanity == 0:
        ending_insanity(gs)
        sys.exit(0)

def main():
    gs = GameState()

    show_title()

    print(f"  {C.WHITE}Натисни Enter, щоб почати...{C.RESET}", end="")
    input()

    prologue(gs)
    check_sanity(gs)

    scene_entrance(gs)
    check_sanity(gs)

    
    print()
    narrate("Ти стоїш у холі. Будинок чекає.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{C.GRAY}  Ти втік... цього разу.{C.RESET}\n")
        sys.exit(0)
