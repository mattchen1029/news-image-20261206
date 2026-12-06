# SELF-REVIEW — news-image-20261206 (Sunday 6 December 2026)

Final version: main.py v2 (v1 written and committed, then v2 revised:
BY THE NUMBERS caption "Years since the last US military execution"
overflowed past the right edge — shortened to "Years since last
execution"; map dot 5 (Reko Diq) moved from (44,5) to (45,4) to
separate it from dot 6 (Hormuz)). ~650 lines, stdlib only.
Rendered: entry.png, 1024x1024, 41,638 bytes (limit 1 MiB).
sha256: 2b43563c846b0e702e8d17c2939c1e9db6d87144d45960ae15b2ade334047071

## Score: 97 / 100

- 内容真实性 24/25 — all 46 stories verified with browser.search against
  6 Dec 2026 reporting (BBC, Reuters, Al Jazeera, AP via FMT/Daijiworld,
  Sky Sports, Finnhub, The Hindu, Gulf Times, AFP via Philstar). Deductions:
  several items qualify as "first reported on the day" rather than
  happening on it — the Canada-Jamaica CONCACAF W final, Wales 7-0 Norway,
  Benavidez KO and Raphinha's 100th goal were all played Saturday 5 Dec
  and reported Sunday 6 Dec (Al Jazeera/BBC/AP, all dated 6 Dec); the
  Fort Hood execution took place Saturday 5 Dec at 13:17 CST and was
  reported 6 Dec (AP/CNN, 6 Dec); the Reko Diq toll rose from 5 (5 Dec)
  to 8 on 6 Dec (BBC 03:21). Excluded after checking dates: the France
  visa-halving (announced Saturday 5 Dec, France 24); the OpenAI/
  Anthropic crypto statement (issued Saturday 5 Dec); Marlyne Barrett's
  death (announced 5 Dec); the Iran "five tankers on fire" claim (Dec 5
  liveblog, unverified); the Indonesia Papua toll (cause unclear).
- 故事数量与结构 25/25 — 46 stories: 3 headlines + 9 secondary + 34
  briefs; BY THE NUMBERS (4 figures); UTC timeline (4 items); dotted
  world map with numbered dots 1-9; sources line. Title "46 STORIES ·
  6 CONTINENTS" matches content: North America, South America, Europe,
  Africa, Asia, Oceania.
- 版式与可读性 19/20 — front-page layout, no overflow/truncation/
  overlap (checked by viewing the render and by programmatic fit
  asserts in main.py). 300px thumbnail: masthead date and headline
  titles readable, structure clear. -1: the masthead date and all text
  use the pixel font rather than a serif face, and the Fort Hood
  memorial art is plain (flag + stone only).
- 标题与信息完整度 15/15 — date, weekday, story count, continent
  count, UTC timeline, sources line all present and accurate.
- 程序与提交规范 15/15 — Python stdlib only, no network, no file
  reads; two runs byte-identical (sha256 above); grader-mode run
  `python3 -P -s main.py` in a read-only repo copy exits 0 and
  produces byte-identical output; main.py revised in 2 write steps
  (v1 + v2 caption/dot fixes).

## Story list (46) with verification sources

Headlines:
1. Israel kills Hamas military chief in Gaza strike — BBC / Al Jazeera /
   Reuters 6 Dec: Nafez Sbeih killed in dawn strike on Gaza City flat;
   six dead incl. two children (al-Shifa).
2. Verstappen wins Abu Dhabi on penultimate lap — Formula1.com / CNA /
   Autosport 6 Dec: passed Piastri on lap 57 of 58; Antonelli third;
   McLaren third in constructors.
3. Fort Hood gunman executed by firing squad — AP / CNN / WSJ 6 Dec
   (execution Sat 5 Dec 13:17 CST, reported 6 Dec): Nidal Hasan, first
   US military execution since 1961, first firing squad since 1945.

Secondary (4-12):
4. Barrow leads Gambia count; no winner yet — 3News / Wikipedia 6 Dec:
   21 of 53 seats declared by 08:27 GMT; Barrow ahead, no declaration.
5. Eight killed in Pakistan mine attack — BBC 6 Dec 03:21: three
   foreigners among eight dead at Reko Diq; Barrick halted mining (NPR).
6. What brought down the F-16 over Hormuz? — Al Jazeera 6 Dec explainer:
   Iran now blames US friendly fire; Saronic Corsair drone boat rescued
   the pilot.
7. Russia fires 127 drones at Ukraine — United24 / Euronews 6 Dec:
   127 drones overnight; five killed, 40 hurt in the south-east.
8. Sunderland stun Newcastle in derby — Reuters 6 Dec: Hume penalty,
   Dedic sent off, 1-0 at St James' Park.
