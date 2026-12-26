"""main 브랜치의 노트북으로 코랩용 colab 브랜치를 만듭니다.

코랩은 설명 셀에서 폴더 안의 그림을 읽지 못하므로, 그림을 깃허브 주소로 바꾸고
저장소와 패키지를 준비하는 셀을 넣은 사본을 둡니다.
작업 폴더의 파일은 바꾸지 않습니다. colab 브랜치는 직접 고치지 마세요.

노트북을 고친 뒤 main에 커밋하고 실행합니다.
    python make_colab.py
    git push origin main colab
"""
import json
import os
import posixpath
import re
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import quote, unquote

RAW = "https://raw.githubusercontent.com/rlaalstn1504/lab4dx_deep_learning/main/"
IMAGE = re.compile(r'(src="|\]\()([^")]+\.(?:svg|png|jpe?g|gif))(?=["\)])', re.I)  # HTML과 마크다운 그림

# 코랩에서 준비 셀이 필요한 노트북과 설치할 패키지입니다. 파일명을 바꾸면 여기도 고칩니다.
SETUP = {
    "03_과적합과_불균형_그리고_저장.ipynb": 'koreanize-matplotlib',
    "04_시계열_데이터_다루기.ipynb": 'koreanize-matplotlib',
    "05_RNN과_LSTM_그리고_이상_탐지.ipynb": '',
    "06_이미지와_CNN_기초.ipynb": 'koreanize-matplotlib gdown',
    "07_전이학습과_데이터_증강.ipynb": 'koreanize-matplotlib gdown',
    "08_객체탐지_입문.ipynb": 'koreanize-matplotlib gdown ultralytics==8.4.211 pi-heif',
    "09_객체탐지_커스텀_학습.ipynb": 'koreanize-matplotlib gdown ultralytics==8.4.211 pi-heif',
    "실습/P02_점검일지유사사례-11/미니실습_점검일지_유사사례.ipynb": '"transformers>=4.57,<5"',
    "실습/P09_팬모터고장경보-5/미니실습_팬모터_고장경보.ipynb": 'koreanize-matplotlib',
    "실습/P11_사이클타임경보-4/미니실습_사이클타임_경보.ipynb": 'koreanize-matplotlib',
    "실습/강판결함탐지-9/미니실습_강판결함_탐지.ipynb": 'koreanize-matplotlib gdown ultralytics==8.4.211 pi-heif',
    "실습/부품사진OKNG-7/미니실습_부품사진_OKNG.ipynb": 'koreanize-matplotlib gdown',
    "실습/자전거대여LSTM-5/미니실습_자전거대여_LSTM.ipynb": '',
    "추가학습/삼성전자 주식가격 예측 프로젝트.ipynb": 'finance-datareader "pandas<3"',
}


def setup_cell(name):
    folder = posixpath.join("/content/lab4dx_deep_learning", posixpath.dirname(name)).rstrip("/")
    note = "이 실습의 폴더로 이동합니다." if posixpath.dirname(name) else "데이터와 그림이 있는 폴더로 이동합니다."
    source = f'''# 코랩에서만 필요한 준비 셀입니다. 내 PC에서는 실행해도 아무 일도 하지 않습니다.
import os
import sys

if "google.colab" in sys.modules:
    if not os.path.exists("/content/lab4dx_deep_learning"):
        !git clone -q --depth 1 https://github.com/rlaalstn1504/lab4dx_deep_learning.git /content/lab4dx_deep_learning
    os.chdir("{folder}")  # {note}
'''
    if SETUP[name]:
        source += f"    !pip install -q {SETUP[name]}\n"
    lines = source.rstrip("\n").splitlines(keepends=True)
    return {"cell_type": "code", "execution_count": None, "id": "colab_setup", "metadata": {}, "outputs": [], "source": lines}


def git(*args, data=None, env=None):
    result = subprocess.run(["git", *args], input=data, env=env, check=True, stdout=subprocess.PIPE)
    return result.stdout


def text(*args, **kwargs):
    return git(*args, **kwargs).decode("utf-8").strip()


def convert(raw, name, files):
    """노트북 name의 상대 경로 그림을 깃허브 주소로 바꿉니다. files는 main에 있는 파일 목록입니다."""
    folder = posixpath.dirname(name)

    def to_url(match):
        path = posixpath.normpath(posixpath.join(folder, unquote(match[2])))
        return f"{match[1]}{RAW}{quote(path)}" if path in files else match[0]

    nb = json.loads(raw)
    count = 0
    for cell in nb["cells"]:
        if cell["cell_type"] != "markdown":
            continue
        source = "".join(cell["source"])
        changed = IMAGE.sub(to_url, source)
        if changed != source:
            count += changed.count(RAW) - source.count(RAW)
            cell["source"] = changed.splitlines(keepends=True)
    if name in SETUP:
        nb["cells"].insert(1, setup_cell(name))  # 맨 위 코랩 버튼 바로 아래에 넣습니다.
    return (json.dumps(nb, ensure_ascii=False, indent=1) + "\n").encode("utf-8"), count


def main():
    os.chdir(Path(__file__).resolve().parent)
    if text("status", "--porcelain", "--", "*.ipynb"):
        print("주의: 커밋하지 않은 노트북 수정은 반영되지 않습니다.")
    with tempfile.TemporaryDirectory() as folder:
        env = {**os.environ, "GIT_INDEX_FILE": str(Path(folder) / "index")}  # 작업 중인 스테이징을 건드리지 않습니다.
        git("read-tree", "main", env=env)
        files = set(git("ls-tree", "-r", "-z", "--name-only", "main").decode("utf-8").split("\0"))
        if SETUP.keys() - files:
            raise SystemExit(f"SETUP에 적힌 노트북이 main에 없습니다: {sorted(SETUP.keys() - files)}")
        for name in sorted(files):
            if not name.endswith(".ipynb"):
                continue
            converted, count = convert(git("show", f"main:{name}"), name, files)
            if count == 0 and name not in SETUP:
                continue
            blob = text("hash-object", "-w", "--stdin", data=converted)
            git("update-index", "--cacheinfo", f"100644,{blob},{name}", env=env)
            print(f"{name}: 그림 {count}곳")
        tree = text("write-tree", env=env)

    # 원격에만 colab이 있으면(새로 클론한 경우) 그 뒤에 이어서 커밋합니다.
    parent = None
    for ref in ("refs/heads/colab", "refs/remotes/origin/colab"):
        found = subprocess.run(["git", "rev-parse", "-q", "--verify", ref], stdout=subprocess.PIPE)
        if found.returncode == 0:
            parent = found.stdout.decode().strip()
            break
    if parent and text("rev-parse", f"{parent}^{{tree}}") == tree:
        git("update-ref", "refs/heads/colab", parent)
        print("바뀐 내용이 없습니다.")
        return
    message = f"코랩용 사본 갱신 (main {text('rev-parse', '--short', 'main')})"
    parents = ["-p", parent] if parent else []
    commit = text("commit-tree", tree, *parents, "-m", message)
    git("update-ref", "refs/heads/colab", commit)
    print("colab 브랜치를 갱신했습니다. git push origin main colab 으로 올리세요.")


if __name__ == "__main__":
    main()
