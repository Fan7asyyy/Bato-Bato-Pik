# =========================================================
# BATO-BATO PIK
# =========================================================

import cv2
import mediapipe as mp
import time
from collections import deque
import random
import numpy as np
import os
from PIL import ImageFont, ImageDraw, Image
import pygame

# =========================================================
# INITIALIZE AUDIO ENGINE (PYGAME)
# =========================================================

pygame.mixer.init()

try:
    pygame.mixer.music.load("the_whole_other.mp3")
    pygame.mixer.music.play(-1)
    sound_active = True
except Exception as e:
    print(f"WARNING: Could not load the_whole_other.mp3! Error: {e}")
    sound_active = False

# =========================================================
# CAMERA
# =========================================================

cap = None

# =========================================================
# LOAD VIDEO BACKGROUNDS
# =========================================================

bg_endless = cv2.VideoCapture(
    "bato_bato_pik_bg_endless.mp4"
)

bg_first_to_10 = cv2.VideoCapture(
    "bato_bato_pik_bg_first_to_5.mp4"
)

if not bg_endless.isOpened():
    print("ERROR: bato_bato_pik_bg_endless.mp4 not found!")
    exit()

if not bg_first_to_10.isOpened():
    print("ERROR: bato_bato_pik_bg_first_to_5.mp4 not found!")
    exit()

bg_video = bg_endless

# =========================================================
# LOAD MAIN MENU
# =========================================================

main_menu = cv2.imread("main_menu.png")

if main_menu is None:
    print("ERROR: main_menu.png not found!")
    exit()

main_menu = cv2.resize(main_menu, (1280, 720))

# =========================================================
# LOAD INSTRUCTIONS MENU
# =========================================================

instructions_menu = cv2.imread(
    "instructions.png",
    cv2.IMREAD_UNCHANGED
)

if instructions_menu is None:
    print("ERROR: instructions.png not found!")
    exit()

instructions_menu = cv2.resize(
    instructions_menu,
    (1280, 720)
)

# =========================================================
# LOAD GAME MODE MENU
# =========================================================

gamemode_menu = cv2.imread(
    "select_a_gamemode.png"
)

if gamemode_menu is None:
    print("ERROR: select_a_gamemode.png not found!")
    exit()

gamemode_menu = cv2.resize(
    gamemode_menu,
    (1280, 720)
)

# =========================================================
# START BUTTON
# =========================================================

START_X = 390
START_Y = 240
START_W = 480
START_H = 220

start_button = cv2.imread(
    "start_game_button.png",
    cv2.IMREAD_UNCHANGED
)

if start_button is None:
    print("ERROR: start_game_button.png not found!")
    exit()

start_button = cv2.resize(
    start_button,
    (START_W, START_H)
)

# =========================================================
# INSTRUCTIONS BUTTON
# =========================================================

INSTR_BTN_X = 390
INSTR_BTN_Y = 400
INSTR_BTN_W = 480
INSTR_BTN_H = 220

instructions_button = cv2.imread(
    "instructions_button.png",
    cv2.IMREAD_UNCHANGED
)

if instructions_button is None:
    print("ERROR: instructions_button.png not found!")
    exit()

instructions_button = cv2.resize(
    instructions_button,
    (INSTR_BTN_W, INSTR_BTN_H)
)

# =========================================================
# ENDLESS BUTTON
# =========================================================

ENDLESS_W = 480
ENDLESS_H = 220
ENDLESS_X = 100
ENDLESS_Y = 525

endless_button = cv2.imread(
    "endless_button.png",
    cv2.IMREAD_UNCHANGED
)

if endless_button is None:
    print("ERROR: endless_button.png not found!")
    exit()

endless_button = cv2.resize(
    endless_button,
    (ENDLESS_W, ENDLESS_H)
)

# =========================================================
# FIRST TO 5 BUTTON
# =========================================================

FT5_W = 480
FT5_H = 220
FT5_X = 700
FT5_Y = 525

first5_button = cv2.imread(
    "first_to_5_button.png",
    cv2.IMREAD_UNCHANGED
)

if first5_button is None:
    print("ERROR: first_to_5_button.png not found!")
    exit()

first5_button = cv2.resize(
    first5_button,
    (FT5_W, FT5_H)
)