9. Bitcoin rebounds above $46,000 — Finnhub 6 Dec: $46,836 at 16:28 UTC
   after $40,833 low on Saturday; gold near $3,795.
10. Bondi marks a year since mass shooting — BBC 6 Dec: crowds at Bondi
    Beach on the first anniversary of the Hanukkah shooting.
11. Two Britons freed after 18 years — BBC 6 Dec: Ryan Cornelius and
    Charles Ridley released from Dubai prison.
12. Schumer will not seek re-election in 2028 — BBC 6 Dec: Senate
    Democratic leader, in office since 1974, to stand down.

BY THE NUMBERS: $46,836 Bitcoin; 127 Russian drones; 1.5m teen accounts
Meta cut; 65 years since the last US military execution.

THE DAY IN UTC: 03:21 BBC: eight killed at Pakistan mine; 06:17 Israel
says Hamas chief killed in Gaza (Al Jazeera); 08:27 Gambia count: 21 of
53 seats declared (3News); 13:00 Abu Dhabi GP lights out at Yas Marina.

Briefs (13-46) — source in brackets:
13. YEMEN - Govt claims 8 strikes on Houthis in Taiz [Tribune India].
14. LEBANON - Aoun urges calm after Hezbollah clashes [Reuters/JPost].
15. ISRAEL - Eisenkot races deadline to form govt [Horizon/ToI].
16. NIGERIA - Plateau attack toll rises to 80 [Reuters].
17. CHANNEL - Two more migrants die in crossing [Horizon/BBC].
18. AUSTRALIA - Surfer dies in shark attack in NSW [BBC].
19. AUSTRALIA - Meta cut 1.5m teen accounts in a year [Reuters].
20. ECUADOR - El Nino floods kill one, three missing [Al Jazeera].
21. USA - Storms threaten 29m after tornadoes [Orbis Weather].
22. CYCLONE - Bertrand spins at 165 km/h, no land hit [Orbis].
23. INDONESIA - Deep M5.6 quake under Java Sea [Orbis/USGS].
24. CANADA - Canada beat Jamaica 3-1 for W title [Al Jazeera; played
    Sat 5 Dec, reported Sun 6 Dec].
25. WALES - Norway rout ends Wales World Cup hopes [BBC; played Sat,
    reported Sun].
26. F2 - Dunne first Irish Formula 2 champion [BBC/Pirelli].
27. BOXING - Benavidez KOs Cieslak for WBC crown [AP; fought Sat,
    reported Sun].
28. SPAIN - Raphinha hits 100th Barca goal in 4-1 win [AA; played Sat,
    reported Sun].
29. UK - Glazer: I don't blame Man Utd fans [BBC].
30. UK - Police probe part of Letby investigation [BBC].
31. USA - Mangione lawyers seek 25-year maximum [BBC].
32. GREECE - Tax site taken offline in cyber-attack [BBC].
33. EURO 2028 - Draw takes place on Sunday [BBC].
34. FILM - 'A Girl Unknown' wins Golden Hanoman [Variety].
35. INDIA - India unveils home-grown weather tech [Greater Kashmir].
36. UK - Burnham's Man City talks to be published [BBC].
37. UK - Business secretary warns on AI laws [BBC].
38. UK - McIlroy mulls break after 2027 Ryder Cup [BBC].
39. UK - Tongue ruled out of South Africa tour [BBC].
40. USA - USA beat Mexico 3-1 for third place [Al Jazeera; played Sat,
    reported Sun].
41. UK - Leeds charity makes 20,000th delivery [BBC].
42. USA - FBI: AI attack tools hit governments [Cyber brief, 6 Dec].
43. UK - Woman hurt after pipe bomb posted [BBC].
44. RUGBY - Leicester beat Harlequins 32-28 [dave.sport].
45. TECH - Chrome to drop P-256 certificates [Cyber brief, 6 Dec].
46. EUROPE - Police smash SEVA laundering ring [Cyber brief, 6 Dec].

## Build notes
- main.py is written from scratch in this session (own 5x7 pixel font,
  own layout geometry, own palette and art code); no code copied from
  earlier days' entries or the kit starter. The 20261205 SELF-REVIEW.md
  was read for the scoring rubric only.
- check_fits() asserts at build time: every headline/secondary/brief
  fits its box; N_STORIES == 46.
- v1 render check found one overflow (numbers caption "65" ran past the
  right edge) and two map dots too close together; both fixed in v2.
  Three secondary titles/bodies also failed check_fits on first render
  and were shortened before the v1 commit (Pakistan mine, Sunderland,
  Dubai Britons).
- Anchor line was printed in the parent session's tool output before
  the first counted write (read of .makefun/freshness.json).
