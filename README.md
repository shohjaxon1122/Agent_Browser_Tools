# Agent Browser Tools 🤖🌐

**[English]**
Agent Browser Tools is a universal script designed to empower AI agents (both text-based and multimodal) with the ability to navigate websites, interact with the DOM, and debug errors just like a human developer. Using Playwright under the hood, this tool allows agents to capture screenshots, read simplified DOM trees (optimized for LLMs), catch JavaScript console errors, and track failing network requests. It serves as the ultimate bridge between AI agents and real-world web environments.

**[Русский]**
Agent Browser Tools — это универсальный скрипт, созданный для того, чтобы дать ИИ-агентам (как текстовым, так и мультимодальным) возможность взаимодействовать с веб-сайтами, читать DOM и находить ошибки так же, как это делает разработчик. Используя Playwright, этот инструмент позволяет агентам делать снимки экрана, читать упрощенное дерево DOM (оптимизированное для LLM), перехватывать ошибки JavaScript в консоли и отслеживать неудачные сетевые запросы. Это идеальный мост между ИИ-агентами и реальной веб-средой.

**[O'zbekcha]**
Agent Browser Tools — bu sun'iy intellekt agentlariga (matnli va multimodal) xuddi haqiqiy dasturchilar kabi veb-saytlarga kirish, DOM bilan ishlash va xatolarni topish imkonini beruvchi universal skript. Playwright yordamida ishlovchi ushbu vosita agentlarga ekranni suratga olish, soddalashtirilgan DOM (LLM modellar uchun optimallashtirilgan) ni o'qish, konsoldagi JavaScript xatolarini ushlab qolish hamda ishlamayotgan tarmoq (network) so'rovlarini kuzatish imkonini beradi. Bu AI agentlari va haqiqiy veb-muhit o'rtasidagi mukammal ko'prikdir.

## Usage / Использование / Foydalanish

```bash
# Install dependencies
pip install -r requirements.txt
python -m playwright install chromium

# Run the test script
python example_usage.py

# CLI usage examples
python agent_browser.py goto --url "https://example.com"
python agent_browser.py get_screenshot --out "screenshot.png"
python agent_browser.py get_dom
python agent_browser.py get_errors
```