# =========================================================
# BACK BUTTON
# =========================================================

BACK_X = 465
BACK_Y = 570
BACK_W = 350
BACK_H = 180

back_button = cv2.imread(
    "back_button.png",
    cv2.IMREAD_UNCHANGED
)

if back_button is None:
    print("ERROR: back_button.png not found!")
    exit()

back_button = cv2.resize(
    back_button,
    (BACK_W, BACK_H)
)

# =========================================================
# PLAY AGAIN / MAIN MENU BUTTONS (GAME OVER SCREEN)
# =========================================================

PLAY_AGAIN_X = 465
PLAY_AGAIN_Y = 400
PLAY_AGAIN_W = 350
PLAY_AGAIN_H = 180

MAIN_MENU_BTN_X = 465
MAIN_MENU_BTN_Y = 540
MAIN_MENU_BTN_W = 350
MAIN_MENU_BTN_H = 180

play_again_button = cv2.imread(
    "play_again_button.png",
    cv2.IMREAD_UNCHANGED
)

main_menu_button = cv2.imread(
    "main_menu_button.png",
    cv2.IMREAD_UNCHANGED
)

if play_again_button is None:
    print("ERROR: play_again_button.png not found!")
    exit()

if main_menu_button is None:
    print("ERROR: main_menu_button.png not found!")
    exit()

play_again_button = cv2.resize(play_again_button, (PLAY_AGAIN_W, PLAY_AGAIN_H))
main_menu_button = cv2.resize(main_menu_button, (MAIN_MENU_BTN_W, MAIN_MENU_BTN_H))

# =========================================================
# PAUSE MENU ASSETS & FULLSCREEN LAYOUT
# =========================================================

PAUSE_BTN_X = 1000
PAUSE_BTN_Y = 15
PAUSE_BTN_W = 300
PAUSE_BTN_H = 180

PAUSED_TAB_X = 0
PAUSED_TAB_Y = 0
PAUSED_TAB_W = 1280
PAUSED_TAB_H = 720

RESUME_BTN_X = 465
RESUME_BTN_Y = 400
RESUME_BTN_W = 350
RESUME_BTN_H = 180

PAUSE_MM_BTN_X = 465
PAUSE_MM_BTN_Y = 540
PAUSE_MM_BTN_W = 350
PAUSE_MM_BTN_H = 180

pause_button_img = cv2.imread("pause_button.png", cv2.IMREAD_UNCHANGED)
resume_button_img = cv2.imread("resume_button.png", cv2.IMREAD_UNCHANGED)
game_paused_tab = cv2.imread("game_paused.png", cv2.IMREAD_UNCHANGED)

if pause_button_img is None:
    print("ERROR: pause_button.png not found!")
    exit()
if resume_button_img is None:
    print("ERROR: resume_button.png not found!")
    exit()
if game_paused_tab is None:
    print("ERROR: game_paused.png not found!")
    exit()

pause_button_img = cv2.resize(pause_button_img, (PAUSE_BTN_W, PAUSE_BTN_H))
resume_button_img = cv2.resize(resume_button_img, (RESUME_BTN_W, RESUME_BTN_H))
game_paused_tab = cv2.resize(game_paused_tab, (PAUSED_TAB_W, PAUSED_TAB_H))

# =========================================================
# AUDIO CONTROL HUD ASSETS & LAYOUT
# =========================================================

SOUND_X = 0
SOUND_Y = 550
SOUND_W = 280
SOUND_H = 180

sound_on_button = cv2.imread("sound_on_button.png", cv2.IMREAD_UNCHANGED)
sound_off_button = cv2.imread("sound_off_button.png", cv2.IMREAD_UNCHANGED)

if sound_on_button is None:
    print("ERROR: sound_on_button.png not found!")
    exit()
if sound_off_button is None:
    print("ERROR: sound_off_button.png not found!")
    exit()

sound_on_button = cv2.resize(sound_on_button, (SOUND_W, SOUND_H))
sound_off_button = cv2.resize(sound_off_button, (SOUND_W, SOUND_H))

PAUSE_MM_BTN_W = 350
PAUSE_MM_BTN_H = 180
pause_main_menu_btn = cv2.resize(main_menu_button, (PAUSE_MM_BTN_W, PAUSE_MM_BTN_H))

