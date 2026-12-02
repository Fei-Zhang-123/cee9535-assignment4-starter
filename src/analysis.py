"""Comparison of ERA5 and ECCC daily mean temperature at Sault Ste. Marie A, 1981-2010.
Reads data/raw/, writes figures and statistical tables to figures/ and results/."""
import os, sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(__file__))
from a4_compare import align, bias_table, eligible_years, bootstrap_bias_by_year
SEED = 9535
ROOT = os.path.join(os.path.dirname(__file__), "..")
RAW, FIG, RES = (os.path.join(ROOT, d) for d in ("data/raw", "figures", "results"))

def main():
    os.makedirs(FIG, exist_ok=True); os.makedirs(RES, exist_ok=True)
#    dm = pd.read_csv(os.path.join(RAW, "L8_nith_daymet_daily.csv"))
#    dm["date"] = pd.to_datetime(dm.year.astype(str), format="%Y") + pd.to_timedelta(dm.yday - 1, unit="D")
#    am = annual_max(dm, "prcp_mm"); am = am[am.days >= 0.9 * 365]            # completeness rule for an annual statistic
#    obs = pd.read_csv(os.path.join(RAW, "london_cs_6144478_annual_max_24h_mm.csv")).set_index("year")["rain_24h_max_mm"]
#    df = align(obs, am["annual_max"])
 # ---- Read and check ERA5 hourly temperature ----
    era5 = pd.read_csv(os.path.join(RAW, "era5_temperature_46.48_-84.51_1981_2011.csv"), compression="zip")
    era5["valid_time"] = pd.to_datetime(era5["valid_time"], utc=True)
    era5["t2m"] = pd.to_numeric(era5["t2m"], errors="coerce")

    print("ERA5 records:", len(era5))
    print("ERA5 missing temperatures:", era5["t2m"].isna().sum())
    print("ERA5 grid coordinates:")
    print(era5[["latitude", "longitude"]].drop_duplicates())
    assert era5["valid_time"].is_unique, "Duplicate ERA5 timestamps"
    
        # ---- Convert ERA5 temperature from Kelvin to Celsius ----
    era5["temperature_C"] = era5["t2m"] - 273.15

    # ---- Aggregate hourly temperature to climatological days ----
    era5["date"] = (era5["valid_time"] - pd.Timedelta(hours=7)).dt.tz_localize(None).dt.normalize()

    daily = era5.groupby("date")["temperature_C"].agg(["min", "max", "count"])

    grid = ((daily["min"] + daily["max"]) / 2).where(daily["count"] == 24)
    grid = grid.loc["1981-01-01":"2010-12-31"]

    print("ERA5 valid daily records:", grid.notna().sum())

        # ---- Read and check ECCC daily temperature ----
    eccc = pd.read_csv(os.path.join(RAW, "eccc_daily_6057592_1981_2010.csv"))

    eccc["date"] = pd.to_datetime(eccc["LOCAL_DATE"]).dt.normalize()
    eccc["MEAN_TEMPERATURE"] = pd.to_numeric(eccc["MEAN_TEMPERATURE"], errors="coerce")

    flags = eccc["MEAN_TEMPERATURE_FLAG"].astype("string").fillna("").str.strip()
    
    print("ECCC records:", len(eccc))
    print("ECCC missing temperatures:", eccc["MEAN_TEMPERATURE"].isna().sum())
    print("ECCC temperature flags:", flags.value_counts().to_dict())

    assert eccc["date"].is_unique, "Duplicate ECCC dates"

    eccc["obs"] = eccc["MEAN_TEMPERATURE"].where(flags.eq(""))
    obs = eccc.set_index("date")["obs"].sort_index()
    obs = obs.loc["1981-01-01":"2010-12-31"]

    # ---- Align ERA5 and ECCC daily temperature ----
    df = align(obs, grid)
    df.index.name = "date"
    df = df.reset_index()
    df = df.rename(columns={"a": "obs", "b": "grid"})

    # ---- Select eligible years using the 90% completeness rule ----
    years = eligible_years(df)
    df["year"] = df["date"].dt.year
    df = df[df["year"].isin(years)].copy()

    print("Eligible years:", len(years))
    print("Common daily records:", len(df))
    print("Common period:", df["date"].min(), "to", df["date"].max())

    assert len(years) >= 5, "Fewer than five eligible common years"



    assert era5["valid_time"].is_unique, "Duplicate ERA5 timestamps"
