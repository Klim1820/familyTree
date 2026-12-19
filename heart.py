import math
import tkinter as tk
import tkinter.font as tkFont

WIDTH = 1040
HEIGHT = 860
BG_COLOR = "#070b14"

# Швидкість анімації (мс між словами): більше значення = повільніше
DELAY_MS = 110

# Чиста зона в центрі під фінальний напис (напіввісі еліпса в пікселях)
CENTER_CLEAR_RX = 135
CENTER_CLEAR_RY = 46

# Відтінки синього кольору
BLUE_PALETTE = [
    "#1e3a8a",
    "#1d4ed8",
    "#2563eb",
    "#3b82f6",
    "#0284c7",
    "#0ea5e9",
    "#38bdf8",
    "#60a5fa",
]

PHRASES = [
    "Я тебе люблю", "I love you", "Je t'aime", "Te quiero", "Ti amo",
    "Ich liebe dich", "Eu te amo", "Kocham cię", "Miluji tě", "Ľúbim ťa",
    "Szeretlek", "Te iubesc", "Seni seviyorum", "Σ' αγαπώ", "Ik hou van jou",
    "Jag älskar dig", "Jeg elsker deg", "Rakastan sinua", "Ma armastan sind",
    "Es tevi mīlu", "Aš tave myliu", "Volim te", "Обичам те", "Të dua",
    "मैं तुमसे प्यार करता हूँ", "我爱你", "愛してる", "사랑해", "أحبك",
    "אני אוהב אותך", "ฉันรักคุณ", "Anh yêu em", "Aku cinta kamu", "Mahal kita",
    "Aloha wau iā ʻoe", "Ek het jou lief", "Ngiyakuthanda", "Te amo", "T'estimo",
    "Maite zaitut", "Is breá liom tú", "Мен сені сүйемін", "Men seni sevaman",
    "Saya cinta awak", "Ami tomake bhalobashi", "Nakupenda", "Ina son ka",
]


def build_heart_polygon(cx: float, cy: float, scale: float, steps: int = 480):
    """Повертає контур серця, відцентрований у (cx, cy)."""
    pts = []
    for i in range(steps):
        t = (2 * math.pi * i) / steps
        x = 16 * (math.sin(t) ** 3)
        y = (
            13 * math.cos(t)
            - 5 * math.cos(2 * t)
            - 2 * math.cos(3 * t)
            - math.cos(4 * t)
        )
        pts.append((cx + x * scale, cy - y * scale))
    return pts


def point_in_polygon(x: float, y: float, poly) -> bool:
    """Перевірка, чи точка (x, y) лежить усередині багатокутника серця."""
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        intersect = ((yi > y) != (yj > y)) and (
            x < (xj - xi) * (y - yi) / ((yj - yi) + 1e-12) + xi
        )
        if intersect:
            inside = not inside
        j = i
    return inside


def box_intersects_center_clearance(box, cx: float, cy: float) -> bool:
    """Перевіряє, чи прямокутник слова зачіпає чисту центральну зону."""
    x1, y1, x2, y2 = box
    # Найближча точка прямокутника до центру (cx, cy)
    closest_x = max(x1, min(cx, x2))
    closest_y = max(y1, min(cy, y2))
    dx = (closest_x - cx) / CENTER_CLEAR_RX
    dy = (closest_y - cy) / CENTER_CLEAR_RY
    return (dx * dx + dy * dy) < 1.0


def boxes_overlap(a, b, pad: float = 2.0) -> bool:
    """Перевірка перетину двох прямокутників з мінімальним зазором."""
    return not (
        a[2] + pad <= b[0]
        or b[2] + pad <= a[0]
        or a[3] + pad <= b[1]
        or b[3] + pad <= a[1]
    )


def plan_heart_words(cx: float, cy: float, scale: float):
    """Формує щільну сітку слів усередині серця без накладань і без заходу в центр."""
    poly = build_heart_polygon(cx, cy, scale)
    placed_boxes = []
    placements = []

    min_y = min(p[1] for p in poly)
    max_y = max(p[1] for p in poly)
    min_x = min(p[0] for p in poly)
    max_x = max(p[0] for p in poly)

    font_family = "DejaVu Sans"
    font = tkFont.Font(family=font_family, size=7, weight="bold")
    line_height = font.metrics("linespace") + 2

    phrase_idx = 0
    row_idx = 0
    y = min_y + line_height * 0.7

    while y < max_y - line_height * 0.4:
        inside_xs = [
            x for x in range(int(min_x), int(max_x), 4) if point_in_polygon(x, y, poly)
        ]
        if not inside_xs:
            y += line_height
            row_idx += 1
            continue

        x = inside_xs[0] + 3
        right_edge = inside_xs[-1] - 3

        while x < right_edge:
            word = PHRASES[phrase_idx % len(PHRASES)]
            w = font.measure(word)
            half_w = w / 2.0
            center_x = x + half_w

            if center_x > right_edge:
                break

            if (
                point_in_polygon(x + 2, y, poly)
                and point_in_polygon(center_x, y, poly)
                and point_in_polygon(x + w - 2, y, poly)
            ):
                box = (x, y - line_height / 2, x + w, y + line_height / 2)
                if not box_intersects_center_clearance(box, cx, cy) and not any(
                    boxes_overlap(box, b, pad=2.0) for b in placed_boxes
                ):
                    color = BLUE_PALETTE[(row_idx * 2 + phrase_idx) % len(BLUE_PALETTE)]
                    placements.append((center_x, y, word, color, font))
                    placed_boxes.append(box)
                    phrase_idx += 1
                    x += w + 5
                    continue

            x += 5

        y += line_height
        row_idx += 1

    return placements


def main():
    root = tk.Tk()
    root.title("Я тебе люблю — Синій серце-код")
    canvas = tk.Canvas(
        root, width=WIDTH, height=HEIGHT, bg=BG_COLOR, highlightthickness=0
    )
    canvas.pack()

    cx = WIDTH / 2
    cy = HEIGHT / 2 + 25
    scale = min(WIDTH, HEIGHT) / 36

    placements = plan_heart_words(cx, cy, scale)

    def draw_next(i: int = 0):
        if i < len(placements):
            x, y, word, color, font = placements[i]
            canvas.create_text(
                x, y, text=word, fill=color, font=font, anchor="center"
            )
            root.after(DELAY_MS, draw_next, i + 1)
        else:
            title_font = tkFont.Font(family="DejaVu Sans", size=22, weight="bold")
            canvas.create_text(
                cx,
                cy - 4,
                text="Я тебе люблю",
                fill="#e0f2fe",
                font=title_font,
                anchor="center",
            )

    draw_next(0)
    root.mainloop()


if __name__ == "__main__":
    main()