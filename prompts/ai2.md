# AI 2 — ChatGPT

- **Туслах:** ChatGPT (chatgpt.com)
- **Загвар:** GPT-6 (OpenAI reasoning model)
- **Огноо:** 2026-12-11
- **Өгсөн контекст:** `calc.py`-гийн бүтэн агуулга (толгойн тайлбар буюу спецификацитай нь)

## Prompt 1 — эхний багц

> Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий.
>
> *(доор нь calc.py-г бүтнээр нь хуулж өгсөн)*

**Үр дүн:** `tests_ai2/test_calc.py`-гийн эхний хэсэг — 12 тест функц (63 тест). ChatGPT файлыг `test_lab13.py` гэж нэрлэж, `from lab13 import ...` гэж байхгүй модуль импортолсон.
- Засаагүй хувилбар: `results/pytest-ai2-raw.txt` — `ModuleNotFoundError: No module named 'lab13'`.
- Импортыг `from calc import ...` болгож зассаны дараа: `results/pytest-ai2-before.txt` — 2 failed, 61 passed; `results/cov-ai2-before.json` — Line 100%, Branch 100%.

## Prompt 2 — хамралтаар давталт (ижил чатад)

> pytest --cov=calc --cov-branch --cov-report=term-missing ажиллуулахад Missing багана хоосон, Line 100% Branch 100% гарлаа. Модулийн нэр lab13 биш calc байсан тул импортыг "from calc import ..." болгож засав. total_score(5, 41, 5, 5, 15) болон total_score(10, 41, 10, 10, 30) дээр ValueError гарсангүй. Хамралт дүүрсэн тул спецификацийн зааг ба инвариантыг илүү сайн шалгах НЭМЭЛТ тестүүд бич (зөвхөн шинэ тестүүдийг, from calc import ашиглан).

**Үр дүн:** 18 шинэ тест функц (78 тест) файлын «давталт 1 (ChatGPT)» хэсэгт нэмэгдсэн.
- Засаагүй ажиллуулалт: `results/pytest-ai2-iter-raw.txt` — 8 failed, 131 passed, 2 xfailed.
- Ангилж зассаны дараа: `results/pytest-ai2-after.txt` — 133 passed, 8 xfailed; `results/cov-ai2-after.json` — Line 100%, Branch 100%.