# =========================================================
# LOAD PERMISSION UI & FULLSCREEN LAYOUT
# =========================================================

PERMISSION_X = 0
PERMISSION_Y = 0
PERMISSION_W = 1280
PERMISSION_H = 720

ALLOW_X = 100
ALLOW_Y = 525
ALLOW_W = 350
ALLOW_H = 180

DENY_X = 830
DENY_Y = 525
DENY_W = 350
DENY_H = 180

permission_tab = cv2.imread("permission.png", cv2.IMREAD_UNCHANGED)
allow_button = cv2.imread("allow_button.png", cv2.IMREAD_UNCHANGED)
deny_button = cv2.imread("deny_button.png", cv2.IMREAD_UNCHANGED)

if permission_tab is None:
    print("ERROR: permission.png not found!")
    exit()
if allow_button is None:
    print("ERROR: allow_button.png not found!")
    exit()
if deny_button is None:
    print("ERROR: deny_button.png not found!")
    exit()

permission_tab = cv2.resize(permission_tab, (PERMISSION_W, PERMISSION_H))
allow_button = cv2.resize(allow_button, (ALLOW_W, ALLOW_H))
deny_button = cv2.resize(deny_button, (DENY_W, DENY_H))

# =========================================================
# LOAD GAME ASSETS
# =========================================================

rock_img = cv2.imread(
    "rock.png",
    cv2.IMREAD_UNCHANGED
)

paper_img = cv2.imread(
    "paper.png",
    cv2.IMREAD_UNCHANGED
)

scissors_img = cv2.imread(
    "scissors.png",
    cv2.IMREAD_UNCHANGED
)

red_x = cv2.imread(
    "red_x.png",
    cv2.IMREAD_UNCHANGED
)

# =========================================================
# LOAD RESULT IMAGES
# =========================================================

player_wins_img = cv2.imread(
    "player_wins.png",
    cv2.IMREAD_UNCHANGED
)

bot_wins_img = cv2.imread(
    "bot_wins.png",
    cv2.IMREAD_UNCHANGED
)

draw_img = cv2.imread(
    "draw.png",
    cv2.IMREAD_UNCHANGED
)

hand_not_detected_img = cv2.imread(
    "player_hand_not_detected.png",
    cv2.IMREAD_UNCHANGED
)

# =========================================================
# LOAD MATCH OVER / END GAME ASSETS
# =========================================================

you_won_img = cv2.imread(
    "you_won.png",
    cv2.IMREAD_UNCHANGED
)

bot_won_img = cv2.imread(
    "bot_won.png",
    cv2.IMREAD_UNCHANGED
)

if you_won_img is None:
    print("ERROR: you_won.png not found!")
    exit()

if bot_won_img is None:
    print("ERROR: bot_won.png not found!")
    exit()

you_won_img = cv2.resize(you_won_img, (1280, 720))
bot_won_img = cv2.resize(bot_won_img, (1280, 720))

# =========================================================
# RESULT IMAGE SIZE
# =========================================================

RESULT_W = 300
RESULT_H = 150

# =========================================================
# RESIZE RESULT IMAGES
# =========================================================

result_images = [
    player_wins_img,
    bot_wins_img,
    draw_img,
    hand_not_detected_img
]

for i in range(len(result_images)):

    if result_images[i] is not None:
        result_images[i] = cv2.resize(
            result_images[i],
            (RESULT_W, RESULT_H)
        )

player_wins_img = result_images[0]
bot_wins_img = result_images[1]
draw_img = result_images[2]
hand_not_detected_img = result_images[3]

# =========================================================
# IMAGES
# =========================================================

images = [
    rock_img,
    paper_img,
    scissors_img,
    player_wins_img,
    bot_wins_img,
    draw_img,
    hand_not_detected_img,
    permission_tab,
    allow_button,
    deny_button,
    start_button,
    instructions_button,
    back_button,
    endless_button,
    first5_button,
    you_won_img,
    bot_won_img,
    play_again_button,
    main_menu_button,
    pause_button_img,
    resume_button_img,
    game_paused_tab,
    sound_on_button,
    sound_off_button
]

for i in range(len(images)):

    if (
            images[i] is not None
            and len(images[i].shape) == 3
            and images[i].shape[2] == 3
    ):
        images[i] = cv2.cvtColor(
            images[i],
            cv2.COLOR_BGR2BGRA
        )

