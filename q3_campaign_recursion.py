# 第 3 題：遞迴計算個人活動的累計廣告費
def recursive_daily_spend(daily_spends: list[float], index: int = 0) -> float:
    """使用遞迴加總每日廣告費串列。"""
    if index >= len(daily_spends):
        return 0.0
    return daily_spends[index] + recursive_daily_spend(daily_spends, index + 1)


def recursive_compounded_budget(day: int, base_budget: float, growth_rate: float = 0.0) -> float:
    """使用遞迴計算第 1 天到第 day 天的累計廣告預算（支援每日成長率）。"""
    if day <= 0:
        return 0.0
    if day == 1:
        return float(base_budget)
    current_day_budget = base_budget * ((1 + growth_rate) ** (day - 1))
    return recursive_compounded_budget(day - 1, base_budget, growth_rate) + current_day_budget


# 測試第 3 題
spends_q3 = [1200.0, 1500.0, 1350.0, 1800.0, 2000.0]
total_by_list = recursive_daily_spend(spends_q3)
total_by_days = recursive_compounded_budget(day=5, base_budget=1200.0, growth_rate=0.05)

print(f"每日花費 {spends_q3} 的遞迴累計總額：NT$ {total_by_list:,.2f}")
print(f"首日 1,200 元、日增 5% 連續 5 天遞迴累計：NT$ {total_by_days:,.2f}")
