"""카드마다 코드를 실제로 실행해 출력과 그림을 모으고, 한 페이지(index.html)로 엮는다.

사용:  python build/build.py            # 모든 카드 실행 → index.html, assets/img/*.png
       python build/build.py math re    # 카드 몇 개만 시험 (build/_preview/<id>.json)

페이지의 숫자·출력·오류 문구는 모두 이 실행 결과에서 온다. 손으로 적지 않는다.
"""
import contextlib, glob, importlib.util, io, json, os, sys, tempfile, traceback, warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "assets", "img")
sys.path.insert(0, os.path.join(ROOT, "build"))
os.makedirs(IMG, exist_ok=True)
warnings.filterwarnings("ignore")


def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def execute(code, tag, want_error=False):
    """코드를 임시 폴더에서 실행한다. (출력 글자, 그림 경로 목록, 이름공간, 오류 글자)"""
    for f in glob.glob(os.path.join(IMG, tag + ".png")) + glob.glob(os.path.join(IMG, tag + "-*.png")):
        os.remove(f)
    imgs = []

    def show(*a, **k):
        for num in plt.get_fignums():
            fig = plt.figure(num)
            name = tag + ("" if not imgs else f"-{len(imgs)}") + ".png"
            fig.savefig(os.path.join(IMG, name), dpi=80, bbox_inches="tight", facecolor="white")
            imgs.append("assets/img/" + name)
        plt.close("all")

    plt.close("all")
    orig = plt.show
    plt.show = show
    # Plotly: Colab에서는 fig.show()가 움직이는 그림을 띄운다. 빌드에서는 같은 그림을 PNG로 찍어 둔다.
    pshow = None
    try:
        from plotly.basedatatypes import BaseFigure
        pshow = BaseFigure.show

        def pfig_show(self, *a, **k):
            name = tag + ("" if not imgs else f"-{len(imgs)}") + ".png"
            self.write_image(os.path.join(IMG, name), width=640, height=400, scale=1)
            imgs.append("assets/img/" + name)
        BaseFigure.show = pfig_show
    except ImportError:
        pass
    ns = {"__name__": "__main__"}
    buf = io.StringIO()
    err = ""
    cwd = os.getcwd()
    tmp = tempfile.mkdtemp()
    try:
        os.chdir(tmp)
        plt.rcParams.update(matplotlib.rcParamsDefault)
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
            try:
                exec(compile(code, tag, "exec"), ns)
            except Exception as e:  # noqa
                if not want_error:
                    raise
                err = f"{type(e).__name__}: {e}"
        if plt.get_fignums():
            show()
    finally:
        os.chdir(cwd)
        plt.show = orig
        if pshow is not None:
            BaseFigure.show = pshow
    return buf.getvalue().rstrip("\n"), imgs, ns, err


def run_card(m):
    c = dict(m.CARD)
    out, imgs, ns, _ = execute(c["code"], c["id"])
    c["output"] = out
    c["imgs"] = imgs
    c["flow"] = m.flow(ns, out)
    for k, v in (("trap", ""), ("talk", []), ("prompts", []), ("note", ""), ("run", "colab")):
        c.setdefault(k, v)
    return c


def run_exam_q(tag, q):
    """주판봇 실습시험: code가 있으면 실제 출력을 정답 보기로 넣는다."""
    q = dict(q)
    if "code" in q and q.get("from_output"):
        out, _, _, err = execute(q["code"], tag, want_error=True)
        ans = (err or out).strip()
        opts = list(q["wrong"])
        pos = q.get("pos", 0) % (len(opts) + 1)
        opts.insert(pos, ans)
        q["o"], q["a"] = opts, pos
        q["real"] = ans
        q.pop("wrong", None)
    return q


