CARD = dict(
    id="tokenizers", part=8, order=2, lib="tokenizers", pip="pip install tokenizers", colab="기본 설치됨",
    title="AI 모델이 글자를 자르는 법",
    role="자주 붙어 나오는 글자 조각을 사전으로 배워, 새 문장을 그 조각(토큰) 번호로 바꾼다. ChatGPT 같은 언어 모델의 첫 단계다.",
    life="자주 쓰는 낱말은 도장으로, 드문 낱말은 글자로 찍기",
    why="모든 단어를 사전에 넣을 수는 없어요. 자주 나오는 조각을 배워 두면 처음 보는 단어도 조각을 이어 표현할 수 있습니다.",
    code='''from tokenizers import Tokenizer, models, trainers, pre_tokenizers

corpus = ["latte latte latter", "lattes are great", "great latte art"] * 20

tok = Tokenizer(models.BPE(unk_token="[UNK]"))
tok.pre_tokenizer = pre_tokenizers.Whitespace()
trainer = trainers.BpeTrainer(vocab_size=40, special_tokens=["[UNK]"])
tok.train_from_iterator(corpus, trainer)      # 이 문장들에서 조각 사전을 배운다

enc = tok.encode("lattes taste great")
print("조각:", enc.tokens)
print("번호:", enc.ids)
print("사전 크기:", tok.get_vocab_size())''',
    note="실제 언어 모델은 수만 개 조각 사전을 미리 배워 두고(예: AutoTokenizer.from_pretrained), 이 페이지는 인터넷 없이 아주 작은 사전을 직접 배워 원리만 보였어요.",
    prompts=[
        ("코드 만들기", "Hugging Face tokenizers로 작은 영어 문장 묶음에서 BPE 조각 사전을 직접 배우고, 새 문장을 조각과 번호로 바꾸는 코드를 써 줘. 인터넷에서 모델을 내려받지 않는 방식으로 해 줘."),
        ("결과 읽기", "출력에서 'taste'처럼 사전에 없던 단어가 어떻게 잘렸는지 설명하고, 같은 문장도 AI 모델마다 토큰 수가 다른 이유와 그것이 사용 요금과 어떤 관계인지 알려 줘.\n[출력 붙여 넣기]"),
    ],
    trap="AI 서비스 요금과 입력 한도는 글자 수가 아니라 토큰 수로 계산돼요. 한국어는 영어보다 같은 뜻에 토큰이 더 많이 드는 경우가 많습니다.",
    talk=[
        dict(who="x3", mood="shock", text="(…!) 'taste'가 조각조각 났어요."),
        dict(who="sia", mood="explain", text="배운 문장에 taste가 없었으니까요. 아는 조각으로 최대한 이어 붙이고, 모르는 글자는 [UNK]로 둬요."),
    ],
)

def flow(ns, out):
    return dict(inp=["연습 문장 60줄", "새 문장"], does="BPE 학습 → encode", out=[" | ".join(ns["enc"].tokens[:6])],
                caps=["조각 사전을 배울 연습 문장을 줘요.",
                      "tokenizers가 자주 붙어 나오는 글자를 한 조각으로 합치며 사전을 만들어요(BPE).",
                      f"'lattes'처럼 익숙한 단어는 큰 조각으로, 처음 보는 'taste'는 작은 조각으로 잘렸어요. 사전 크기는 {ns['tok'].get_vocab_size()}개."])
