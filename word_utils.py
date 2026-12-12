import random

WORDS=[ ('python', '이 수업에서 쓰는 프로그래밍 언어'),
    ('github', '코드를 올려 두는 사이트'),
    ('streamlit', '파이썬으로 웹 앱을 만드는 도구'),
    ('banana', '길고 노란 과일'),
    ('keyboard', '글자를 입력하는 장치'),
]

MAX_WRONG = 6
LETTERS = 'abcdefghijklmnopqrstuvwxyz'
PETALS = [(0, 3), (0, 5), (1, 6),
          (2, 5), (2, 3), (1, 2)]

 
# [블록 1] 단어 고르기 : (단어, 힌트) 하나를 무작위로
def pick_word():
    return random.choice(WORDS)

def make_mask(word, guessed):
    shown = []
    for ch in word:
        if ch in guessed:
            shown.append(ch)
        else:
            shown.append('_')
    return ''.join(shown)

def check_guess(word, guessed, ch):
    if len(ch) != 1 or ch not in LETTERS :
        return '잘못된 입력'
    if ch in guessed :
        return '이미 시도한 글자'
    guessed.add(ch)

    if ch in word :
        return '맞음'
    return '틀림'

def is_win(word, guessed):
    for ch in word:
        if ch not in guessed:
            return False
    return True

def count_wrong(word, guessed):
    wrong = 0
    for ch in guessed:
        if ch not in word:
            wrong += 1
    return wrong

# [블록 6] 꽃 그리기 : 틀린 횟수만큼 꽃잎을 지운다
def draw_flower(wrong):
    rows = ['   @ @ ', '  @ O @', '   @ @ ',
            '    |  ', '   \\|/ ', '  ~~~~~']
    board = []
    for r in rows:
        board.append(list(r))
    for i in range(wrong):
        r, c = PETALS[i]
        board[r][c] = ' '
    lines = []
    for row in board:
        lines.append(''.join(row))
    return '\n'.join(lines)
