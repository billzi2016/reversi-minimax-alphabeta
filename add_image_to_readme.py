from pathlib import Path


README_PATH = Path("README.md")
GAMES_DIR = Path("games")
START_MARKER = "<!-- GAMES_IMAGES_START -->"
END_MARKER = "<!-- GAMES_IMAGES_END -->"


def sorted_game_dirs():
    # 动态读取 games 目录，只选择名称为三位数字的对局目录。
    if not GAMES_DIR.exists():
        return []
    return sorted(
        [path for path in GAMES_DIR.iterdir() if path.is_dir() and path.name.isdigit()],
        key=lambda path: int(path.name),
    )


def sorted_images(game_dir):
    # 每盘棋里的 jpg 图片按文件名编号顺序写入 README。
    return sorted(game_dir.glob("*.jpg"), key=lambda path: path.name)


def build_images_section():
    lines = [START_MARKER, "", "## 三次 Test", ""]
    for test_number, game_dir in enumerate(sorted_game_dirs()[:3], start=1):
        lines.append(f"### Test {test_number}")
        lines.append("")
        images = sorted_images(game_dir)
        if not images:
            lines.append("_这个对局目录里还没有 jpg 图片。_")
            lines.append("")
            continue
        for image in images:
            relative_path = image.as_posix()
            alt_text = f"Game {game_dir.name} Frame {image.stem}"
            lines.append(f"![{alt_text}]({relative_path})")
            lines.append("")
    lines.append(END_MARKER)
    lines.append("")
    return "\n".join(lines)


def replace_or_append_section(readme_text, section):
    # 如果 README 已经有自动生成区块，就只替换该区块，避免重复追加图片。
    start = readme_text.find(START_MARKER)
    end = readme_text.find(END_MARKER)
    if start != -1 and end != -1 and start < end:
        end += len(END_MARKER)
        return readme_text[:start].rstrip() + "\n\n" + section.rstrip() + "\n" + readme_text[end:].lstrip()
    return readme_text.rstrip() + "\n\n" + section


def main():
    if README_PATH.exists():
        readme_text = README_PATH.read_text(encoding="utf-8")
    else:
        readme_text = "# reversi-minimax-alphabeta\n"

    section = build_images_section()
    README_PATH.write_text(replace_or_append_section(readme_text, section), encoding="utf-8")
    print("README image section updated.")


if __name__ == "__main__":
    main()
