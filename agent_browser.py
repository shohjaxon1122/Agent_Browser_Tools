import os
import json
import base64
import argparse
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

class AgentBrowser:
    def __init__(self, headless=True, intercept_types=None):
        """
        intercept_types: list of strings, e.g., ["json", "text", "image"]
        """
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=headless)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        
        self.intercept_types = intercept_types if intercept_types is not None else ["json"]
        
        # State to store logs and traffic
        self.console_messages = []
        self.network_errors = []
        self.network_traffic = []

        # Listeners
        self.page.on("console", self._handle_console)
        self.page.on("response", self._handle_response)
        self.page.on("pageerror", self._handle_pageerror)

    def _handle_console(self, msg):
        self.console_messages.append({"type": msg.type, "text": msg.text})

    def _handle_response(self, response):
        try:
            is_error = response.status >= 400
            content_type = response.headers.get("content-type", "")
            
            should_intercept = False
            if "json" in self.intercept_types and "application/json" in content_type:
                should_intercept = True
            if "text" in self.intercept_types and ("text/" in content_type or "application/xml" in content_type):
                should_intercept = True
            if "image" in self.intercept_types and "image/" in content_type:
                should_intercept = True
                
            body_text = None
            
            if is_error:
                # For errors, we don't strictly try to get the body in sync listener to avoid blocking,
                # but we record the error.
                self.network_errors.append({
                    "url": response.url,
                    "status": response.status,
                    "status_text": response.status_text
                })
                
            if should_intercept:
                # Getting body synchronously in a handler might fail if it's too large or connection closes
                # For safety in this tool, we will just record the metadata in the listener.
                # If body is strictly required, it's safer to intercept routes (page.route) instead of response event.
                self.network_traffic.append({
                    "url": response.url,
                    "method": response.request.method,
                    "status": response.status,
                    "content_type": content_type
                })
        except Exception as e:
            pass # Ignore listener exceptions to not crash the browser

    def _handle_pageerror(self, error):
        self.console_messages.append({"type": "pageerror", "text": str(error)})

    def goto(self, url):
        self.page.goto(url, wait_until="networkidle")
        return {"status": "success", "url": self.page.url}

    def get_screenshot(self, output_file=None):
        screenshot_bytes = self.page.screenshot(full_page=True)
        base64_str = base64.b64encode(screenshot_bytes).decode('utf-8')
        
        result = {"base64": base64_str}
        if output_file:
            with open(output_file, 'wb') as f:
                f.write(screenshot_bytes)
            result["file"] = output_file
        return result

    def highlight_interactive_elements(self):
        """Injects JS to draw boxes and numbers over interactive elements (Vimium style)."""
        js_code = """
        () => {
            // Remove old highlights if any
            document.querySelectorAll('.agent-highlight-box').forEach(e => e.remove());
            
            let index = 0;
            const elements = document.querySelectorAll('button, a, input, select, textarea, [role="button"], [tabindex]');
            
            elements.forEach(el => {
                const rect = el.getBoundingClientRect();
                if (rect.width === 0 || rect.height === 0) return;
                
                // Draw label
                const label = document.createElement('div');
                label.className = 'agent-highlight-box';
                label.innerText = `[${index}]`;
                label.style.position = 'absolute';
                label.style.left = `${rect.left + window.scrollX}px`;
                label.style.top = `${rect.top + window.scrollY}px`;
                label.style.background = 'red';
                label.style.color = 'white';
                label.style.fontSize = '12px';
                label.style.fontWeight = 'bold';
                label.style.padding = '2px';
                label.style.zIndex = '999999';
                label.style.border = '1px solid black';
                label.style.pointerEvents = 'none'; // Pass clicks through
                
                document.body.appendChild(label);
                
                // Outline element
                el.style.outline = '2px solid red';
                el.dataset.agentIndex = index;
                index++;
            });
            return index; // Total elements highlighted
        }
        """
        count = self.page.evaluate(js_code)
        return {"highlighted_count": count}

    def get_simplified_dom(self):
        """Returns simplified DOM text WITH bounding box coordinates."""
        js_code = """
        () => {
            const result = [];
            const elements = document.querySelectorAll('h1, h2, h3, p, a, button, input');
            elements.forEach(el => {
                const rect = el.getBoundingClientRect();
                const tag = el.tagName.toLowerCase();
                let text = el.innerText || el.value || el.placeholder || '';
                text = text.trim().replace(/\\n/g, ' ');
                if (!text && tag !== 'input') return;
                
                result.push(`[${tag}] (x:${Math.round(rect.x)}, y:${Math.round(rect.y)}, w:${Math.round(rect.width)}, h:${Math.round(rect.height)}) ${text}`);
            });
            return result.join('\\n');
        }
        """
        dom_with_boxes = self.page.evaluate(js_code)
        return dom_with_boxes

    def get_a11y_tree(self):
        """Returns the accessibility tree, heavily optimized for text models."""
        try:
            return self.page.aria_snapshot()
        except Exception as e:
            return f"Error getting aria snapshot: {e}"

    def get_errors(self):
        return {
            "console": self.console_messages,
            "network": self.network_errors
        }
        
    def get_network_traffic(self):
        return self.network_traffic

    def get_storage(self):
        """Get Cookies and LocalStorage"""
        cookies = self.context.cookies()
        local_storage = self.page.evaluate("() => JSON.stringify(localStorage)")
        return {
            "cookies": cookies,
            "localStorage": json.loads(local_storage)
        }
        
    def set_storage(self, cookies=None, local_storage=None):
        if cookies:
            self.context.add_cookies(cookies)
        if local_storage:
            js_code = "() => { "
            for k, v in local_storage.items():
                js_code += f"localStorage.setItem('{k}', '{v}'); "
            js_code += "}"
            self.page.evaluate(js_code)
        return {"status": "success"}

    def execute_js(self, code):
        try:
            result = self.page.evaluate(code)
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "error", "error": str(e)}

    def click(self, selector):
        try:
            self.page.click(selector)
            return {"status": "success"}
        except Exception as e:
            return {"status": "error", "error": str(e)}

    def type(self, selector, text):
        try:
            self.page.fill(selector, text)
            return {"status": "success"}
        except Exception as e:
            return {"status": "error", "error": str(e)}

    def close(self):
        self.context.close()
        self.browser.close()
        self.playwright.stop()


