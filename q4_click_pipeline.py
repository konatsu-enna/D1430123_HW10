# 第 4 題：清理素材點擊資料並產生排名
def rank_creative_clicks(raw_records: list[tuple[str, int | str]]) -> list[dict]:
    """清理素材名稱與點擊數，彙總後依點擊數降冪排名。"""
    aggregated: dict[str, int] = {}

    for creative, clicks in raw_records:
        clean_name = str(creative).strip().title()
        if not clean_name:
            continue
        try:
            clean_clicks = int(clicks)
        except (ValueError, TypeError):
            clean_clicks = 0
        if clean_clicks < 0:
            clean_clicks = 0

        aggregated[clean_name] = aggregated.get(clean_name, 0) + clean_clicks

    total_clicks = sum(aggregated.values())
    sorted_items = sorted(aggregated.items(), key=lambda item: item[1], reverse=True)

    ranking = []
    for rank, (name, count) in enumerate(sorted_items, start=1):
        share = (count / total_clicks * 100) if total_clicks > 0 else 0.0
        ranking.append({
            "rank": rank,
            "creative": name,
            "clicks": count,
            "share_pct": share,
        })
    return ranking


# 測試第 4 題
raw_creatives = [
    ("  banner_a ", 420),
    ("Reel_B", "680"),
    ("banner_a", 310),
    ("Carousel_C", 540),
    ("reel_b", 120),
    ("  ", 999),
]

ranking_q4 = rank_creative_clicks(raw_creatives)
print("素材點擊排行榜：")
for item in ranking_q4:
    print(
        f"第 {item['rank']} 名：{item['creative']}｜"
        f"點擊數：{item['clicks']:,}｜占比：{item['share_pct']:.2f}%"
    )
