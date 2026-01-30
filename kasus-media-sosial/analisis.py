import pandas as pd
import matplotlib.pyplot as plt


# Memuat data dari file CSV
def load_data(filepath: str) -> pd.DataFrame:
    df = pd.read_csv(filepath)
    df["tanggal"] = pd.to_datetime(df["tanggal"])
    return df


# Analisis hashtag
def analisis_hashtag_populer(df: pd.DataFrame) -> pd.DataFrame:
    hashtag_stats = (
        df.groupby("hashtag")
        .agg(
            jumlah_postingan=("postingan", "count"),
            total_komentar=("komentar", "sum"),
            rata_rata_komentar=("komentar", "mean"),
        )
        .round(2)
    )

    hashtag_stats = hashtag_stats.sort_values("jumlah_postingan", ascending=False)
    return hashtag_stats


# Analisis komentar per hari
def analisis_komentar_per_hari(df: pd.DataFrame) -> pd.DataFrame:
    komentar_harian = (
        df.groupby("tanggal")
        .agg(
            jumlah_postingan=("postingan", "count"),
            total_komentar=("komentar", "sum"),
            rata_rata_komentar=("komentar", "mean"),
        )
        .round(2)
    )

    return komentar_harian


# Visualisasi hashtag populer
def visualisasi_hashtag_populer(hashtag_stats: pd.DataFrame):
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # Grafik 1: Jumlah postingan per hashtag
    top_10 = hashtag_stats.head(10)
    axes[0].barh(top_10.index, top_10["jumlah_postingan"], color="steelblue")
    axes[0].set_xlabel("Jumlah Postingan")
    axes[0].set_ylabel("Hashtag")
    axes[0].set_title("Top 10 Hashtag Berdasarkan Jumlah Postingan")
    axes[0].invert_yaxis()

    # Grafik 2: Total komentar per hashtag
    axes[1].barh(top_10.index, top_10["total_komentar"], color="coral")
    axes[1].set_xlabel("Total Komentar")
    axes[1].set_ylabel("Hashtag")
    axes[1].set_title("Top 10 Hashtag Berdasarkan Total Komentar")
    axes[1].invert_yaxis()

    plt.tight_layout()
    plt.show()


# Visualisasi komentar harian
def visualisasi_komentar_harian(komentar_harian: pd.DataFrame):
    fig, axes = plt.subplots(2, 1, figsize=(12, 8))

    # Grafik 1: Total komentar per hari
    axes[0].plot(
        komentar_harian.index,
        komentar_harian["total_komentar"],
        marker="o",
        color="steelblue",
        linewidth=2,
    )
    axes[0].set_xlabel("Tanggal")
    axes[0].set_ylabel("Total Komentar")
    axes[0].set_title("Total Komentar per Hari")
    axes[0].tick_params(axis="x", rotation=45)
    axes[0].grid(True, alpha=0.3)

    # Grafik 2: Rata-rata komentar per postingan per hari
    axes[1].bar(
        komentar_harian.index,
        komentar_harian["rata_rata_komentar"],
        color="coral",
        alpha=0.8,
    )
    axes[1].set_xlabel("Tanggal")
    axes[1].set_ylabel("Rata-rata Komentar per Postingan")
    axes[1].set_title("Rata-rata Komentar per Postingan per Hari")
    axes[1].tick_params(axis="x", rotation=45)
    axes[1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()


# Toby Fox - Hopes and Dreams
def main():
    # Load data
    print("=" * 60)
    print("ANALISIS DATA MEDIA SOSIAL")
    print("=" * 60)

    df = load_data("kasus-media-sosial/data.csv")
    print(f"\nTotal data: {len(df)} postingan")
    print(f"Periode: {df['tanggal'].min().date()} s/d {df['tanggal'].max().date()}")

    # Analisis 1: Hashtag Populer
    print("\n" + "=" * 60)
    print("ANALISIS HASHTAG POPULER")
    print("=" * 60)

    hashtag_stats = analisis_hashtag_populer(df)
    print("\nStatistik Hashtag:")
    print(hashtag_stats.to_string())

    print(f"\nHashtag terpopuler: {hashtag_stats.index[0]}")
    print(f"   - Jumlah postingan: {hashtag_stats.iloc[0]['jumlah_postingan']}")
    print(f"   - Total komentar: {hashtag_stats.iloc[0]['total_komentar']}")

    # Analisis 2: Komentar per Hari
    print("\n" + "=" * 60)
    print("ANALISIS KOMENTAR PER HARI")
    print("=" * 60)

    komentar_harian = analisis_komentar_per_hari(df)
    print("\nStatistik Komentar Harian:")
    print(komentar_harian.to_string())

    hari_terbanyak = komentar_harian["total_komentar"].idxmax()
    print(f"\nHari dengan komentar terbanyak: {hari_terbanyak.date()}")
    print(
        f"   - Total komentar: {komentar_harian.loc[hari_terbanyak, 'total_komentar']}"
    )

    # Visualisasi
    print("\n" + "=" * 60)
    print("MEMBUAT VISUALISASI...")
    print("=" * 60)

    visualisasi_hashtag_populer(hashtag_stats)
    visualisasi_komentar_harian(komentar_harian)

    print("\nAnalisis selesai.")


if __name__ == "__main__":
    main()
