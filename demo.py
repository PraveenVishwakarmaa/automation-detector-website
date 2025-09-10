#!/usr/bin/env python3
"""
Demo script to test the Automated Browser Detection Website
This script demonstrates how the website detects automated browsers
"""

import time
try:
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By
    SELENIUM_AVAILABLE = True
except ImportError:
    SELENIUM_AVAILABLE = False

def test_automation_detection():
    """Test the website with an automated browser"""
    if not SELENIUM_AVAILABLE:
        print("❌ Selenium not installed. Install with: pip install selenium")
        print("📝 Manual testing instructions:")
        print("1. Open debug.html in a regular browser → Should show 'Human Browser Detected'")
        print("2. Open index.html in a regular browser → Should redirect to login.html")
        print("3. Use automation tools → Should show 404 error page")
        return

    print("🤖 Testing Automated Browser Detection")
    print("=" * 50)
    
    # Setup Chrome options for automation
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Run headless
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    
    try:
        print("🚀 Starting automated browser (Chrome + Selenium)...")
        driver = webdriver.Chrome(options=chrome_options)
        
        # Navigate to the website
        file_path = "file://" + os.path.abspath("index.html")
        print(f"📂 Opening: {file_path}")
        driver.get(file_path)
        
        # Wait for page to load and detection to run
        time.sleep(3)
        
        # Check page content
        page_source = driver.page_source.lower()
        page_title = driver.title
        
        print(f"📄 Page Title: {page_title}")
        
        # Check current URL and page content
        current_url = driver.current_url
        print(f"🌐 Current URL: {current_url}")
        
        # Check if redirected to 404 page
        if "404" in current_url or "404" in page_source:
            print("✅ SUCCESS: Automated browser was detected!")
            print("🚫 Website correctly redirected to 404 page")
            
            # Try to get HTTP status code (limited in Selenium)
            try:
                # Check for 404 indicators in page
                if "404" in page_source and ("not found" in page_source.lower() or "automated" in page_source.lower()):
                    print("📊 HTTP Status: 404 (indicated by page content)")
                else:
                    print("📊 HTTP Status: Unknown (check server logs)")
            except Exception as e:
                print(f"📊 HTTP Status: Could not determine ({e})")
                
        elif "login" in page_source or "securelogin" in page_source:
            print("❌ FAILED: Automated browser was NOT detected")
            print("🔓 Website showed login page (should show 404)")
        else:
            print("⚠️  UNKNOWN: Unexpected page content")
            print("📝 Page preview:", page_source[:200] + "...")
            print("🌐 Final URL:", current_url)
        
        driver.quit()
        
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        print("💡 Make sure ChromeDriver is installed and accessible")

def show_manual_instructions():
    """Show manual testing instructions"""
    print("\n" + "🧪 MANUAL TESTING GUIDE")
    print("=" * 50)
    print("1. 👤 Normal Browser Test:")
    print("   • Open index.html in Chrome/Firefox/Safari")
    print("   • Should automatically redirect to login.html")
    print("   • Login with: admin / password123")
    print("")
    print("2. 🤖 Automation Test:")
    print("   • Use Selenium, Puppeteer, or similar tools")
    print("   • Should show 404 error page with robot emoji")
    print("   • Check browser console for detection logs")
    print("")
    print("3. 🔍 Detection Methods:")
    print("   • navigator.webdriver property")
    print("   • Missing browser plugins")
    print("   • Automation-specific properties")
    print("   • WebGL renderer detection")
    print("   • And 4 more methods!")

if __name__ == "__main__":
    import os
    
    print("🔐 Automated Browser Detection Demo")
    print("=" * 50)
    
    # Check if index.html exists
    if not os.path.exists("index.html"):
        print("❌ index.html not found in current directory")
        print("💡 Make sure you're running this script from the website directory")
        exit(1)
    
    # Run automated test
    test_automation_detection()
    
    # Show manual instructions
    show_manual_instructions()
    
    print("\n" + "🎯 GitHub Deployment")
    print("=" * 50)
    print("1. Create a new repository on GitHub")
    print("2. Upload all files (index.html, login.html, README.md, etc.)")
    print("3. Enable GitHub Pages in repository settings")
    print("4. Your site will be live at: https://username.github.io/repo-name")
    print("\n🚀 Ready for deployment!") 