rock_img = images[0]
paper_img = images[1]
scissors_img = images[2]

player_wins_img = images[3]
bot_wins_img = images[4]
draw_img = images[5]
hand_not_detected_img = images[6]

permission_tab = images[7]
allow_button = images[8]
deny_button = images[9]

start_button = images[10]
instructions_button = images[11]
back_button = images[12]

endless_button = images[13]
first5_button = images[14]

you_won_img = images[15]
bot_won_img = images[16]
play_again_button = images[17]
main_menu_button = images[18]

pause_button_img = images[19]
resume_button_img = images[20]
game_paused_tab = images[21]
sound_on_button = images[22]
sound_off_button = images[23]

# =========================================================
# FONT
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

font_path = os.path.join(
    BASE_DIR,
    "PressStart2P-Regular.ttf"
)

try:

    font_big = ImageFont.truetype(
        font_path,
        42
    )

except:

    font_big = ImageFont.load_default()

# =========================================================
# LAYOUT
# =========================================================

CAM_X = 480
CAM_Y = 260

CAM_W = 320
CAM_H = 180

PLAYER_IMG_X = 125
PLAYER_IMG_Y = 190

BOT_IMG_X = 840
BOT_IMG_Y = 190

CHOICE_SIZE = 320

PLAYER_SCORE_POS = (285, 500)
BOT_SCORE_POS = (1000, 500)

RESULT_POS = (640, 600)
COUNTDOWN_POS = (640, 480)


# =========================================================
# TEXT
# =========================================================

def draw_text(
        img,
        text,
        pos,
        font,
        color=(255, 255, 255),
        center=False
):
    img_pil = Image.fromarray(img)

    draw = ImageDraw.Draw(img_pil)

    if center:
        bbox = draw.textbbox(
            (0, 0),
            text,
            font=font
        )

        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]

        pos = (
            pos[0] - w // 2,
            pos[1] - h // 2
        )

    draw.text(
        pos,
        text,
        font=font,
        fill=color
    )

    return np.array(img_pil)


# =========================================================
# OVERLAY PNG
# =========================================================

def overlay_png(bg, png, x, y):
    if png is None:
        return bg

    h, w = png.shape[:2]

    h = min(h, bg.shape[0] - y)
    w = min(w, bg.shape[1] - x)

    if h <= 0 or w <= 0:
        return bg

    png = png[:h, :w]

    if png.shape[2] == 4:

        alpha = png[:, :, 3] / 255.0

        for c in range(3):
            bg[y:y + h, x:x + w, c] = (

                    alpha * png[:, :, c]

                    +

                    (1 - alpha)
                    * bg[y:y + h, x:x + w, c]
            )

    else:

        bg[y:y + h, x:x + w] = png

    return bg


# =========================================================
# MEDIAPIPE
# =========================================================

mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.85,
    min_tracking_confidence=0.85
)

mp_draw = mp.solutions.drawing_utils

# =========================================================
# HISTORY
# =========================================================

history = deque(maxlen=5)

# =========================================================
# MARKOV CHAIN AI
# =========================================================

moves = ["Rock", "Paper", "Scissors"]

player_history = []

transition_counts = {

    "Rock": {
        "Rock": 1,
        "Paper": 1,
        "Scissors": 1
    },

    "Paper": {
        "Rock": 1,
        "Paper": 1,
        "Scissors": 1
    },

    "Scissors": {
        "Rock": 1,
        "Paper": 1,
        "Scissors": 1
    }
}


def counter_move(move):
    if move == "Rock":
        return "Paper"

    elif move == "Paper":
        return "Scissors"

    elif move == "Scissors":
        return "Rock"

    return random.choice(moves)


def ai():
    if len(player_history) < 2:
        return random.choice(moves)

    last_move = player_history[-1]

    predictions = transition_counts[last_move]

    predicted_player_move = max(
        predictions,
        key=predictions.get
    )

    return counter_move(predicted_player_move)


# =========================================================
# GAME STATE
# =========================================================

showMenu = True
showPermission = True
showInstructions = False
showGameModeMenu = False
isPaused = False

gameMode = "ENDLESS"

startGame = False
stateResult = False

t0 = 0
pause_time_buffer = 0

