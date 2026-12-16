# Security headers for hosts that support them (Cloudflare Pages / Netlify use the _headers file).
# GitHub Pages ignores this file, so on GitHub Pages only the <meta> measures apply (see docs/SECURITY.md).
import os
SB = 'mysdjdkgpwudrrrwdgag.supabase.co'
CSP = '; '.join([
    "default-src 'self'",
    "script-src 'self' 'unsafe-inline' https://www.googletagmanager.com https://www.google-analytics.com",
    "connect-src 'self' https://" + SB + " wss://" + SB + " https://api.web3forms.com https://www.google-analytics.com https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com",
    "img-src 'self' data: blob: https://madiva.in https://www.madiva.in https://images.unsplash.com https://www.google-analytics.com https://*.google-analytics.com https://*.googletagmanager.com https://www.google.com",
    "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com",
    "font-src 'self' data: https://fonts.gstatic.com",
    "frame-src https://www.google.com https://maps.google.com https://www.googletagmanager.com",
    "media-src 'self' data: blob:",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self' https://api.web3forms.com https://www.google.com https://wa.me",
    "frame-ancestors 'self'",
])
HEADERS = ("# Security headers. Used by Cloudflare Pages / Netlify. GitHub Pages ignores this file.\n"
           "/*\n"
           "  Content-Security-Policy: " + CSP + "\n"
           "  X-Content-Type-Options: nosniff\n"
           "  X-Frame-Options: SAMEORIGIN\n"
           "  Referrer-Policy: strict-origin-when-cross-origin\n"
           "  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()\n"
           "  Cross-Origin-Opener-Policy: same-origin-allow-popups\n"
           "  Strict-Transport-Security: max-age=31536000\n")


def write_headers(OUT):
    open(os.path.join(OUT, '_headers'), 'w', encoding='utf-8').write(HEADERS)