def write_notebooks(cards, P):
    """부마다 Colab 노트북(.ipynb)과 전체 노트북을 만든다."""
    nbdir = os.path.join(ROOT, "notebooks")
    os.makedirs(nbdir, exist_ok=True)

    def md(t):
        return {"cell_type": "markdown", "metadata": {}, "source": t}

    def code(t):
        return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": t}

    def nb(cells):
        return {"nbformat": 4, "nbformat_minor": 5, "cells": cells,
                "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3"}, "language_info": {"name": "python"}}}
    site = "https://adminmrobo.github.io/python_library_lab/"
    every = [md("# 해 보면서 배우는 파이썬 라이브러리 — 전체 예제\n\n글 · 안상선 · 설명은 " + site + " 에 있어요.")]
    for pt in P.PARTS:
        cells = [md(f"# {pt['n']}부 · {pt['title']}\n\n{pt['lead']}\n\n셀을 위에서부터 Shift+Enter로 하나씩 실행하세요.")]
        for c in [c for c in cards if c["part"] == pt["n"]]:
            head = f"## {c['lib']} — {c['title']}\n\n{c['role']}\n\n설치: {c['pip']} · Colab: {c['colab']}\n\n설명 보기: {site}#{c['id']}"
            if c.get("run") == "pc":
                head += "\n\n※ 이 장은 내 PC에서 실행하길 권해요."
            cells += [md(head), code(c["code"])]
        json.dump(nb(cells), open(os.path.join(nbdir, f"part{pt['n']}.ipynb"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        every += cells
    json.dump(nb(every), open(os.path.join(nbdir, "all.ipynb"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def main(only):
    import parts as P
    files = sorted(glob.glob(os.path.join(ROOT, "build", "cards", "*.py")))
    cards, bad = [], []
    for p in files:
        m = load(p)
        if only and m.CARD["id"] not in only:
            continue
        try:
            cards.append(run_card(m))
            print("ok  ", m.CARD["id"], len(cards[-1]["imgs"]), "img")
        except Exception:
            bad.append(m.CARD["id"])
            print("FAIL", m.CARD["id"])
            traceback.print_exc()
    if only:
        os.makedirs(os.path.join(ROOT, "build", "_preview"), exist_ok=True)
        for c in cards:
            json.dump(c, open(os.path.join(ROOT, "build", "_preview", c["id"] + ".json"), "w"),
                      ensure_ascii=False, indent=1)
        return bad
    ids = [c["id"] for c in cards]
    assert len(ids) == len(set(ids)), "카드 id 중복"
    cards.sort(key=lambda c: (c["part"], c["order"]))

    write_notebooks(cards, P)
    parts = []
    for pt in P.PARTS:
        pt = dict(pt)
        ai = dict(pt["ai"])
        out, _, _, err = execute(ai["code"], "ai%d" % pt["n"], want_error=True)
        ai["real"] = err or out
        pt["ai"] = ai
        parts.append(pt)
    exams = []
    for ex in P.EXAMS:
        ex = dict(ex)
        ex["qs"] = [run_exam_q("%s-%d" % (ex["id"], i), q) for i, q in enumerate(ex["qs"])]
        exams.append(ex)
    import atlas as A
    sc = os.path.join(ROOT, "assets", "scenes")
    scenes = sorted(f[:-5] for f in os.listdir(sc) if f.endswith(".webp")) if os.path.isdir(sc) else []
    data = dict(cards=cards, parts=parts, exams=exams, acts=P.ACTS, atlas=A.ATLAS, cats=A.CATS, scenes=scenes,
                cover=os.path.exists(os.path.join(ROOT, "assets", "hero", "cover.webp")))
    tpl = open(os.path.join(ROOT, "build", "template.html"), encoding="utf-8").read()
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = (tpl.replace("__DATA__", js)
               .replace("__CARD_COUNT__", str(len(cards)))
               .replace("__ATLAS_COUNT__", str(len(A.ATLAS))))
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(html)
    print(len(cards), "cards,", len(A.ATLAS), "atlas ->", os.path.join(ROOT, "index.html"), "fail:", bad)
    return bad


if __name__ == "__main__":
    bad = main(set(sys.argv[1:]))
    # 지식 색인 다시 덧붙이기 (kg/reapply.py가 있으면)
    rp = os.path.join(ROOT, "kg", "reapply.py")
    if not sys.argv[1:] and os.path.exists(rp) and glob.glob(os.path.join(ROOT, "kg", "pages", "*.kg.json")):
        import subprocess
        subprocess.run([sys.executable, rp, ROOT])
    sys.exit(1 if bad else 0)
