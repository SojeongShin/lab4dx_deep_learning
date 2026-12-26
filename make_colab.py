"""main 브랜치의 노트북으로 코랩용 colab 브랜치를 만듭니다.

코랩은 설명 셀에서 폴더 안의 그림을 읽지 못하므로, 그림 주소만 깃허브 주소로 바꾼 사본을 둡니다.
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
    return (json.dumps(nb, ensure_ascii=False, indent=1) + "\n").encode("utf-8"), count


def main():
    os.chdir(Path(__file__).resolve().parent)
    if text("status", "--porcelain", "--", "*.ipynb"):
        print("주의: 커밋하지 않은 노트북 수정은 반영되지 않습니다.")
    with tempfile.TemporaryDirectory() as folder:
        env = {**os.environ, "GIT_INDEX_FILE": str(Path(folder) / "index")}  # 작업 중인 스테이징을 건드리지 않습니다.
        git("read-tree", "main", env=env)
        files = set(git("ls-tree", "-r", "-z", "--name-only", "main").decode("utf-8").split("\0"))
        for name in sorted(files):
            if not name.endswith(".ipynb"):
                continue
            converted, count = convert(git("show", f"main:{name}"), name, files)
            if count == 0:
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