playerChoice = ""
computerChoice = ""

result = None

playerScore = 0
computerScore = 0

TARGET_SCORE = 5


# =========================================================
# HAND LOGIC
# =========================================================

def get_fingers(lm, label):
    fingers = []

    if label == "Right":

        fingers.append(
            1 if lm.landmark[4].x
                 <
                 lm.landmark[3].x
            else 0
        )

    else:

        fingers.append(
            1 if lm.landmark[4].x
                 >
                 lm.landmark[3].x
            else 0
        )

    tips = [8, 12, 16, 20]
    pips = [6, 10, 14, 18]

    for tip, pip in zip(tips, pips):
        fingers.append(
            1 if lm.landmark[tip].y
                 <
                 lm.landmark[pip].y
            else 0
        )

    return fingers


def classify(f):
    if f == [0, 0, 0, 0, 0]:
        return "Rock"

    if f == [1, 1, 1, 1, 1]:
        return "Paper"

    if f == [0, 1, 1, 0, 0]:
        return "Scissors"

    return "Unknown"


def get_choice_image(choice):
    if choice == "Rock":
        return rock_img

    elif choice == "Paper":
        return paper_img

    elif choice == "Scissors":
        return scissors_img

    else:
        return red_x


# =========================================================
# MOUSE CLICK
# =========================================================

