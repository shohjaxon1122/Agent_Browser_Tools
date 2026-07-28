# Agent Browser Tools 🤖🌐

**[English]** | **[Русский]** | **[O'zbekcha]**

---

### [English]
Agent Browser Tools is an advanced, universal script designed to empower AI agents (both text-based and multimodal) with the ability to navigate websites, interact with the DOM, and debug errors just like a human developer. Using Playwright under the hood, this tool bridges the gap between AI agents and real-world web environments.

**Advanced Features:**
- **Accessibility (a11y) Tree (YAML):** Extracts the page structure into a clean, highly optimized YAML format using `aria_snapshot()`. Perfect for text-only LLMs.
- **Visual Labeling (Vimium-style):** Injects numbered red boxes over interactive elements (buttons, links, inputs). This allows multimodal models to accurately say "Click on element [3]" without struggling with complex HTML selectors.
- **Bounding Boxes:** Extracts exact `(x, y, w, h)` coordinates for all DOM elements.
- **Configurable Network Interception:** Captures API requests (Fetch/XHR) and responses in the background. You can toggle what to intercept (e.g., `json`, `text`, `image`). By default, only `json` is captured to save memory.
- **Storage Management:** Read and write LocalStorage and Cookies to easily mock authenticated states.
- **Error Tracking:** Automatically catches JavaScript console errors and network failures.

---

### [Русский]
Agent Browser Tools — это продвинутый универсальный скрипт, созданный для того, чтобы дать ИИ-агентам (как текстовым, так и мультимодальным) возможность взаимодействовать с веб-сайтами, читать DOM и находить ошибки так же, как это делает разработчик. 

**Продвинутые возможности:**
- **Дерево доступности (a11y) в YAML:** Извлекает структуру страницы в чистом, оптимизированном формате YAML с помощью `aria_snapshot()`. Идеально для текстовых LLM.
- **Визуальная разметка (в стиле Vimium):** Рисует пронумерованные красные рамки поверх интерактивных элементов. Это позволяет мультимодальным моделям точно указывать: "Нажми на элемент [3]".
- **Координаты (Bounding Boxes):** Извлекает точные координаты `(x, y, w, h)` для элементов DOM.
- **Настраиваемый перехват сети:** Захватывает фоновые API-запросы (Fetch/XHR) и их ответы. Вы можете выбрать, что перехватывать (например, `json`, `text`, `image`). По умолчанию включен только `json` для экономии памяти.
- **Управление хранилищем:** Чтение и запись LocalStorage и Cookies для легкой имитации авторизации.
- **Отслеживание ошибок:** Автоматически перехватывает ошибки консоли JavaScript и сбои сети.

---

### [O'zbekcha]
Agent Browser Tools — bu sun'iy intellekt agentlariga (matnli va multimodal) xuddi haqiqiy dasturchilar kabi veb-saytlarga kirish, DOM bilan ishlash va xatolarni topish imkonini beruvchi keng qamrovli skript. Playwright yordamida ishlovchi ushbu vosita AI agentlari va haqiqiy veb-muhit o'rtasidagi mukammal ko'prikdir.

**Kengaytirilgan Imkoniyatlar (Advanced Features):**
- **Accessibility (a11y) Daraxti (YAML):** Sahifa tuzilmasini LLM lar tushunishi uchun eng maqbul bo'lgan toza YAML formatida (`aria_snapshot()`) o'qib beradi.
- **Vizual elementlarni raqamlash (Vimium-style):** Barcha bosish mumkin bo'lgan elementlar (tugmalar, havolalar) ustiga qizil raqamlar chizadi. Bu multimodal agentlarga "3-raqamli tugmani bos" deb aniq buyruq berish imkonini yaratadi.
- **Koordinatalar (Bounding Boxes):** Soddalashtirilgan DOM ichida barcha elementlarning ekrandagi aniq o'rnini `(x, y, kenglik, balandlik)` aniqlab beradi.
- **Sozlanuvchi Tarmoq Ushlagich (Network Interceptor):** Orqa fonda ketayotgan API so'rovlarini (Fetch/XHR) ushlab qoladi. Sozlamalar orqali nimani ushlashni (`json`, `text`, `image`) tanlash mumkin. Xotirani tejash uchun odatiy holatda faqat `json` ushlanadi.
- **Xotirani Boshqarish (Storage):** LocalStorage va Cookies ni o'qish va yozish imkoniyati (masalan, tizimga kirgan foydalanuvchini simulyatsiya qilish uchun).
- **Xatolarni kuzatish:** JavaScript konsol xatolari va tarmoqdagi 4xx/5xx xatolarni avtomatik tutib oladi.

---

## 🛠 Installation / Установка / O'rnatish

```bash
# Install python dependencies
pip install -r requirements.txt

# Install Playwright browsers (Chromium)
python -m playwright install chromium
```

## 🚀 Usage / Использование / Foydalanish

You can use the tool both via CLI and as a Python module. 
*(Siz bu vositadan ham CLI (Terminal) orqali, ham Python moduli sifatida foydalanishingiz mumkin)*

### Test Example
```bash
python example_usage.py
```

### CLI Commands

```bash
# 1. Navigate to a URL
python agent_browser.py goto --url "https://example.com"

# 2. Get Accessibility Tree (YAML)
python agent_browser.py get_a11y

# 3. Get Simplified DOM with Coordinates
python agent_browser.py get_dom

# 4. Highlight elements & Take Screenshot
python agent_browser.py highlight
python agent_browser.py get_screenshot --out "screenshot.png"

# 5. Check Console & Network Errors
python agent_browser.py get_errors

# 6. Read Network Traffic (Configurable Interception)
# Default intercepts json. You can intercept images and text by passing --intercept
python agent_browser.py get_traffic --intercept "json,image,text"

# 7. Local Storage and Cookies
python agent_browser.py get_storage
```
