"""Create a new assessment without modifying existing work."""
import argparse
from pathlib import Path
from shutil import copyfile

SKILLS = Path(__file__).resolve().parents[2]


def main():
    parser = argparse.ArgumentParser(description="기술영향평가 작업 폴더 생성")
    parser.add_argument("root", type=Path)
    parser.add_argument("--request", required=True, type=Path)
    args = parser.parse_args()
    try:
        request = args.request.read_bytes()
        if not request.decode("utf-8-sig").strip():
            parser.error("의뢰 원문이 비었습니다")
        args.root.mkdir(mode=0o700, parents=True, exist_ok=False)
        for name in ("sources", "03_signals", "gates"):
            (args.root / name).mkdir()
        (args.root / "00_request.md").write_bytes(request)
        for src, dst in [
            ("ta-scope/templates/01_scope.md", "01_scope.md"),
            ("ta-consultation/templates/plan.md", "07_plan.md"),
            ("ta-consultation/templates/review.md", "07_review.md"),
        ]:
            copyfile(SKILLS / src, args.root / dst)
        (args.root / "_log.md").write_text("# 평가 진행 기록\n", encoding="utf-8")
        (args.root / ".gitignore").write_text("*\n", encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    print(args.root / "01_scope.md")


if __name__ == "__main__":
    main()
