# P2P Helper

Калькулятор P2P-арбитража: курсы ЦБ РФ, история сделок, доход с диаграммой.

## Файлы
- `index.html`: сайт
- `server.py`: локальный сервер, берёт курсы напрямую с cbr.ru

## Запуск на компьютере
    python server.py
Откройте http://localhost:8000

## GitHub Pages
Settings → Pages → Deploy from a branch → main, / (root) → Save.
На Pages `server.py` не работает: курсы загружаются с зеркала cbr-xml-daily.ru.

## Вход по почте (Supabase)
1. Создайте проект на supabase.com.
2. SQL Editor: вставьте содержимое `setup.sql` и нажмите Run.
3. Authentication → Sign In / Providers → Email: выключите Confirm email, сохраните.
4. Скопируйте Project URL и publishable (anon) key в начало скрипта в `index.html`.

Без этих данных вход отключён, а история хранится в браузере.
Почта не подтверждается, восстановления пароля нет: для этого нужен свой SMTP и доработка сайта.
