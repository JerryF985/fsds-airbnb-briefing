"""Teaching runner: invokes existing project functions; not for submission."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from analysis import load, occupancy, borough_table, spatial, metrics, figure1, figure2, figure3

def main():
    print("1. Download and load datasets; classify listings", flush=True)
    df, active, entire, pros, total, boroughs = load(2025)
    print("2. Calculate occupancy scenarios", flush=True)
    models = occupancy(entire)
    print(models.to_string(index=False))
    print("3. Join borough housing data", flush=True)
    by_boro = borough_table(entire, boroughs)
    print("4. Calculate distances", flush=True)
    pts, centre, dist = spatial(entire)
    print("5. Inspect metrics", flush=True)
    for key, value in metrics(df, active, entire, pros, total, by_boro, dist).items():
        print(f"{key}: {value}")
    print("6. Generate local preview figures", flush=True)
    output = Path("outputs")
    output.mkdir(exist_ok=True)
    for name, make in [("occupancy", lambda: figure3(models)), ("boroughs", lambda: figure2(by_boro)), ("density", lambda: figure1(pts, centre, dist))]:
        fig = make()
        fig.savefig(output / f"{name}.png", dpi=150, bbox_inches="tight")
        plt.close(fig)
    print("Preview complete. Final figures must be generated in QMD.")

if __name__ == "__main__":
    main()
