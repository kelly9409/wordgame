from word_utils import *
 
word, hint = pick_word()
guessed = set()
print('=== 단어 맞추기 게임 ===')
print('힌트 :', hint)
 
while True:
    wrong = count_wrong(word, guessed)
    print(draw_flower(wrong))
    print('단어 :', make_mask(word, guessed))
    print('남은 기회 :', MAX_WRONG - wrong)
    if is_win(word, guessed):
        print('🎉 성공! 정답은', word)
        break
    if wrong == MAX_WRONG:
        print('🥀 실패! 정답은', word)
        break
    ch = input('알파벳 한 글자 : ').lower()
    print('→', check_guess(word, guessed, ch))
