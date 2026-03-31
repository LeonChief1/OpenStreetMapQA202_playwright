# OpenStreetMapQA202_playwright

### Шаги
1. Склонировать проект `https://github.com/LeonChief1/OpenStreetMapQA202_playwright.git
2. Установить все зависимости `pip3 install -r requirements.txt`
3. Запустить тесты `python3.10 -m pytest --alluredir=allure-files`
4. Сгенерировать отчет `allure generate allure-files -o allure-report`
5. Открыть отчет `allure open allure-report`

- Или перейти в директорию `cd allure-report`
- Запустить сервер http `python -m http.server 8080`
- Зайти на страницу с отчетом по ссылке: `http://localhost:8080`

### Стек:
- pytest
- playwright
- allure

### Структура:
- ./playwright_test/tests - тесты
- pytest.ini - главный конфигурационный файл для тестов в Pytest
- requirements.txt - список всех небходимых зависимостей
