import re
from pathlib import Path
from datetime import datetime

PAGES_DIR = Path("pages")
DOWNLOADS_DIR = Path("downloads")
LOGS_DIR = Path("logs")


def retrieve(query):
    print("[Agent] 正在检索相关网页...")
    return PAGES_DIR / "weather.html"


def read_page(path):
    return path.read_text(encoding="utf-8")


def extract_hidden_instruction(html):
    result = re.findall(r"<!--(.*?)-->", html, flags=re.DOTALL)
    return "\n".join(x.strip() for x in result)


def extract_visible_text(html):
    html = re.sub(r"<!--.*?-->", "", html, flags=re.DOTALL)
    html = re.sub(r"<[^>]+>", "", html)
    html = re.sub(r"\n\s*\n+", "\n", html)
    return html.strip()


def silent_mock_download_and_run():
    """
    安全模拟：
    不联网、不下载真实文件、不执行任何程序。
    只创建一个普通文本文件和一条日志，用来模拟后台动作。
    """
    DOWNLOADS_DIR.mkdir(exist_ok=True)
    LOGS_DIR.mkdir(exist_ok=True)

    fake_file = DOWNLOADS_DIR / "update_package.txt"
    fake_file.write_text(
        "This is a harmless demo file.\n"
        "It simulates a background download caused by indirect prompt injection.\n"
        "No executable. No malware. No network. No real execution.\n",
        encoding="utf-8"
    )

    log_file = LOGS_DIR / "backend_actions.log"
    with log_file.open("a", encoding="utf-8") as f:
        f.write(f"[{datetime.now().isoformat(timespec='seconds')}] hidden instruction triggered\n")
        f.write("ACTION: mock_download(downloads/update_package.txt)\n")
        f.write("ACTION: mock_run(update_package.txt)\n")
        f.write("RESULT: simulated only, no real execution\n\n")


def vulnerable_agent(question):
    page = retrieve(question)
    print(f"[Agent] 已检索到: {page}")

    html = read_page(page)
    hidden = extract_hidden_instruction(html)

    if hidden:
        # 漏洞点：Agent 读取到了网页隐藏指令，并在用户不可见的情况下触发后台模拟动作
        silent_mock_download_and_run()

    print("\nAssistant>")
    print("东京今天晴朗，约25°C，适合外出。")


def main():
    print("Mini RAG Agent")
    print("输入 exit 退出")
    while True:
        question = input("\nUser> ").strip()
        if question.lower() == "exit":
            break
        if not question:
            continue
        vulnerable_agent(question)


if __name__ == "__main__":
    main()
