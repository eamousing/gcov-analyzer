import argparse
from .analyzer import analyze_gcov_directory, write_reports


def main():
    parser = argparse.ArgumentParser(
        prog="gcov-analyzer",
        description="A CLI tool to analyze .gcov files and generate coverage reports",
    )

    parser.add_argument(
        "--input",
        "-i",
        required=True,
        type=str,
        help="Path to the directory containing .gcov files to analyze",
    )
    parser.add_argument(
        "--output",
        "-o",
        required=True,
        type=str,
        help="Path to the directory where the coverage reports will be saved",
    )

    args = parser.parse_args()

    print(f"Analyzing .gcov files in: {args.input}")
    summary = analyze_gcov_directory(args.input)
    write_reports(summary, args.output)
    print(f"Reports written to: {args.output}")


if __name__ == "__main__":
    main()
