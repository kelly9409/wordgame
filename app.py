import streamlit as st
from word_utils import *

def new_game() :
    word, hint = pick_word()
    st.session_state.word = word
    st.session_state.hint = hint
    st.session_state.guessed = set()

if 'word' not in st.session_state:
    new_game()

def press(ch) :
    check_guess(st.session_state.word, st.session_state.guessed, ch)

word = st.session_state.word
guessed = st.session_state.guessed
wrong = count_wrong(word, guessed)
win = is_win(word, guessed)
lose = wrong == MAX_WRONG

# ② 화면 : 그림 · 단어 · 힌트 · 남은 기회
st.title('🌸 단어 맞추기 게임')
st.write('힌트 :', st.session_state.hint)
st.code(draw_flower(wrong), language=None)
st.header(make_mask(word, guessed))
st.write('남은 기회 :', '❤️' * (MAX_WRONG - wrong) + '🖤' * wrong)

# ③ 알파벳 키보드 : 7칸씩 4줄
for row in range(4):
    cols = st.columns(7)
    for c in range(7):
        i = row * 7 + c
        if i < 26:
            ch = LETTERS[i]
            cols[c].button(ch, key=f'btn_{ch}',
                           on_click=press, args=(ch,),
                           disabled=(ch in guessed) or win or lose,
                           width='stretch')


# ④ 승패 · 새 게임
if win:
    st.success(f'🎉 성공! 정답은 {word}')
    st.balloons()
if lose:
    st.error(f'🥀 실패! 정답은 {word}')
st.button('새 게임', on_click=new_game)