def mouse_click(event, x, y, flags, param):
    global showPermission
    global showMenu
    global showInstructions
    global showGameModeMenu
    global isPaused
    global gameMode
    global bg_video
    global cap
    global playerScore
    global computerScore
    global startGame
    global stateResult
    global playerChoice
    global computerChoice
    global result
    global t0
    global pause_time_buffer
    global sound_active

    if event == cv2.EVENT_LBUTTONDOWN:

        # =====================================================
        # PERMISSION SCREEN INTERACTION
        # =====================================================

        if showPermission:

            if (
                    ALLOW_X <= x <= ALLOW_X + ALLOW_W
                    and
                    ALLOW_Y <= y <= ALLOW_Y + ALLOW_H
            ):

                cap = cv2.VideoCapture(0)

                cap.set(3, 1280)
                cap.set(4, 720)

                showPermission = False

            elif (
                    DENY_X <= x <= DENY_X + DENY_W
                    and
                    DENY_Y <= y <= DENY_Y + DENY_H
            ):

                if cap is not None:
                    cap.release()

                bg_endless.release()
                bg_first_to_10.release()

                cv2.destroyAllWindows()

                exit()

        # =====================================================
        # MAIN MENU INTERACTION
        # =====================================================

        elif showMenu:

            # START BUTTON
            if (
                    START_X <= x <= START_X + START_W
                    and
                    START_Y <= y <= START_Y + START_H
            ):

                showMenu = False
                showGameModeMenu = True

            # INSTRUCTIONS BUTTON
            elif (
                    INSTR_BTN_X <= x <= INSTR_BTN_X + INSTR_BTN_W
                    and
                    INSTR_BTN_Y <= y <= INSTR_BTN_Y + INSTR_BTN_H
            ):

                showInstructions = True
                showMenu = False

            elif (
                    SOUND_X <= x <= SOUND_X + SOUND_W
                    and
                    SOUND_Y <= y <= SOUND_Y + SOUND_H
            ):
                if sound_active:
                    pygame.mixer.music.pause()
                    sound_active = False
                else:
                    pygame.mixer.music.unpause()
                    sound_active = True

        # =====================================================
        # GAME MODE MENU
        # =====================================================

        elif showGameModeMenu:

            # ENDLESS MODE
            if (
                    ENDLESS_X <= x <= ENDLESS_X + ENDLESS_W
                    and
                    ENDLESS_Y <= y <= ENDLESS_Y + ENDLESS_H
            ):

                gameMode = "ENDLESS"
                bg_video = bg_endless
                showGameModeMenu = False
                isPaused = False
                playerScore = 0
                computerScore = 0

            # FIRST TO 5 MODE
            elif (
                    FT5_X <= x <= FT5_X + FT5_W
                    and
                    FT5_Y <= y <= FT5_Y + FT5_H
            ):

                gameMode = "FIRST_TO_10"
                bg_video = bg_first_to_10
                showGameModeMenu = False
                isPaused = False
                playerScore = 0
                computerScore = 0

            elif (
                    BACK_X <= x <= BACK_X + BACK_W
                    and
                    BACK_Y <= y <= BACK_Y + BACK_H
            ):

                showGameModeMenu = False
                showMenu = True

        # =====================================================
        # INSTRUCTIONS MENU
        # =====================================================

        elif showInstructions:

            if (
                    BACK_X <= x <= BACK_X + BACK_W
                    and
                    BACK_Y <= y <= BACK_Y + BACK_H
            ):
                showInstructions = False
                showMenu = True

        # =====================================================
        # GAME INTERFACE INTERACTION (ACTIVE GAMEPLAY)
        # =====================================================

        elif not showMenu and not showInstructions and not showGameModeMenu:

            isMatchOver = (gameMode == "FIRST_TO_10" and (playerScore >= TARGET_SCORE or computerScore >= TARGET_SCORE))

            if isPaused:

                if (
                        RESUME_BTN_X <= x <= RESUME_BTN_X + RESUME_BTN_W
                        and
                        RESUME_BTN_Y <= y <= RESUME_BTN_Y + RESUME_BTN_H
                ):
                    if startGame and not stateResult:
                        t0 = time.time() - pause_time_buffer

                    if sound_active:
                        pygame.mixer.music.unpause()

                    isPaused = False

                elif (
                        PAUSE_MM_BTN_X <= x <= PAUSE_MM_BTN_X + PAUSE_MM_BTN_W
                        and
                        PAUSE_MM_BTN_Y <= y <= PAUSE_MM_BTN_Y + PAUSE_MM_BTN_H
                ):
                    playerScore = 0
                    computerScore = 0
                    startGame = False
                    stateResult = False
                    isPaused = False
                    playerChoice = ""
                    computerChoice = ""
                    result = None
                    history.clear()

                    if sound_active:
                        pygame.mixer.music.unpause()

                    showMenu = True

            elif isMatchOver:
                if (
                        PLAY_AGAIN_X <= x <= PLAY_AGAIN_X + PLAY_AGAIN_W
                        and
                        PLAY_AGAIN_Y <= y <= PLAY_AGAIN_Y + PLAY_AGAIN_H
                ):
                    playerScore = 0
                    computerScore = 0
                    startGame = False
                    stateResult = False
                    playerChoice = ""
                    computerChoice = ""
                    result = None
                    history.clear()

                elif (
                        MAIN_MENU_BTN_X <= x <= MAIN_MENU_BTN_X + MAIN_MENU_BTN_W
                        and
                        MAIN_MENU_BTN_Y <= y <= MAIN_MENU_BTN_Y + MAIN_MENU_BTN_H
                ):
                    playerScore = 0
                    computerScore = 0
                    startGame = False
                    stateResult = False
                    playerChoice = ""
                    computerChoice = ""
                    result = None
                    history.clear()
                    showMenu = True

            else:
                if (
                        PAUSE_BTN_X <= x <= PAUSE_BTN_X + PAUSE_BTN_W
                        and
                        PAUSE_BTN_Y <= y <= PAUSE_BTN_Y + PAUSE_BTN_H
                ):
                    isPaused = True
                    pygame.mixer.music.pause()
                    if startGame and not stateResult:
                        pause_time_buffer = time.time() - t0


# =========================================================
# WINDOW
# =========================================================

cv2.namedWindow("Bato-Bato Pik")

cv2.setMouseCallback(
    "Bato-Bato Pik",
    mouse_click
)

# RENDERING LAYER MEMORY CACHES FOR TOTAL PAUSED WINDOW FREEZING

frozen_cam_crop = None
frozen_player_img = None
frozen_bot_img = None
frozen_result_badge = None
frozen_countdown_val = None
last_valid_ui = None

# =========================================================
# MAIN LOOP
# =========================================================

