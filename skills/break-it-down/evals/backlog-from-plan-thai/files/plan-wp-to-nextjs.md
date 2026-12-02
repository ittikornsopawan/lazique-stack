## Plan: ย้ายเว็บบริษัทจาก WordPress ไป Next.js (เริ่มจันทร์ 7 ธ.ค. 2026)

**Summary:** ทำได้ภายใน 2 สัปดาห์ (จันทร์ 7 – ศุกร์ 18 ธ.ค. = 10 วันทำงาน) **เฉพาะเมื่อ** ย้าย content ด้วย script (ไม่ copy มือ), ใช้ design เดิมแบบ 1:1 ไม่ redesign, และ freeze content ตอนใกล้ cutover ถ้าไม่ตรงเงื่อนไขนี้ 10 วันสำหรับ dev คนเดียวไม่พอ แผนแบ่งเป็น 4 phase โดยทำ "ส่วนเสี่ยง/ทำมือไม่ได้" (content pipeline + redirect map) ก่อน และเก็บ 2 วันสุดท้ายเป็น buffer + cutover

### Scope
- In:
  - 120 หน้า (แปลงด้วย template ไม่กี่แบบ ไม่ใช่ทำทีละหน้า)
  - Blog 300 posts (+ category/tag/pagination เท่าที่ URL เดิมมี)
  - Contact form (1 ฟอร์ม + spam protection + ส่งเมล/แจ้งเตือน)
  - SEO: 301 redirect ทุก URL เก่า, sitemap.xml, robots.txt, metadata/canonical/OG, structured data เท่าที่มีอยู่เดิม
  - Deploy + cutover DNS + monitoring หลังขึ้น
- Out (ไม่ทำในแผนนี้):
  - Redesign / เปลี่ยน UI / เปลี่ยน copy
  - ระบบ CMS ใหม่ให้ทีมแก้ content (ใช้ MDX/ไฟล์ใน repo ไปก่อน)
  - ฟีเจอร์ใหม่ (search, comment, newsletter, multi-language ถ้าเดิมไม่มี)
  - เขียน content ใหม่ / ปรับ SEO content

### Priorities
| Item | Ref | Quadrant | Action | Basis |
|------|-----|----------|--------|-------|
| Content export + แปลง 120 หน้า / 300 posts ด้วย script | — | Important + Urgent | **Do it now** | critical path, ทำมือไม่ทัน |
| Redirect map ครบทุก URL เก่า | — | Important + Urgent | **Do it now** | user ระบุ; พลาด = เสีย ranking |
| Template/layout เดิมใน Next.js (page, post, list) | — | Important + Urgent | **Do it now** | ทุกอย่างพึ่ง layout |
| Contact form | — | Important + Not Urgent | **Decide** (Phase 3) | ต้องตัดสินใจเรื่องบริการส่งเมล |
| Sitemap/metadata/canonical/structured data | — | Important + Not Urgent | **Decide** (Phase 3) | จำเป็นแต่ไม่ block ตัวอื่น |
| Image optimization (next/image, แปลงเป็น WebP) | — | Not Important + Urgent | **Delegate** → ใช้ next/image อัตโนมัติ, ไม่ทำมือ | assumed |
| Cutover DNS / ลด TTL ล่วงหน้า | — | Important + Urgent | **Do it now** (เตรียมวันที่ 1–2) | ลด TTL ต้องทำก่อนวัน cutover อย่างน้อย 1 วัน |
| ย้าย comment, search, newsletter, redesign | — | Not Important + Not Urgent | **Bench** | assumed ไม่ใช่ requirement |

(Basis ที่ระบุ "assumed" คือผมตัดสินเอง — แก้ได้ถ้าไม่ตรง)

