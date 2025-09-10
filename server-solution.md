# Server-Side Solutions for HTTP 404 Status Code

If you need actual HTTP 404 status codes (not just GitHub Pages), here are server-side solutions:

## 🔧 Option 1: PHP Solution

Create `index.php`:
```php
<?php
// Get user agent
$userAgent = $_SERVER['HTTP_USER_AGENT'] ?? '';
$isAutomated = false;

// Server-side detection
$automationIndicators = ['selenium', 'webdriver', 'phantomjs', 'puppeteer', 'headlesschrome'];
foreach ($automationIndicators as $indicator) {
    if (stripos($userAgent, $indicator) !== false) {
        $isAutomated = true;
        break;
    }
}

if ($isAutomated) {
    http_response_code(404);
    include '404.html';
    exit;
}

// Redirect to login for normal users
header('Location: login.html');
exit;
?>
```

## 🔧 Option 2: Node.js/Express Solution

```javascript
const express = require('express');
const app = express();

app.get('/', (req, res) => {
    const userAgent = req.get('User-Agent') || '';
    const automationPatterns = ['selenium', 'webdriver', 'phantomjs', 'puppeteer'];
    
    const isAutomated = automationPatterns.some(pattern => 
        userAgent.toLowerCase().includes(pattern)
    );
    
    if (isAutomated) {
        return res.status(404).sendFile(__dirname + '/404.html');
    }
    
    res.redirect('/login.html');
});

app.listen(3000);
```

## 🔧 Option 3: Netlify/Vercel Functions

### Netlify Functions (`netlify/functions/check.js`):
```javascript
exports.handler = async (event, context) => {
    const userAgent = event.headers['user-agent'] || '';
    const automationPatterns = ['selenium', 'webdriver', 'puppeteer'];
    
    const isAutomated = automationPatterns.some(pattern => 
        userAgent.toLowerCase().includes(pattern)
    );
    
    if (isAutomated) {
        return {
            statusCode: 404,
            body: 'Not Found - Automated access detected'
        };
    }
    
    return {
        statusCode: 302,
        headers: { Location: '/login.html' }
    };
};
```

## 🔧 Option 4: Apache .htaccess

```apache
RewriteEngine On

# Detect automation in user agent
RewriteCond %{HTTP_USER_AGENT} "selenium|webdriver|phantomjs|puppeteer" [NC]
RewriteRule ^(.*)$ /404.html [R=404,L]

# Normal users go to login
RewriteRule ^$ /login.html [R=302,L]
```

## 📊 Deployment Options

| Platform | HTTP 404 Support | Complexity |
|----------|------------------|------------|
| GitHub Pages | ✅ (via 404.html) | Easy |
| Netlify | ✅ (Functions) | Medium |
| Vercel | ✅ (Functions) | Medium |
| PHP Hosting | ✅ (Native) | Easy |
| Node.js Server | ✅ (Native) | Medium |

## 🎯 Recommendation

For **GitHub Pages**: Use the current solution with `404.html` - GitHub automatically serves it with HTTP 404 status code.

For **Full Control**: Use PHP or Node.js server solutions for complete server-side detection and proper HTTP status codes. 