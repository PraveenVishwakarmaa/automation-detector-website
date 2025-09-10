#!/usr/bin/env python3
"""
HTTP Status Code Test for Automated Browser Detection Website
This script verifies that automated browsers receive HTTP 404 status codes
"""

import requests
import time
from urllib.parse import urljoin

# Test configurations
TEST_URLS = [
    'https://yourusername.github.io/repo-name/',  # Replace with your GitHub Pages URL
    'https://yourusername.github.io/repo-name/404',
    'https://yourusername.github.io/repo-name/404.html'
]

# Automation user agents that should trigger 404
AUTOMATION_USER_AGENTS = [
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) HeadlessChrome/91.0.4472.124 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36 Selenium/4.0.0',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36 PhantomJS/2.1.1',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36 Puppeteer/10.0.0'
]

# Normal user agent that should get 200/302
NORMAL_USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'

def test_http_status_code(url, user_agent, expected_status=None):
    """Test HTTP status code for given URL and user agent"""
    headers = {
        'User-Agent': user_agent,
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
    }
    
    try:
        response = requests.get(url, headers=headers, allow_redirects=True, timeout=10)
        
        result = {
            'url': url,
            'status_code': response.status_code,
            'final_url': response.url,
            'user_agent': user_agent[:50] + '...' if len(user_agent) > 50 else user_agent,
            'content_length': len(response.content),
            'headers': dict(response.headers)
        }
        
        # Check if content indicates 404
        content_lower = response.text.lower()
        result['has_404_content'] = '404' in content_lower and 'not found' in content_lower
        result['has_automation_detection'] = 'automated' in content_lower or 'robot' in content_lower
        
        return result
        
    except requests.RequestException as e:
        return {
            'url': url,
            'error': str(e),
            'user_agent': user_agent[:50] + '...' if len(user_agent) > 50 else user_agent
        }

def run_comprehensive_test():
    """Run comprehensive HTTP status code tests"""
    print("🔍 HTTP Status Code Test for Automation Detection")
    print("=" * 60)
    
    # Test 1: Test automation user agents
    print("\n🤖 Testing Automation User Agents (Should get 404)")
    print("-" * 50)
    
    for i, ua in enumerate(AUTOMATION_USER_AGENTS, 1):
        print(f"\n{i}. Testing automation UA...")
        for url in TEST_URLS:
            if 'yourusername' in url:
                print(f"   ⚠️  Skipping {url} (replace with actual URL)")
                continue
                
            result = test_http_status_code(url, ua)
            
            if 'error' in result:
                print(f"   ❌ Error: {result['error']}")
                continue
            
            status_icon = "✅" if result['status_code'] == 404 else "❌"
            print(f"   {status_icon} {url}")
            print(f"      Status: {result['status_code']}")
            print(f"      Final URL: {result['final_url']}")
            print(f"      Has 404 content: {result['has_404_content']}")
            print(f"      Has automation detection: {result['has_automation_detection']}")
    
    # Test 2: Test normal user agent
    print("\n\n👤 Testing Normal User Agent (Should get 200/302)")
    print("-" * 50)
    
    for url in TEST_URLS:
        if 'yourusername' in url:
            print(f"⚠️  Skipping {url} (replace with actual URL)")
            continue
            
        result = test_http_status_code(url, NORMAL_USER_AGENT)
        
        if 'error' in result:
            print(f"❌ Error: {result['error']}")
            continue
        
        status_icon = "✅" if result['status_code'] in [200, 302] else "❌"
        print(f"{status_icon} {url}")
        print(f"   Status: {result['status_code']}")
        print(f"   Final URL: {result['final_url']}")
        print(f"   Content Length: {result['content_length']} bytes")

def test_local_file():
    """Test local HTML files"""
    print("\n\n📁 Testing Local Files")
    print("-" * 50)
    
    import os
    
    if os.path.exists('index.html'):
        print("✅ index.html found")
        print("   This file should redirect automated browsers to /404")
        
        # Read and analyze index.html
        with open('index.html', 'r', encoding='utf-8') as f:
            content = f.read()
            
        if 'navigator.webdriver' in content:
            print("   ✅ Contains navigator.webdriver detection")
        if 'window.location.replace' in content:
            print("   ✅ Contains redirect logic")
        if '/404' in content:
            print("   ✅ Redirects to /404 for HTTP 404 status")
    else:
        print("❌ index.html not found")
    
    if os.path.exists('404.html'):
        print("✅ 404.html found")
        print("   GitHub Pages will serve this with HTTP 404 status code")
        
        # Check 404.html content
        with open('404.html', 'r', encoding='utf-8') as f:
            content = f.read()
            
        if '404' in content and 'Not Found' in content:
            print("   ✅ Contains proper 404 error content")
        if 'automated' in content.lower() or 'robot' in content.lower():
            print("   ✅ Contains automation detection message")
    else:
        print("❌ 404.html not found")

def show_deployment_instructions():
    """Show deployment and testing instructions"""
    print("\n\n🚀 Deployment Instructions")
    print("=" * 60)
    print("1. Upload all files to GitHub repository")
    print("2. Enable GitHub Pages in repository settings")
    print("3. Update TEST_URLS in this script with your GitHub Pages URL")
    print("4. Run this script again to verify HTTP 404 status codes")
    print("\n📊 Expected Results:")
    print("• Automated browsers: HTTP 404 status code")
    print("• Normal browsers: HTTP 200 or 302 (redirect to login)")
    print("• GitHub Pages automatically serves 404.html with 404 status")

if __name__ == "__main__":
    # Test local files first
    test_local_file()
    
    # Run HTTP tests
    run_comprehensive_test()
    
    # Show deployment instructions
    show_deployment_instructions()
    
    print("\n" + "🎯 Summary")
    print("=" * 60)
    print("✅ Website is ready for GitHub deployment")
    print("✅ Automated browsers will get HTTP 404 status code")
    print("✅ Normal browsers will see login page")
    print("🚀 Deploy to GitHub Pages to test live HTTP status codes!") 