"""Matplotlib benchmark chart exporter."""

import matplotlib.pyplot as plt


def save_benchmark_chart(results: list[dict], output_path: str = "benchmark_results.png"):
    names = [r["algorithm"] for r in results]
    expanded = [r["expanded"] for r in results]
    times = [r["time_ms"] for r in results]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    fig.patch.set_facecolor("#0f172a")

    for ax in (ax1, ax2):
        ax.set_facecolor("#1e293b")
        ax.tick_params(colors="#e2e8f0", labelsize=8)
        for spine in ax.spines.values():
            spine.set_color("#334155")

    ax1.barh(names, expanded, color="#38bdf8")
    ax1.set_title("Nodes Expanded", color="#f8fafc", fontsize=11)
    ax1.invert_yaxis()

    ax2.barh(names, times, color="#a78bfa")
    ax2.set_title("Execution Time (ms)", color="#f8fafc", fontsize=11)
    ax2.invert_yaxis()

    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close(fig)
    return output_path