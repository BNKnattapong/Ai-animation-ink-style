# Ai-animation-ink-style

การ์ตูนลายหมึก (ink style) ที่**วาดด้วยโค้ดทั้งหมด ไม่มีภาพ AI สักเฟรม** ทุกเส้นมาจาก Python (`code/ink.py`) แล้วนำไปทำคลิปเล่าตำนานแนวตั้ง 9:16 พร้อมเสียงพากย์และเพลงจาก ElevenLabs

ตอนแรก: **หนานทิพย์ช้าง · กระสุนนัดเดียวในวัด** (วัดพระธาตุลำปางหลวง, พ.ศ. ๒๒๗๕) · 32 ช็อต · 2:00 นาที · สไตล์จิตรกรรมล้านนา

![ฉากจริง 32 ช็อต](docs/images/scenes_sheet.jpg)

## หลักการของ `ink.py`
1. **จุด → เส้นโค้ง Catmull-Rom** (`catmull`) ให้เส้นลื่น
2. **เส้นหมึกหนาบาง** (`ink_poly(pts, w, taper, wobble, swell)`)
   - `swell` แรงกด: เส้นหนาตรงกลาง `(1-swell) + swell·sin(πs)`
   - `taper` ปลายเรียวทั้งสองข้าง
   - `wobble` มือสั่น: ความหนาและแนวเส้นแกว่งเล็กน้อยแบบสุ่มคงที่ (seed)
3. **`Scene`** เก็บคำสั่งวาดเป็นลำดับ (`fill`, `dot`, `line`, `shape`, `text`, `place`) เพื่อเรนเดอร์ได้ทั้งภาพนิ่ง และแอนิเมชัน "เส้นวาดตัวเอง" (`render(line_t=…, color_a=…)`)
4. **พาเลตล็อก** ใน `PAL` สลับทั้งชุดเพื่อเปลี่ยนสไตล์ได้ทันที

| เดโม: พาเลตล็อก 5 สี + 6 สีหน้า | เดโม: ช็อตหน้าด่าน |
|---|---|
| ![](docs/images/demo_character_sheet.png) | ![](docs/images/demo_shot01_gate.png) |

## ขั้นตอนทำตอน (เวิร์กโฟลว์จริงของตอนหนานทิพย์ช้าง)
1. **ข้อมูล + บท** แยก ตำนาน / ข้อเท็จจริง / ข้อมูลขัดกัน แล้วเขียนบท 1 ประโยค = 1 ภาพ → `examples/thipchang/script.md`
2. **สตอรีบอร์ดสเก็ตช์** `code/thipchang_storyboard.py` → ช่อง 9:16 พร้อมขนาดภาพ การเคลื่อนกล้อง เวลา ซับ ป้าย (ตรวจบทก่อนวาดจริง)
   ![](docs/images/storyboard_p1.png)
3. **เลือกสไตล์** `code/thipchang_styles.py` → 3 ช็อตตัวแทน × 6 สไตล์: ลายหมึกการ์ตูน · จิตรกรรมล้านนา · ภาพพิมพ์แกะไม้ · เงาหุ่นหนัง · พิกเซลอาร์ต · คอมิกฮาล์ฟโทน
   ![](docs/images/styles_1.png)
   ![](docs/images/styles_2.png)
4. **ฉากจริง** `code/thipchang_scenes.py` (สไตล์ B จิตรกรรมล้านนา: สีดิน ผิวปูน รอยร้าว เส้นน้ำตาล) → 1296×2304 ต่อช็อต + `sheet.jpg` ตรวจภาพนิ่งทุกช็อต
   | #11 พราน | #19 หมากรุกบนชานวิหาร | #23 กระสุนฝังเสารั้ว |
   |---|---|---|
   | ![](docs/images/scene_s11.jpg) | ![](docs/images/scene_s19.jpg) | ![](docs/images/scene_s23.jpg) |
