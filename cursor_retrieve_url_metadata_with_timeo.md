# Retrieve URL metadata with timeout

_Exported on 10/08/2025 at 13:07:48 GMT-6 from Cursor (1.4.3)_

---

**User**

Extract metadata using mcp_server tool:
result = url_metadata("@https://stackblogger.com ", timeout=15.0)

---

**Cursor**

Fetching metadata for the requested URL.

Here’s the extracted metadata.

```python
result = {
  "ok": True,
  "url": "https://stackblogger.com",
  "title": "StackBlogger - A blog by programmer for programmers",
  "description": "StackBlogger provide programming Tutorials, Tips, Tricks and HowTo Guides.",
  "canonical": "https://stackblogger.com/",
  "robots": "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1",
  "og": {
    "og:locale": "en_US",
    "og:type": "website",
    "og:title": "StackBlogger",
    "og:description": "StackBlogger is a blog built to provide programming tips and tricks to developers. The goal of the author is to provide easy and standard solutions to questions asked around the world",
    "og:url": "https://stackblogger.com/",
    "og:site_name": "StackBlogger",
    "og:image": "https://stackblogger.com/wp-content/uploads/2021/10/Untitled-7-1.png",
    "og:image:width": "512",
    "og:image:height": "512",
    "og:image:type": "image/png"
  },
  "twitter": {
    "twitter:card": "summary_large_image",
    "twitter:site": "@stack_blogger"
  },
  "hreflang": []
}
```

Source: [https://stackblogger.com](https://stackblogger.com)
