import os
import time
import json
from agent_browser import AgentBrowser

def test_advanced_features():
    print("Initializing Agent Browser with json network interception...")
    browser = AgentBrowser(headless=True, intercept_types=["json"])
    
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        test_file_url = f"file:///{current_dir.replace('\\', '/')}/test_page.html"
        
        print(f"\n1. Navigating to {test_file_url}")
        browser.goto(test_file_url)
        browser.page.wait_for_timeout(1000)
        
        print("\n2. Getting Accessibility (a11y) Tree:")
        a11y = browser.get_a11y_tree()
        print("-" * 40)
        print(a11y.strip())
        print("-" * 40)
        
        print("\n3. Testing Local Storage:")
        browser.type("#username", "Agent007")
        browser.click("#saveBtn")
        browser.page.wait_for_timeout(500)
        storage = browser.get_storage()
        print("Storage Content:", storage["localStorage"])
        
        print("\n4. Testing Fetch Network Interception:")
        browser.click("#fetchBtn")
        browser.page.wait_for_timeout(1500) # Wait for network
        traffic = browser.get_network_traffic()
        print(f"Captured {len(traffic)} network requests:")
        for t in traffic:
            print(f"  - [{t['method']}] {t['url']} ({t['content_type']}) - Status: {t['status']}")
            
        print("\n5. Highlighting Elements & Taking Screenshot:")
        highlights = browser.highlight_interactive_elements()
        print(f"Highlighted {highlights['highlighted_count']} interactive elements.")
        
        screenshot = browser.get_screenshot("advanced_screenshot.png")
        print(f"Screenshot saved to advanced_screenshot.png")
        
        print("\n6. Getting Simplified DOM (with Bounding Boxes):")
        dom = browser.get_simplified_dom()
        print("-" * 40)
        print(dom.strip())
        print("-" * 40)
            
    finally:
        browser.close()
        print("\nBrowser closed.")

if __name__ == "__main__":
    test_advanced_features()
