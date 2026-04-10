from __future__ import annotations

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def detect_fem_root(script_dir: Path) -> Path:
    candidates = [
        script_dir.parents[1],  # C:\Users\nadir\Desktop\FEM when running from final deck
        script_dir.parents[2] / "FEM",  # from workspace copy
    ]
    for candidate in candidates:
        if (candidate / "naca_package" / "case_studies").exists():
            return candidate
    raise FileNotFoundError("Could not locate FEM root for NACA case-study plot generation.")


def read_overall_mape(csv_path: Path) -> dict[int, float]:
    values: dict[int, float] = {}
    with csv_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            if row["skin"] != "overall":
                continue
            values[int(row["subcase"])] = float(row["mean_abs_percent_error"])
    return values


def main() -> None:
    script_dir = Path(__file__).resolve().parent
    presentation_root = script_dir.parent
    fem_root = detect_fem_root(script_dir)

    case01_csv = (
        fem_root
        / "naca_package"
        / "case_studies"
        / "01_cut_starter_symmetric_23pct"
        / "comparison"
        / "error_summary_with_moments.csv"
    )
    case02_csv = (
        fem_root
        / "naca_package"
        / "case_studies"
        / "02_cut_mesh_centroid_3pct"
        / "comparison"
        / "error_summary_with_moments.csv"
    )

    case01 = read_overall_mape(case01_csv)
    case02 = read_overall_mape(case02_csv)

    output_dir = presentation_root / "generated"
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "naca_hw1_correction_error_compare.png"

    labels = ["SC10", "SC20"]
    x = np.arange(len(labels))
    width = 0.32

    starter = [case01[10], case01[20]]
    corrected = [case02[10], case02[20]]

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(9, 5.6), dpi=170)

    bars1 = ax.bar(
        x - width / 2,
        starter,
        width,
        label="Starter symmetric homework",
        color="#c85a3a",
    )
    bars2 = ax.bar(
        x + width / 2,
        corrected,
        width,
        label="Mesh + centroid corrected homework",
        color="#204a87",
    )

    ax.set_title("NACA HW1 Error: Uncorrected vs Corrected Homework", fontsize=15, weight="bold")
    ax.set_ylabel("Overall MAPE (%)", fontsize=11)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=11)
    ax.legend(frameon=True, fontsize=10, loc="upper right")
    ax.set_ylim(0, max(starter) * 1.25)
    ax.text(
        0.02,
        0.96,
        "Same FEM cut in both cases\nOnly homework geometry/centroid changed",
        transform=ax.transAxes,
        va="top",
        ha="left",
        fontsize=10,
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#f6efe4", edgecolor="#c7b58a"),
    )

    for bars in (bars1, bars2):
        for bar in bars:
            height = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height + 0.5,
                f"{height:.1f}%",
                ha="center",
                va="bottom",
                fontsize=10,
                weight="bold",
            )

    fig.tight_layout()
    fig.savefig(output_path, bbox_inches="tight")
    plt.close(fig)
    print(output_path)


if __name__ == "__main__":
    main()