5. **เสียงพากย์** ElevenLabs `eleven_v4` เสียง Duang · บรรทัดละช็อต + `[pause]` + แท็กอารมณ์ (`examples/thipchang/vo_prompt.txt`) → Scribe ถอดเวลาคำ → `vo_segs.json` / `durs_vo.json`
6. **เพลง** `eleven_music_v2_5` ไล่พลังงานตามเวลาช็อต · **เสียงประกอบ** สังเคราะห์ด้วย `code/thipchang_sfx.py` (ปืน ฉีกกระดาษ น้ำหยด ฆ้อง)
7. **ตัดต่อ** `code/thipchang_render.py` (Ken Burns, ทรานซิชันฉีกกระดาษ, สั่น, ซับ Kanit) → มิกซ์ `code/thipchang_mix.py` (ducking + −14 LUFS)

## รัน
```bash
pip install --break-system-packages numpy pillow
./setup_fonts.sh                                   # ฟอนต์ซับ Kanit (ใช้ npm + fonttools)

# เดโม ink.py: character sheet + ช็อต + คลิปเส้นวาดเอง
python3 code/ink_demo.py demo_out

# ตอนหนานทิพย์ช้าง (ในโฟลเดอร์ build)
mkdir build && cd build
python3 ../code/thipchang_storyboard.py storyboard     # สตอรีบอร์ดสเก็ตช์ 4 หน้า
python3 ../code/thipchang_styles.py styletest          # ชีตเทียบ 6 สไตล์
python3 ../code/thipchang_scenes.py scenes             # ฉากจริง 32 ภาพ + sheet.jpg
cp ../examples/thipchang/durs_vo.json .
python3 ../code/thipchang_render.py                    # out/s00..s31.mp4  (NO_SUB=1 = ไม่มีซับ)
for f in out/s*.mp4; do echo "file '$PWD/$f'"; done > list.txt && ffmpeg -f concat -safe 0 -i list.txt -c copy video.mp4
python3 ../code/thipchang_sfx.py
python3 ../code/thipchang_mix.py vo.mp3 music.mp3      # → ThipChang_final.mp4
```
`vo.mp3` และ `music.mp3` สร้างจาก ElevenLabs (ไม่อยู่ใน repo) รายละเอียดเครดิตและพรอมต์อยู่ใน `examples/thipchang/elevenlabs.md`

## ไฟล์
| ไฟล์ | หน้าที่ |
|---|---|
| `code/ink.py` | เครื่องยนต์เส้นหมึก + `Scene` + พาเลต |
| `code/ink_character.py` | ตัวละครแม่ทัพหมวกเกราะ / พราน · 6 สีหน้า |
| `code/ink_demo.py` | เดโม character sheet, ช็อต, คลิปเส้นวาดเอง |
| `code/thipchang_storyboard.py` | สตอรีบอร์ดสเก็ตช์ |
| `code/thipchang_styles.py` | ชีตเทียบสไตล์ + ฟิลเตอร์ (ผิวปูน แกะไม้ สนธยา พิกเซล ฮาล์ฟโทน) |
| `code/thipchang_scenes.py` | ฉากจริง 32 ช็อต สไตล์จิตรกรรมล้านนา |
| `code/thipchang_render.py` | ตารางช็อต ใช้ `render.py` (Ken Burns, ทรานซิชัน, ซับ) |
| `code/thipchang_sfx.py` / `thipchang_mix.py` | เสียงประกอบ / มิกซ์ |
| `code/render.py`, `scenes.py`, `art.py`, `styles.py` | เครื่องมือตัดต่อเดิมจาก repo `ai-legend-short-film` |

## ข้อควรรู้
- ข้อมูลตำนานใช้คำว่า "ตำนานเล่าว่า" เสมอ · เรื่องท้าวมหายศเป็นพม่าหรือไม่ยังถกเถียงกัน คลิปเล่าทั้งสองฉบับ (แหล่งอ้างอิงใน `examples/thipchang/script.md`)
- เสียงพากย์และเพลงเป็น AI (ElevenLabs) — ติดป้าย AI-generated ตอนโพสต์
- ที่มา: เทคนิคถอดจากคลิปเบื้องหลัง "คลิปนี้ไม่มีภาพ AI สักเฟรมเดียว" แล้วพัฒนาต่อจาก repo [ai-legend-short-film](https://github.com/BNKnattapong/ai-legend-short-film)