#    bt = bias_table(df.a, df.b); ci = bootstrap_ci((df.b - df.a).values, seed=SEED)
#    q10 = (gumbel_quantile(df.a, 10), gumbel_quantile(df.b, 10)); mk = (mann_kendall(df.a.values), mann_kendall(df.b.values))
#    table = pd.DataFrame([dict(common_years=bt["n"], first_year=int(df.index.min()), last_year=int(df.index.max()), mean_station_mm=bt["mean_obs"], mean_grid_mm=bt["mean_grid"],
 #                              bias_mm=bt["bias"], bias_lo=ci[1], bias_hi=ci[2], ratio=bt["ratio"], pearson=bt["pearson"], rmse_mm=bt["rmse"],
 #                              gumbel10_station_mm=q10[0], gumbel10_grid_mm=q10[1], sen_station=mk[0]["sen_slope"], sen_grid=mk[1]["sen_slope"], mk_p_station=mk[0]["p"], mk_p_grid=mk[1]["p"])])
#    table.round(3).T.to_csv(os.path.join(RES, "compare_table.csv"), header=["value"])

    # ---- Calculate comparison statistics ----
    bt = bias_table(df["obs"], df["grid"])

    ci = bootstrap_bias_by_year(
        df, year_col="year", obs="obs", grid="grid",
        B=2000, level=0.95, seed=SEED
    )

    # ---- Create statistical results table ----
    table = pd.DataFrame([dict(
        common_years=len(years),
        common_days=bt["n"],
        first_year=min(years),
        last_year=max(years),
        mean_station_C=bt["mean_obs"],
        mean_grid_C=bt["mean_grid"],
        bias_C=bt["bias"],
        bias_lo=ci[1],
        bias_hi=ci[2],
        pearson=bt["pearson"],
        rmse_C=bt["rmse"]
    )])

    table.round(4).T.to_csv(os.path.join(RES, "compare_table.csv"), header=["value"])

    print(table.T)
    
      # ---- Monthly temperature seasonal cycle ----
    df["month"] = df["date"].dt.month

    seasonal = df.groupby("month")[["obs", "grid"]].mean()
    seasonal["bias_C"] = seasonal["grid"] - seasonal["obs"]

    seasonal.round(4).to_csv(os.path.join(RES, "seasonal_cycle.csv"))

    print("\nMonthly seasonal cycle:")
    print(seasonal.round(4))  
    
        