while True:

    # =====================================================
    # PERMISSION SCREEN
    # =====================================================

    if showPermission:

        permission_screen = np.zeros((720, 1280, 3), dtype=np.uint8)

        permission_screen = overlay_png(
            permission_screen,
            permission_tab,
            PERMISSION_X,
            PERMISSION_Y
        )

        permission_screen = overlay_png(
            permission_screen,
            allow_button,
            ALLOW_X,
            ALLOW_Y
        )

        permission_screen = overlay_png(
            permission_screen,
            deny_button,
            DENY_X,
            DENY_Y
        )

        cv2.imshow(
            "Bato-Bato Pik",
            permission_screen
        )

        key = cv2.waitKey(30)

        if key == ord('q') or key == ord('Q'):
            break

        continue

    # =====================================================
    # CAMERA CHECK
    # =====================================================

    if cap is None:
        continue

    if not isPaused:
        ok, img = cap.read()
        if not ok:
            break
        img = cv2.flip(img, 1)

        # =====================================================
        # VIDEO BACKGROUND CAPTURE
        # =====================================================

        ret_bg, ui = bg_video.read()
        if not ret_bg:
            bg_video.set(cv2.CAP_PROP_POS_FRAMES, 0)
            ret_bg, ui = bg_video.read()
        ui = cv2.resize(ui, (1280, 720))
        last_valid_ui = ui.copy()
    else:
        ui = last_valid_ui.copy()

    # =====================================================
    # HAND DETECTION
    # =====================================================

    if not isPaused:
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        res = hands.process(rgb)
        detected = "No Hand"

        if res.multi_hand_landmarks:
            for lm, hd in zip(res.multi_hand_landmarks, res.multi_handedness):
                mp_draw.draw_landmarks(img, lm, mp_hands.HAND_CONNECTIONS)
                fingers = get_fingers(lm, hd.classification[0].label)
                gesture = classify(fingers)
                history.append(gesture)

                if len(history) == 5:
                    best = max(set(history), key=history.count)
                    if history.count(best) >= 4:
                        detected = best

    # =====================================================
    # GAME LOGIC
    # =====================================================

    if startGame and not stateResult and not isPaused:
        t = time.time() - t0
        cd = 3 - int(t)

        if cd <= 0:
            playerChoice = detected
            computerChoice = ai()

            if len(player_history) > 0 and playerChoice in moves:
                last = player_history[-1]
                transition_counts[last][playerChoice] += 1

            if playerChoice in moves:
                player_history.append(playerChoice)

            if playerChoice not in moves:
                result = hand_not_detected_img
            else:
                if playerChoice == computerChoice:
                    result = draw_img
                elif (
                        (playerChoice == "Rock" and computerChoice == "Scissors") or
                        (playerChoice == "Paper" and computerChoice == "Rock") or
                        (playerChoice == "Scissors" and computerChoice == "Paper")
                ):
                    result = player_wins_img
                    playerScore += 1
                else:
                    result = bot_wins_img
                    computerScore += 1

            stateResult = True
            startGame = False

    # =====================================================
    # UI ASSEMBLY
    # =====================================================

    ui_copy = ui.copy()
    isMatchOver = (gameMode == "FIRST_TO_10" and (playerScore >= TARGET_SCORE or computerScore >= TARGET_SCORE))

    if not isPaused:
        cam_crop = img[:, 250:1030]
        frozen_cam_crop = cv2.resize(cam_crop, (CAM_W, CAM_H))

        frozen_player_img = cv2.resize(get_choice_image(detected), (CHOICE_SIZE, CHOICE_SIZE))
        if stateResult and computerChoice != "":
            frozen_bot_img = cv2.resize(get_choice_image(computerChoice), (CHOICE_SIZE, CHOICE_SIZE))
        else:
            frozen_bot_img = None

        if stateResult and result is not None:
            frozen_result_badge = result.copy()
        else:
            frozen_result_badge = None

        if startGame and not stateResult:
            t = time.time() - t0
            cd = 3 - int(t)
            frozen_countdown_val = cd if cd > 0 else None
        else:
            frozen_countdown_val = None

    ui_copy[CAM_Y:CAM_Y + CAM_H, CAM_X:CAM_X + CAM_W] = frozen_cam_crop
    ui_copy = overlay_png(ui_copy, frozen_player_img, PLAYER_IMG_X, PLAYER_IMG_Y)

    if frozen_bot_img is not None:
        ui_copy = overlay_png(ui_copy, frozen_bot_img, BOT_IMG_X, BOT_IMG_Y)

    if frozen_result_badge is not None and not isMatchOver:
        result_x = RESULT_POS[0] - RESULT_W // 2
        result_y = RESULT_POS[1] - RESULT_H // 2
        ui_copy = overlay_png(ui_copy, frozen_result_badge, result_x, result_y)

    ui_copy = draw_text(ui_copy, str(playerScore), PLAYER_SCORE_POS, font_big, center=True)
    ui_copy = draw_text(ui_copy, str(computerScore), BOT_SCORE_POS, font_big, center=True)

    if frozen_countdown_val is not None and not isMatchOver:
        ui_copy = draw_text(ui_copy, str(frozen_countdown_val), COUNTDOWN_POS, font_big, center=True)

    # =====================================================
    # PAUSE HUD CORNER RADAR ICON
    # =====================================================

    if not isMatchOver and not isPaused:
        ui_copy = overlay_png(ui_copy, pause_button_img, PAUSE_BTN_X, PAUSE_BTN_Y)

    # =====================================================
    # MATCH END SCREENS & CONSOLE CONTROLS
    # =====================================================

    if isMatchOver:
        if playerScore >= TARGET_SCORE:
            ui_copy = overlay_png(ui_copy, you_won_img, 0, 0)
        elif computerScore >= TARGET_SCORE:
            ui_copy = overlay_png(ui_copy, bot_won_img, 0, 0)

        ui_copy = overlay_png(ui_copy, play_again_button, PLAY_AGAIN_X, PLAY_AGAIN_Y)
        ui_copy = overlay_png(ui_copy, main_menu_button, MAIN_MENU_BTN_X, MAIN_MENU_BTN_Y)

    # =====================================================
    # FULLSCREEN PAUSE TAB HUD OVERLAY LAYER
    # =====================================================

    if isPaused and not isMatchOver:
        ui_copy = overlay_png(ui_copy, game_paused_tab, PAUSED_TAB_X, PAUSED_TAB_Y)
        ui_copy = overlay_png(ui_copy, resume_button_img, RESUME_BTN_X, RESUME_BTN_Y)
        ui_copy = overlay_png(ui_copy, main_menu_button, PAUSE_MM_BTN_X, PAUSE_MM_BTN_Y)

    # =====================================================
    # SHOW MENU / INSTRUCTIONS / GAME
    # =====================================================

    if showMenu:
        menu_screen = main_menu.copy()
        menu_screen = overlay_png(menu_screen, start_button, START_X, START_Y)
        menu_screen = overlay_png(menu_screen, instructions_button, INSTR_BTN_X, INSTR_BTN_Y)

        if sound_active:
            menu_screen = overlay_png(menu_screen, sound_on_button, SOUND_X, SOUND_Y)
        else:
            menu_screen = overlay_png(menu_screen, sound_off_button, SOUND_X, SOUND_Y)

        cv2.imshow("Bato-Bato Pik", menu_screen)

    elif showGameModeMenu:
        gamemode_screen = gamemode_menu.copy()
        gamemode_screen = overlay_png(gamemode_screen, endless_button, ENDLESS_X, ENDLESS_Y)
        gamemode_screen = overlay_png(gamemode_screen, first5_button, FT5_X, FT5_Y)
        gamemode_screen = overlay_png(gamemode_screen, back_button, BACK_X, BACK_Y)
        cv2.imshow("Bato-Bato Pik", gamemode_screen)

    elif showInstructions:
        instruction_screen = instructions_menu.copy()
        instruction_screen = overlay_png(instruction_screen, back_button, BACK_X, BACK_Y)
        cv2.imshow("Bato-Bato Pik", instruction_screen)

    else:
        cv2.imshow("Bato-Bato Pik", ui_copy)

    # =====================================================
    # KEY INPUT
    # =====================================================

    key = cv2.waitKey(30)

    if key == -1:
        continue

    if key == ord('q') or key == ord('Q'):
        break

    # =====================================================
    # START ROUND
    # =====================================================

    if (
            not showMenu
            and not showInstructions
            and not showGameModeMenu
            and (key == ord('s') or key == ord('S'))
    ):
        if isPaused or isMatchOver:
            continue

        startGame = True
        stateResult = False
        t0 = time.time()
        history.clear()
        computerChoice = ""
        result = None

# =========================================================
# CLEANUP
# =========================================================

if cap is not None:
    cap.release()

bg_endless.release()
bg_first_to_10.release()

cv2.destroyAllWindows()