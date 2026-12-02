import re
import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Có sẵn. Nhật ký giả lập n lượt (xếp theo thời gian) dùng để đo hiệu năng."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Có sẵn. 485 -> "08:05"."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    text = text.strip()
    if not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", text):
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")
    hour_text, minute_text = text.split(":")
    return int(hour_text) * 60 + int(minute_text)


def latest(logs, k):
    return [logs[-position] for position in range(1, min(k, len(logs)) + 1)]


def _normalize_card(card):
    card = card.strip().upper()
    if not re.fullmatch(r"VT[0-9]{4}", card):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")
    return card


def add_swipe(logs, card, time_text):
    card = _normalize_card(card)
    minute = parse_time(time_text)
    if logs and minute < logs[-1][1]:
        previous_time = to_text(logs[-1][1])
        raise ValueError(f"Giờ quẹt không được sớm hơn lượt trước ({previous_time})")
    swipe = [card, minute]
    logs.append(swipe)
    return swipe


def count_card(logs, card):
    card = _normalize_card(card)
    count = 0
    for logged_card, _ in logs:
        if logged_card.upper() == card:
            count += 1
    return count


def busiest_hour(logs):
    if not logs:
        return None, 0
    counts = [0] * 24
    for _, minute in logs:
        counts[minute // 60] += 1
    busiest = max(range(24), key=lambda hour: counts[hour])
    return busiest, counts[busiest]


def benchmark(sizes, number=10):
    rows = []
    for size in sizes:
        logs = make_big_logs(size)
        count_seconds = timeit.timeit(lambda: count_card(logs, "VT1000"), number=number)
        busiest_seconds = timeit.timeit(lambda: busiest_hour(logs), number=number)
        rows.append((size, count_seconds * 1000 / number, busiest_seconds * 1000 / number))
    return rows
