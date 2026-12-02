# q1_ad_report.py


def ad_report(impressions, clicks, target=3.0):
    if impressions == 0:
        return (None, False)
    ctr = clicks / impressions * 100
    passed = ctr >= target
    return (ctr, passed)


def main():
    student_id = "T0123456"
    # 依學號末 4 碼設定 a, b, c, s（若學號含英文字母，可改用 digits = [int(ch) for ch in student_id if ch.isdigit()]）
    digits = [int(ch) for ch in student_id if ch.isdigit()]
    a, b, c, s = digits[-4], digits[-3], digits[-2], digits[-1]

    ads = [
        ("搜尋廣告", 1000 + 100 * a, 30 + 5 * b),
        ("社群廣告", 1200 + 100 * b, 24 + 4 * c),
        ("影音廣告", 0, 0),
    ]
    target = 2.5 + 0.1 * c

    print(f"學號：{student_id}")
    print(f"CTR門檻：{target:.2f}%")

    passed_count = 0
    for name, impressions, clicks in ads:
        ctr, passed = ad_report(impressions, clicks, target=target)
        if passed:
            passed_count += 1
        ctr_text = "無曝光資料" if ctr is None else f"{ctr:.2f}%"
        print(f"{name}：曝光={impressions}，點擊={clicks}，CTR={ctr_text}，達標={passed}")

    print(f"達標廣告數：{passed_count}")

    default_res = ad_report(1000, 30)
    zero_click_res = ad_report(1000, 0)
    print(f"預設門檻測試：{default_res}")
    print(f"零點擊測試：{zero_click_res}")


if __name__ == "__main__":
    main()
