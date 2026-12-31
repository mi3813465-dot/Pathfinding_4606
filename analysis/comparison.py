"""Pretty-print comparison helper for benchmark results."""


def format_comparison_table(results: list[dict]) -> str:
    header = f"{'Algorithm':<22} | {'Found':<6} | {'Expanded':<9} | {'Len':<5} | {'Cost':<7} | {'Time (ms)':<9}"
    sep = "-" * len(header)
    lines = [header, sep]
    for r in results:
        lines.append(
            f"{r['algorithm']:<22} | {str(r['found']):<6} | {r['expanded']:<9} | "
            f"{r['path_length']:<5} | {r['cost']:<7.2f} | {r['time_ms']:<9.2f}"
        )
    return "\n".join(lines)