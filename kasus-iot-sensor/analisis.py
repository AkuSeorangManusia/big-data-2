import pandas as pd
import matplotlib.pyplot as plt


# Memuat data dari file CSV
def load_data(filepath: str) -> pd.DataFrame:
    df = pd.read_csv(filepath)
    df["waktu"] = pd.to_datetime(df["waktu"])
    df["jam"] = df["waktu"].dt.hour
    return df


# Analisis suhu per jam
def analisis_suhu_per_jam(df: pd.DataFrame) -> pd.DataFrame:
    suhu_per_jam = (
        df.groupby("jam")
        .agg(
            suhu_rata_rata=("suhu", "mean"),
            suhu_min=("suhu", "min"),
            suhu_max=("suhu", "max"),
            cahaya_rata_rata=("cahaya", "mean"),
        )
        .round(2)
    )

    return suhu_per_jam


# Analisis suhu tertinggi dan terendah
def analisis_suhu_ekstrem(df: pd.DataFrame) -> dict:
    idx_max = df["suhu"].idxmax()
    idx_min = df["suhu"].idxmin()

    return {
        "suhu_tertinggi": {
            "nilai": df.loc[idx_max, "suhu"],
            "waktu": df.loc[idx_max, "waktu"],
            "cahaya": df.loc[idx_max, "cahaya"],
        },
        "suhu_terendah": {
            "nilai": df.loc[idx_min, "suhu"],
            "waktu": df.loc[idx_min, "waktu"],
            "cahaya": df.loc[idx_min, "cahaya"],
        },
        "rentang_suhu": df["suhu"].max() - df["suhu"].min(),
        "suhu_rata_rata": df["suhu"].mean(),
    }


# Visualisasi suhu harian
def visualisasi_suhu_harian(df: pd.DataFrame, suhu_ekstrem: dict):
    fig, axes = plt.subplots(2, 1, figsize=(14, 10))

    # Grafik 1: Suhu dan Cahaya sepanjang hari
    ax1 = axes[0]
    ax2 = ax1.twinx()

    line1 = ax1.plot(df["waktu"], df["suhu"], "b-", linewidth=2, label="Suhu (°C)")
    ax1.fill_between(df["waktu"], df["suhu"], alpha=0.3)
    line2 = ax2.plot(
        df["waktu"], df["cahaya"], "orange", linewidth=2, label="Cahaya (lux)"
    )

    # Tandai suhu tertinggi dan terendah
    ax1.scatter(
        suhu_ekstrem["suhu_tertinggi"]["waktu"],
        suhu_ekstrem["suhu_tertinggi"]["nilai"],
        color="red",
        s=100,
        zorder=5,
        label="Suhu Tertinggi",
    )
    ax1.scatter(
        suhu_ekstrem["suhu_terendah"]["waktu"],
        suhu_ekstrem["suhu_terendah"]["nilai"],
        color="blue",
        s=100,
        zorder=5,
        label="Suhu Terendah",
    )

    ax1.set_xlabel("Waktu")
    ax1.set_ylabel("Suhu (°C)", color="blue")
    ax2.set_ylabel("Cahaya (lux)", color="orange")
    ax1.set_title("Suhu dan Cahaya Ruangan Sepanjang Hari")
    ax1.tick_params(axis="x", rotation=45)
    ax1.grid(True, alpha=0.3)

    lines = line1 + line2
    labels = [l.get_label() for l in lines]
    ax1.legend(lines, labels, loc="upper left")

    # Grafik 2: Suhu per jam (rata-rata)
    suhu_per_jam = analisis_suhu_per_jam(df)
    axes[1].bar(
        suhu_per_jam.index,
        suhu_per_jam["suhu_rata_rata"],
        color="steelblue",
        alpha=0.8,
        edgecolor="navy",
    )
    axes[1].axhline(
        y=suhu_ekstrem["suhu_rata_rata"],
        color="red",
        linestyle="--",
        label=f"Rata-rata: {suhu_ekstrem['suhu_rata_rata']:.1f}°C",
    )
    axes[1].set_xlabel("Jam")
    axes[1].set_ylabel("Suhu Rata-rata (°C)")
    axes[1].set_title("Suhu Rata-rata per Jam")
    axes[1].set_xticks(range(24))
    axes[1].grid(True, alpha=0.3, axis="y")
    axes[1].legend()

    plt.tight_layout()
    plt.show()


# Toby Fox - Hopes and Dreams
def main():
    # Load data
    print("=" * 60)
    print("ANALISIS DATA IoT SENSOR - SUHU & CAHAYA RUANGAN")
    print("=" * 60)

    df = load_data("kasus-iot-sensor/data.csv")
    print(f"\nTotal data: {len(df)} pembacaan sensor")
    print(f"Tanggal: {df['waktu'].dt.date.iloc[0]}")
    print(f"Interval: setiap 30 menit")

    # Analisis 1: Suhu per Jam
    print("\n" + "=" * 60)
    print("ANALISIS SUHU RUANGAN PER JAM")
    print("=" * 60)

    suhu_per_jam = analisis_suhu_per_jam(df)
    print("\nStatistik Suhu per Jam:")
    print(suhu_per_jam.to_string())

    jam_terpanas = suhu_per_jam["suhu_rata_rata"].idxmax()
    jam_terdingin = suhu_per_jam["suhu_rata_rata"].idxmin()
    print(
        f"\nJam terpanas: {jam_terpanas}:00 ({suhu_per_jam.loc[jam_terpanas, 'suhu_rata_rata']}°C)"
    )
    print(
        f"Jam terdingin: {jam_terdingin}:00 ({suhu_per_jam.loc[jam_terdingin, 'suhu_rata_rata']}°C)"
    )

    # Analisis 2: Suhu Tertinggi dan Terendah
    print("\n" + "=" * 60)
    print("ANALISIS SUHU TERTINGGI DAN TERENDAH")
    print("=" * 60)

    suhu_ekstrem = analisis_suhu_ekstrem(df)

    print(f"\nSUHU TERTINGGI:")
    print(f"   Nilai: {suhu_ekstrem['suhu_tertinggi']['nilai']}°C")
    print(f"   Waktu: {suhu_ekstrem['suhu_tertinggi']['waktu']}")
    print(f"   Cahaya saat itu: {suhu_ekstrem['suhu_tertinggi']['cahaya']} lux")

    print(f"\nSUHU TERENDAH:")
    print(f"   Nilai: {suhu_ekstrem['suhu_terendah']['nilai']}°C")
    print(f"   Waktu: {suhu_ekstrem['suhu_terendah']['waktu']}")
    print(f"   Cahaya saat itu: {suhu_ekstrem['suhu_terendah']['cahaya']} lux")

    print(f"\nRINGKASAN:")
    print(f"   Rentang suhu: {suhu_ekstrem['rentang_suhu']:.1f}°C")
    print(f"   Suhu rata-rata: {suhu_ekstrem['suhu_rata_rata']:.2f}°C")

    # Visualisasi
    print("\n" + "=" * 60)
    print("MEMBUAT VISUALISASI...")
    print("=" * 60)

    visualisasi_suhu_harian(df, suhu_ekstrem)

    print("\nAnalisis selesai.")


if __name__ == "__main__":
    main()
