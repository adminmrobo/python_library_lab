CARD = dict(
    id="nltk", part=8, order=1, lib="NLTK", pip="pip install nltk", colab="기본 설치됨",
    title="문장을 단어로 자르기",
    role="문장을 단어·문장 부호로 자르고, 단어 빈도를 세는 자연어 처리의 기본 도구 모음이다.",
    life="문장을 낱말 카드로 오리는 가위",
    why="컴퓨터는 문장을 통째로는 못 다뤄요. 먼저 '어디서 자를지' 정해야 개수 세기, 분류, 번역이 가능합니다.",
    code='''from nltk.tokenize import wordpunct_tokenize
from nltk import FreqDist

review = "Great latte! Great service, slow wifi. Great!"
tokens = wordpunct_tokenize(review.lower())   # 소문자로 바꾸고 자르기
print("조각:", tokens)

words = [t for t in tokens if t.isalpha()]     # 문장 부호 빼기
print("단어 빈도 상위:", FreqDist(words).most_common(2))

# 한국어는 띄어쓰기만으로는 부족하다
print("한국어:", wordpunct_tokenize("라떼가 맛있어요! 라떼는 최고"))''',
    prompts=[
        ("코드 만들기", "NLTK로 영어 리뷰를 단어로 자르고 문장 부호를 뺀 뒤 가장 많이 나온 단어를 세는 코드를 써 줘. 따로 내려받기(nltk.download)가 필요 없는 함수만 써 줘."),
        ("결과 읽기", "출력에서 '라떼가'와 '라떼는'이 다른 조각으로 나온 이유와, 한국어 분석에는 어떤 도구(형태소 분석기)를 쓰는지 알려 줘."),
    ],
    trap="원본 자료 등 많은 예제가 word_tokenize를 쓰는데, 이 함수는 처음에 nltk.download('punkt_tab') 같은 데이터 내려받기가 필요해요. wordpunct_tokenize는 내려받기 없이 됩니다. 그리고 한국어는 조사 때문에 형태소 분석기(KoNLPy, Kiwi 등)를 따로 써요.",
    talk=[
        dict(who="x1", mood="think", text="띄어쓰기로 자르면 되지 않아요?"),
        dict(who="sia", mood="explain", text="영어는 그 정도로도 시작할 수 있어요. 한국어는 '라떼가'·'라떼는'이 다른 단어가 돼 버려요. 출력 마지막 줄을 보세요."),
    ],
)

def flow(ns, out):
    from nltk import FreqDist
    top = FreqDist(ns["words"]).most_common(1)[0]
    return dict(inp=["영어 리뷰 한 줄"], does="tokenize · FreqDist", out=[f"조각 {len(ns['tokens'])}개", f"1위 '{top[0]}' {top[1]}번"],
                caps=["리뷰 문장을 줘요.",
                      "NLTK가 단어와 문장 부호 경계를 찾아 잘라요.",
                      f"'{top[0]}'가 {top[1]}번. 한국어 줄에서는 '라떼가'와 '라떼는'이 따로 세어지는 한계도 보여요."])