#    fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
#    ax[0].plot(df.index, df.a, "o-", ms=4, lw=1, label="London CS station, 24 h annual maximum")
#    ax[0].plot(df.index, df.b, "s-", ms=4, lw=1, label="Daymet basin average, daily annual maximum")
#    ax[0].set_xlabel("year"); ax[0].set_ylabel("annual maximum (mm)"); ax[0].legend(fontsize=8, frameon=False)
#    m = max(df.a.max(), df.b.max()) * 1.05; ax[1].scatter(df.a, df.b, s=18); ax[1].plot([0, m], [0, m], color="grey", lw=0.8)
#    ax[1].set_xlabel("station annual maximum (mm)"); ax[1].set_ylabel("gridded annual maximum (mm)")
#    fig.tight_layout(); fig.savefig(os.path.join(FIG, "compare.png"), dpi=160)

    # ---- Time series and scatter plot ----
    fig, ax = plt.subplots(1, 2, figsize=(12, 4))

    ax[0].plot(df["date"], df["obs"], lw=0.5, label="ECCC station")
    ax[0].plot(df["date"], df["grid"], lw=0.5, alpha=0.7, label="ERA5")

    ax[0].set_xlabel("Year")
    ax[0].set_xlim(pd.Timestamp("1981-01-01"), pd.Timestamp("2010-12-31"))
    ax[0].set_xticks(pd.date_range("1981-01-01", "2010-12-31", freq="5YS"))
    ax[0].set_xticklabels(["1981", "1986", "1991", "1996", "2001", "2006"])
    ax[0].set_ylabel("Daily mean temperature (°C)")
    ax[0].set_title("Daily temperature, 1981-2010")
    ax[0].legend(fontsize=8, frameon=False)

    lo = min(df["obs"].min(), df["grid"].min()) - 2
    hi = max(df["obs"].max(), df["grid"].max()) + 2

    ax[1].scatter(df["obs"], df["grid"], s=5, alpha=0.3)
    ax[1].plot([lo, hi], [lo, hi], color="grey", lw=0.8, linestyle="--", label="1:1 line")

    ax[1].set_xlim(lo, hi)
    ax[1].set_ylim(lo, hi)
    ax[1].set_xlabel("ECCC daily mean temperature (°C)")
    ax[1].set_ylabel("ERA5 daily mean temperature (°C)")
    ax[1].set_title("ERA5 vs. ECCC")
    ax[1].text(
        0.05, 0.82,
        f"r = {bt['pearson']:.3f}\n"
        f"RMSE = {bt['rmse']:.2f} °C\n"
        f"Bias = {bt['bias']:+.2f} °C",
        transform=ax[1].transAxes,
        fontsize=9,
        verticalalignment="top"
    )   
    ax[1].legend(frameon=False)

    fig.suptitle("Sault Ste. Marie A, 1981-2010")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "compare.png"), dpi=160)
    plt.close(fig)


        # ---- Plot monthly seasonal cycle ----
    fig, ax = plt.subplots(figsize=(8, 4))

    ax.plot(seasonal.index, seasonal["obs"], "o-", label="ECCC station")
    ax.plot(seasonal.index, seasonal["grid"], "s-", label="ERA5")

    ax.set_xlabel("Month")
    ax.set_ylabel("Mean temperature (°C)")
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                       "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])

    ax.set_title("Seasonal cycle at Sault Ste. Marie A (1981-2010)")
    ax.legend(frameon=False)
    ax.grid(alpha=0.3)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "seasonal_cycle.png"), dpi=160)
    plt.close(fig)

    

    # ---- checks ----
#    assert len(df) >= 5, "fewer than five common years"
#    assert os.path.exists(os.path.join(FIG, "compare.png")) and os.path.exists(os.path.join(RES, "compare_table.csv")), "outputs missing"
#    assert np.isfinite(table.to_numpy(dtype=float)).all(), "non-finite number in the results table"
#    assert 0.5 < bt["ratio"] < 1.5, "ratio of means outside the plausible range for this example"
#    print("done:", os.path.join(FIG, "compare.png"), os.path.join(RES, "compare_table.csv"))

    # ---- checks ----
    assert len(years) >= 5, "Fewer than five common years"

    assert os.path.exists(os.path.join(FIG, "compare.png")) and os.path.exists(os.path.join(RES, "compare_table.csv")), "Outputs missing"

    assert np.isfinite(table.to_numpy(dtype=float)).all(), "Non-finite number in the results table"

    assert df["date"].is_unique, "Duplicate paired dates"

    assert df[["obs", "grid"]].notna().all().all(), "Missing paired temperatures"

    assert len(seasonal) == 12, "Incomplete seasonal cycle"

    assert os.path.exists(os.path.join(FIG, "seasonal_cycle.png")) and os.path.exists(os.path.join(RES, "seasonal_cycle.csv")), "Seasonal outputs missing"

    print("done:", os.path.join(FIG, "compare.png"), os.path.join(RES, "compare_table.csv"))



if __name__ == "__main__":
    main()
