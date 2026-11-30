"""Compare the pinned QA snapshots with upstream main and stage updates."""

import argparse
import os
from pathlib import Path
import re
import subprocess


INDEX = Path("repositorios-analisados/README.md")
ENTRY = re.compile(
    r"(?P<prefix>^\| [^|]+ \| \[(?P<folder>[\w.-]+)\]\(\./(?P=folder)/\) \| )"
    r"\[`[0-9a-f]{7}`\]\((?P<url>https://github\.com/[\w.-]+/[\w.-]+)"
    r"/tree/(?P<sha>[0-9a-f]{40})\)(?P<suffix> \|$)",
    re.MULTILINE,
)


def git(*args, capture=True):
    result = subprocess.run(
        ["git", *map(str, args)], check=True, text=True,
        stdout=subprocess.PIPE if capture else None,
    )
    return result.stdout.strip() if capture else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Stage changed snapshots.")
    args = parser.parse_args()
    if args.apply and git("status", "--porcelain"):
        raise SystemExit("A atualização exige uma cópia de trabalho limpa.")

    index = INDEX.read_text(encoding="utf-8")
    entries = list(ENTRY.finditer(index))
    folders = {entry["folder"] for entry in entries}
    tracked_folders = set(git("ls-tree", "-d", "--name-only", "HEAD:repositorios-analisados").splitlines())
    if not entries or len(entries) != len(folders) or folders != tracked_folders:
        raise SystemExit("O índice deve mapear exatamente as pastas rastreadas.")

    updates = {}
    for entry in entries:
        folder, url, pinned = entry["folder"], entry["url"], entry["sha"]
        remote = git("ls-remote", "--exit-code", url + ".git", "refs/heads/main")
        latest = remote.split()[0]
        if latest == pinned:
            continue
        if args.apply:
            git("fetch", "--no-tags", "--depth=1", url + ".git", "refs/heads/main", capture=False)
            latest = git("rev-parse", "FETCH_HEAD")
            if latest == pinned:
                continue
            tree_entries = git("ls-tree", "-r", latest).splitlines()
            if not tree_entries or any(line.startswith("160000 ") for line in tree_entries):
                raise SystemExit(f"Origem vazia ou com submódulos: {url}")
        updates[folder] = latest
        print(f"{folder}: {pinned[:7]} → {latest[:7]}")

    if not updates:
        print("As cópias de QA estão em dia.")
        return
    if not args.apply:
        return
    for folder, latest in updates.items():
        path = f"{INDEX.parent.as_posix()}/{folder}/"
        git("rm", "-r", "--cached", "--quiet", "--", path)
        git("read-tree", f"--prefix={path}", latest)
        actual = git("rev-parse", f"{git('write-tree')}:{path.rstrip('/')}")
        if actual != git("rev-parse", f"{latest}^{{tree}}"):
            raise SystemExit(f"A cópia preparada diverge da origem: {folder}")

    def update_entry(entry):
        latest = updates.get(entry["folder"])
        if latest is None:
            return entry[0]
        return f'{entry["prefix"]}[`{latest[:7]}`]({entry["url"]}/tree/{latest}){entry["suffix"]}'

    INDEX.write_text(ENTRY.sub(update_entry, index), encoding="utf-8", newline="\n")
    git("add", "--", INDEX)


if __name__ == "__main__":
    if os.name == "nt":
        import sys
        sys.stdout.reconfigure(encoding="utf-8")
    main()