### Phases & Milestones
| Phase | Goal | Milestone (checkable) | Depends on | Effort | When |
|-------|------|-----------------------|------------|--------|------|
| 0 | เตรียม: audit WP (plugin, shortcode, URL structure), ขอ access, ลด DNS TTL, เลือก hosting | มี inventory URL ทั้งหมด (CSV) + จำนวน template จริง + access ครบ | — | S | จ. 7 ธ.ค. (ครึ่งวันแรก) |
| 1 | Foundation + content pipeline | Next.js project deploy ขึ้น preview; script ดึง content จาก WP REST API/export → MDX/JSON ได้ครบ 120 หน้า + 300 posts; build ผ่าน | 0 | M | 7–10 ธ.ค. |
| 2 | Templates + render ทุกหน้า | ทุกหน้าและ post render บน preview ตรงกับเว็บเดิม (visual spot-check ตามตัวอย่าง ≥ 1 หน้าต่อ template + สุ่ม 20 posts) | 1 | L | 9–14 ธ.ค. |
| 3 | SEO + Contact form | redirect map ครบ 100% ผ่าน script test; sitemap/metadata/canonical ครบ; ฟอร์มส่งสำเร็จบน preview | 1 (redirect map เริ่มคู่กับ Phase 1), 2 | M | 11–16 ธ.ค. |
| 4 | QA + cutover + monitor | Crawl เว็บเก่า vs ใหม่: 0 broken link, 0 redirect chain ยาว; DNS สลับ; Search Console ส่ง sitemap | 2, 3 | M | 16–18 ธ.ค. |

### Execution Sequence
0 → 1 → (2 ∥ 3a redirect map) → 3b (metadata + form) → 4

- Redirect map (3a) เริ่มได้ทันทีหลัง Phase 0 เพราะอาศัยแค่ URL inventory ไม่ต้องรอ UI — ทำคู่กับ Phase 2
- ถ้าเลื่อน ให้เลื่อน form/polish ไม่ใช่ redirect
- วันที่ 17–18 ธ.ค. เป็น buffer; **อย่า cutover ในวันศุกร์ปลายวัน** ถ้ายังมีปัญหา — ควรสลับ DNS ไม่เกินพุธ 16/พฤหัส 17 เพื่อมีเวลาแก้ก่อนสุดสัปดาห์

### Decisions Needed
- **Design: ใช้ของเดิม 1:1 หรือ redesign?** — Needed by: ก่อนเริ่ม (7 ธ.ค.) — แนะนำ: 1:1, ถ้า redesign ใน 2 สัปดาห์นี้จะไม่ทัน
- **Content อยู่ที่ไหนหลังย้าย?** (MDX ใน repo / ให้ WP ค้างไว้เป็น headless CMS) — Needed by: Phase 0 — แนะนำ MDX ใน repo (เร็วสุด, ไม่ต้องดูแล WP ต่อ) แต่ทีม content จะแก้ผ่าน Git; ถ้าต้องมี CMS ให้ใช้ WP headless ซึ่งเพิ่มงาน ~2–3 วัน
- **Hosting** (Vercel / อื่น) และใครคุม DNS — Needed by: Phase 0
- **Content freeze:** ขอให้หยุดแก้/เพิ่ม content บน WP ตั้งแต่ ~14 ธ.ค. จน cutover หรือยอมให้มี re-sync script รอบสุดท้าย — Needed by: Phase 2
- **Contact form:** ส่งเมลผ่านอะไร (Resend/SMTP ที่มี/ส่งเข้า Slack-CRM) — Needed by: Phase 3
- **ข้อเสนอเรื่อง scope ถ้าไม่ทัน:** ดู Risks ด้านล่าง

### Risks
| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Content ใน WP เละ (page builder / shortcode / ACF / HTML ปนกัน) ทำให้ script แปลงไม่สะอาด | H | H | Audit วันแรก; ถ้า builder หนัก ให้ render HTML เดิมเข้า component ก่อน (ไม่แปลงเป็น MDX) แล้วค่อยปรับทีหลัง |
| จำนวน template จริงมากกว่าที่คิด (120 หน้า อาจ = 30 layout ต่างกัน) | M | H | นับ template ใน Phase 0; ถ้า > ~8 แบบ ให้ตัดหน้าความสำคัญต่ำไปทำหลัง cutover |
| URL เดิมไม่ตรง pattern (slug ซ้ำ, ภาษาไทย encode, query string, /category/ , /page/N) ทำให้ redirect หลุด | M | H | Export URL จาก sitemap + Search Console + crawl; test script ตรวจทุก URL ได้ 301 → 200 |
| Dev คนเดียว ป่วย/ติดงานอื่น = ไม่มี backup | M | H | กันงานอื่นออก 2 สัปดาห์; ถ้าเป็นไปได้หาคนช่วย QA ครึ่งวัน/วัน |
| รูป/media จำนวนมาก (300 posts) ย้ายช้า / path พัง | M | M | ดาวน์โหลดแบบ batch ตั้งแต่ Phase 1; หรือคง media ไว้ที่ WP/CDN เดิมชั่วคราวแล้วย้ายทีหลัง |
| อันดับ SEO ตกหลัง cutover | M | H | redirect 1:1, คง title/meta/canonical เดิม, ส่ง sitemap, ดู Search Console ทุกวัน 1–2 สัปดาห์ |
| ฟอร์ม spam / ส่งเมลไม่ถึง | M | M | ใส่ Turnstile/honeypot; ทดสอบ deliverability ก่อน cutover |

