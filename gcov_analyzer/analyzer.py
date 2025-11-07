import os


def parse_gcov_file(file_path):
    """
    Parse a single .gcov file and calculate coverage stats
    """
    executable_lines = 0
    executed_lines = 0
    uncovered_lines = []
    procedures = {}
    unused_procedures = []

    with open(file_path, "r") as file:
        for line in file:
            parts = line.split(":", 2)
            if len(parts) < 3:
                continue

            count, _, code = parts
            count = count.strip()
            code = code.strip()

            if code and count not in ["-", "====="]:
                executable_lines += 1
                if count == "#####":
                    uncovered_lines.append(line.strip())
                elif count.isdigit():
                    executed_lines += 1

                if code.startswith(("subroutine", "function", "program")):
                    procedure_name = code.split()[1]
                    call_count = 0 if count == "#####" else int(count)
                    procedures[procedure_name] = call_count
                    if call_count == 0:
                        unused_procedures.append(procedure_name)

    return (
        executable_lines,
        executed_lines,
        uncovered_lines,
        procedures,
        unused_procedures,
    )


def analyze_gcov_directory(directory):
    """
    Analyze all .gcov files in a directory and summarize coverage stats
    """
    total_executable_lines = 0
    total_executed_lines = 0
    file_reports = {}

    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith(".gcov"):
                file_path = os.path.join(root, file)
                (
                    executable_lines,
                    executed_lines,
                    uncovered_lines,
                    procedures,
                    unused_procedures,
                ) = parse_gcov_file(file_path)
                total_executable_lines += executable_lines
                total_executed_lines += executed_lines

                file_reports[file_path] = {
                    "executable_lines": executable_lines,
                    "executed_lines": executed_lines,
                    "uncovered_lines": uncovered_lines,
                    "procedures": procedures,
                    "unused_procedures": unused_procedures,
                    "coverage_percentage": (
                        (executed_lines / executable_lines * 100)
                        if executable_lines > 0
                        else 0
                    ),
                }

    coverage_percentage = (
        (total_executed_lines / total_executable_lines * 100)
        if total_executable_lines > 0
        else 0
    )

    return {
        "total_executable_lines": total_executable_lines,
        "total_executed_lines": total_executed_lines,
        "coverage_percentage": coverage_percentage,
        "file_reports": file_reports,
    }


def write_reports(summary, output_dir):
    """
    Write a main summary report and detailed reports for each file.
    """
    os.makedirs(output_dir, exist_ok=True)

    main_report_path = os.path.join(output_dir, "coverage_summary.txt")
    with open(main_report_path, "w") as main_report:
        main_report.write("=== Main Coverage Summary ===\n")
        main_report.write(
            f"Total Executable Lines: {summary['total_executable_lines']}\n"
        )
        main_report.write(f"Executed Lines: {summary['total_executed_lines']}\n")
        main_report.write(
            f"Coverage Percentage: {summary['coverage_percentage']:.2f}%\n"
        )
        main_report.write("\nDetailed Reports:\n")
        for file_path, file_stats in summary["file_reports"].items():
            main_report.write(
                f"- {file_path}: {file_stats['coverage_percentage']:.2f}%\n"
            )

    for file_path, file_stats in summary["file_reports"].items():
        file_name = os.path.basename(file_path).replace(".gcov", "_report.txt")
        detailed_report_path = os.path.join(output_dir, file_name)
        with open(detailed_report_path, "w") as detailed_report:
            detailed_report.write(f"=== Detailed Report for {file_path} ===\n")
            detailed_report.write(
                f"Executable Lines: {file_stats['executable_lines']}\n"
            )
            detailed_report.write(f"Executed Lines: {file_stats['executed_lines']}\n")
            detailed_report.write(
                f"Coverage Percentage: {file_stats['coverage_percentage']:.2f}%\n"
            )
            detailed_report.write("\nUncovered Lines:\n")
            for line in file_stats["uncovered_lines"]:
                detailed_report.write(f"{line}\n")
            detailed_report.write("\nProcedures and Call Counts:\n")
            for procedure, calls in file_stats["procedures"].items():
                detailed_report.write(f"{procedure}: {calls} call(s)\n")
            detailed_report.write("\nUnused Procedures:\n")
            if file_stats["unused_procedures"]:
                for unused in file_stats["unused_procedures"]:
                    detailed_report.write(f"{unused}\n")
            else:
                detailed_report.write("None\n")
