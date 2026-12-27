"""为一组节目卡生成相对时间表。默认只预览，用 --save 另存新文件。"""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "来稿"
OUTPUT = ROOT / "时间表.txt"


def clock(seconds):
    minutes, rest = divmod(seconds, 60)
    return f"{minutes:02d}:{rest:02d}"


def read_cards():
    if SOURCE.is_symlink() or not SOURCE.is_dir():
        raise ValueError("请把普通文件夹「来稿」放在脚本旁边。")
    paths = sorted(SOURCE.glob("*.txt"))
    if not paths:
        raise ValueError("来稿里没有 .txt 节目卡。")
    cards = []
    for path in paths:
        if path.is_symlink() or not path.is_file() or path.stat().st_size > 4096:
            raise ValueError(f"{path.name}：请用不超过 4 KB 的普通小文件。")
        if not re.fullmatch(r"[0-9]{2}\.txt", path.name):
            raise ValueError(f"{path.name}：文件名需要两位数字和 .txt。")
        try:
            lines = path.read_text(encoding="utf-8-sig").splitlines()
        except UnicodeDecodeError:
            raise ValueError(f"{path.name}：请用 UTF-8 纯文本保存。") from None
        if len(lines) != 2 or not lines[0].strip():
            raise ValueError(f"{path.name}：第一行节目名，第二行时长，只写两行。")
        if not re.fullmatch(r"[0-9]{1,3}:[0-5][0-9]", lines[1].strip()):
            raise ValueError(f"{path.name}：请把时长写成分:秒，例如 2:05，秒数须为 00 到 59。")
        minutes, seconds = map(int, lines[1].split(":"))
        duration = minutes * 60 + seconds
        if duration == 0:
            raise ValueError(f"{path.name}：时长必须大于零。")
        cards.append((lines[0].strip(), duration))
    return cards


def schedule(cards, gap=0):
    elapsed = 0
    lines = []
    for number, (title, duration) in enumerate(cards):
        if number > 0 and gap > 0:
            lines.append(f"{clock(elapsed)}–{clock(elapsed + gap)}  换场")
            elapsed += gap
        start = elapsed
        elapsed += duration
        lines.append(f"{clock(start)}–{clock(elapsed)}  {title}")
    lines.append(f"共 {len(cards)} 项，合计 {clock(elapsed)}（分:秒）")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="只读节目卡，生成相对时间表。")
    parser.add_argument("--save", action="store_true", help="生成时间表.txt，不覆盖同名文件")
    parser.add_argument("--gap", type=int, default=0, help="相邻节目之间的换场秒数，默认 0")
    args = parser.parse_args()
    if args.gap < 0:
        parser.error("换场秒数不能小于零。")
    try:
        print(f"输入目录：{SOURCE}")
        report = schedule(read_cards(), args.gap)
        print(report)
        if not args.save:
            print("仅预览，未写文件。")
            return
        with OUTPUT.open("x", encoding="utf-8") as target:
            target.write(report + "\n")
        print(f"已保存：{OUTPUT}")
    except FileExistsError:
        parser.exit(1, "时间表.txt 已存在，未覆盖。请先给旧结果改名。\n")
    except PermissionError as error:
        parser.exit(1, f"没有读写权限：{error.filename}。请检查自己的练习目录。\n")
    except (OSError, ValueError) as error:
        parser.exit(1, str(error) + "\n")


if __name__ == "__main__":
    main()