**ถ้า Phase 1–2 เลยกำหนดเกิน 2 วัน (ดูที่ ศ. 11 ธ.ค. เป็น checkpoint) ให้เลือก:**
1. ตัด scope: ย้ายหน้า/โพสต์สำคัญก่อน (เช่น top traffic ~80%) ที่เหลือ redirect ไป WP เดิมที่ subdomain ชั่วคราว
2. เลื่อน cutover ไปสัปดาห์ที่ 3 (เติมอีก ~3–5 วัน)
3. เพิ่มคนช่วย (เฉพาะ QA / ทำ redirect / ตรวจ content)

### Deliverables
- Next.js project บน repo + preview/production deploy — Phase 1, 4
- Content ครบ 120 หน้า + 300 posts — Phase 2
- Redirect map (CSV/config) + test script — Phase 3
- sitemap.xml, robots.txt, metadata — Phase 3
- Contact form ใช้งานได้ — Phase 3
- QA report (crawl เปรียบเทียบเก่า/ใหม่) + checklist cutover และ rollback — Phase 4

### Plan Acceptance Criteria
- ทุก URL เก่า (100%) ตอบ 301 → หน้าใหม่ที่ถูกต้อง (200) ไม่มี redirect chain > 1 ขั้น
- ครบ 120 หน้า + 300 posts บน production, ไม่มี broken internal link
- Contact form ส่งสำเร็จและเมลถึงผู้รับจริง
- sitemap ส่งเข้า Search Console แล้ว; title/meta/canonical ตรงกับของเดิม
- Cutover ภายใน ศ. 18 ธ.ค. และมีแผน rollback (ชี้ DNS กลับ WP) ทดสอบแล้ว

### Assumptions
- "2 สัปดาห์" = ถึงสิ้นวันศุกร์ 18 ธ.ค. 2026 (ไม่นับเสาร์-อาทิตย์) — ถ้าหมายถึงวันอื่นบอกได้
- WP ยังเข้าถึงได้เต็ม (admin/REST API) และไม่ใช่ WooCommerce/membership
- Design เดิมนำมาทำซ้ำ ไม่ redesign; ภาษาเดียว
- ไม่มี user-generated content (comment) ที่ต้องย้าย
- 120 หน้าใช้ template ซ้ำกันเป็นส่วนใหญ่
- Dev มี full-time 10 วัน ไม่มีงานอื่นแทรก
- ยังไม่ได้ตรวจเว็บจริง ตัวเลข effort เป็นการประเมินคร่าว ๆ จนกว่าจะ audit เสร็จ (Phase 0)

### Suggested Next Step
- เริ่ม Phase 0 วันจันทร์: audit WP + inventory URL แล้วกลับมายืนยัน/ปรับแผนใน 1 วัน; ตอบ 3 ข้อ Decisions แรก (design, content ที่ไหน, hosting) ก่อนวันที่ 7
- ใช้ `lazique-stack:break-it-down` ถ้าต้องการ ticket ต่อ phase หรือ `get-it-done` เพื่อลงมือ Phase 1

ต้องการให้บันทึกแผนนี้เป็นไฟล์ `plan-wp-to-nextjs.md` ไหม?

---
ข้ามไป/ยังไม่ได้ตรวจ: ยังไม่ได้ดูเว็บ WP จริง (จำนวน template, plugin, URL pattern) ความเสี่ยงหลักคือ content ที่แปลงด้วย script ไม่สะอาด ซึ่งจะรู้ผลจริงหลัง Phase 0 วันจันทร์
