import re
from pathlib import Path

src = Path("Desktop.txt")
text = src.read_text(encoding="utf-8")

# Удаляем все Vector-блоки, которые стоят перед button-body после heart.
# В исходнике других Vector нет, поэтому глобальная замена безопасна.
pattern = re.compile(r'/\* Vector \*/.*?(?=/\* button-body \*/)', re.S)
fixed = pattern.sub('', text)

Path("Desktop.fixed.txt").write_text(fixed, encoding="utf-8")
print("Готово: Mobile.fixed.txt")