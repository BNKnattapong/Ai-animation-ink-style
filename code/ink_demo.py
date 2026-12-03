"""สร้าง: 1) character sheet  2) ช็อตฉากหน้าด่าน 9:16  3) คลิปเส้นวาดตัวเอง"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import Scene, PAL, ellipse
from ink_character import general, EXPR

FONT = "/usr/share/fonts/opentype/tlwg/Loma-Bold.otf"
OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
os.makedirs(OUT, exist_ok=True)

# ---------- 1) Character sheet ----------
def sheet():
    s = Scene()
    s.text((60, 70), "LOCKED PALETTE · แม่ทัพเฝ้าด่าน", 34, "ink", "lm")
    for i, c in enumerate(["cobalt", "salmon", "cream", "ochre", "jade"]):
        x = 60 + i * 150
        s.shape(ellipse(x + 55, 150, 58, 38, 10), c, 5)
        s.fill(ellipse(x + 55, 215, 40, 14, 8), c + "_d")
        s.text((x + 55, 260), c.upper(), 20, "ink")
    s.place(general("neutral"), 40, 300, 0.62)
    names = {"neutral": "ปกติ", "angry": "โกรธ", "shock": "ตกใจ", "scheme": "วางแผน", "shout": "ตะโกน", "sad": "เศร้า"}
    for i, ex in enumerate(EXPR):
        cx, cy = 1000 + (i % 3) * 330, 120 + (i // 3) * 470
        s.place(general(ex, body=False), cx - 500 * 0.5, cy - 100, 0.5)
        s.text((cx, cy + 380), names[ex], 30, "ink")
    s.line([(800, 120), (806, 1040)], 3, taper=0.2)
    return s

# ---------- 2) ฉาก: ด่านในคืนเดือนหงาย ----------
def gate_shot(expr="scheme"):
    W, H = 1080, 1920
    s = Scene()
    s.fill([(0, 0), (W, 0), (W, H), (0, H)], "cobalt_d", smooth=False)       # ฟ้า
    s.shape(ellipse(830, 500, 105, 105, 14), "cream", 6)                     # พระจันทร์
    s.line([(770, 470), (810, 455), (850, 470)], 4, color="cream_d", taper=0.4)
    # ภูเขาไกล
    s.shape([(-40, 1000), (120, 760), (260, 900), (420, 700), (600, 880), (760, 740), (950, 900), (1120, 800), (1120, 1100), (-40, 1100)], "jade_d", 6, smooth=False)
    # กำแพง
    s.shape([(-20, 950), (1100, 950), (1100, 1500), (-20, 1500)], "salmon", 7, smooth=False,
            shade=([(-20, 1380), (1100, 1380), (1100, 1500), (-20, 1500)], "salmon_d"))
    for x in range(-20, 1100, 90):                                          # ใบเสมา
        s.shape([(x, 950), (x + 55, 950), (x + 55, 900), (x, 900)], "salmon", 5, smooth=False)
    for r in range(5):                                                       # แนวอิฐ
        y = 1010 + r * 75
        s.line([(-10, y), (540, y + 4), (1090, y)], 3, color="salmon_d", taper=0.05)
    # หอประตู
    s.shape([(300, 760), (780, 760), (800, 950), (280, 950)], "cobalt", 7, smooth=False)
    s.shape([(220, 780), (540, 640), (860, 780), (820, 800), (540, 690), (260, 800)], "ink", 5, smooth=False)  # หลังคา
    s.line([(260, 800), (540, 700), (820, 800)], 6, color="ochre", taper=0.1)
    for x in (360, 470, 610, 720):
        s.shape([(x - 18, 800), (x + 18, 800), (x + 18, 950), (x - 18, 950)], "ochre_d", 4, smooth=False)
    # ประตูแง้ม: แสงลอดจากข้างใน
    s.shape([(400, 1500), (400, 1180), (540, 1060), (680, 1180), (680, 1500)], "ink", 7, smooth=False)
    s.fill([(520, 1500), (520, 1150), (565, 1150), (600, 1500)], "ochre", smooth=False)
    s.shape([(400, 1500), (400, 1180), (520, 1110), (520, 1500)], "ochre_d", 6, smooth=False)
    for y in range(1200, 1480, 60):
        for x in (430, 480):
            s.dot(x, y, 9, "ochre")
    # พื้นดิน + แสงลอดประตูทอดยาว
    s.fill([(-20, 1500), (1100, 1500), (1100, 1940), (-20, 1940)], "ochre_d", smooth=False)
    s.fill([(520, 1500), (600, 1500), (900, 1940), (560, 1940)], "ochre", smooth=False)
    s.line([(-10, 1500), (540, 1505), (1090, 1500)], 6, taper=0.05)
    for y, x0 in ((1600, 80), (1700, 700), (1820, 850)):
        s.line([(x0, y), (x0 + 70, y + 3)], 3, color="ink", taper=0.4)
    # แม่ทัพหันหลังให้ประตู (ฉากหน้า)
    s.place(general(expr), -150, 1180, 0.95)
    # คำบรรยาย
    s.text((540, 150), "ด่านที่ไม่เคยแตก…", 64, "cream")
    s.text((540, 240), "กำลังจะถูกเปิด จากข้างใน", 64, "ochre")
    return s, W, H

if __name__ == "__main__":
    sheet().render(1920, 1080, font=FONT).save(f"{OUT}/character_sheet.png")
    shot, W, H = gate_shot()
    shot.render(W, H, font=FONT).save(f"{OUT}/shot01_gate.png")

    # 3) คลิป: เส้นวาดเอง (0–2.6s) → สีเติม (2.6–3.4s) → ค้าง (ถึง 4.4s), 25 fps
    fr = os.path.join(OUT, "frames"); os.makedirs(fr, exist_ok=True)
    fps, N = 25, 110
    for i in range(N):
        t = i / fps
        lt = min(t / 2.6, 1.0)
        ca = min(max((t - 2.6) / 0.8, 0), 1)
        ca = ca * ca * (3 - 2 * ca)
        shot.render(W, H, ss=2, line_t=lt, color_a=ca, font=FONT).save(f"{fr}/{i:04d}.png")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(fps), "-i", f"{fr}/%04d.png",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    f"{OUT}/shot01_drawon.mp4"], check=True)