def main():
    parser = argparse.ArgumentParser(description="Agent Browser Tool CLI")
    parser.add_argument("action", help="goto, get_screenshot, get_dom, get_a11y, highlight, get_errors, get_traffic, get_storage")
    parser.add_argument("--url", help="URL to visit")
    parser.add_argument("--out", help="Screenshot output file path")
    parser.add_argument("--intercept", help="Comma-separated types to intercept (json,text,image)", default="json")
    
    args = parser.parse_args()
    intercept_types = args.intercept.split(",")
    
    browser = AgentBrowser(headless=True, intercept_types=intercept_types)
    
    result = {}
    try:
        if args.url and args.action != "goto":
            browser.goto(args.url)
            
        if args.action == "goto":
            result = browser.goto(args.url)
        elif args.action == "get_screenshot":
            result = browser.get_screenshot(args.out)
            if args.out and "base64" in result:
                del result["base64"]
        elif args.action == "get_dom":
            result = {"dom": browser.get_simplified_dom()}
        elif args.action == "get_a11y":
            result = {"a11y_tree": browser.get_a11y_tree()}
        elif args.action == "highlight":
            result = browser.highlight_interactive_elements()
        elif args.action == "get_errors":
            result = browser.get_errors()
        elif args.action == "get_traffic":
            result = {"traffic": browser.get_network_traffic()}
        elif args.action == "get_storage":
            result = browser.get_storage()
        else:
            result = {"error": f"Invalid action: {args.action}"}
            
    finally:
        browser.close()
        
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
