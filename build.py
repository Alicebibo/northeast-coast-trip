# 把 artifact 原始檔包上 <head>＋og 標籤，產生 GitHub Pages 用的 index.html
import pathlib
here = pathlib.Path(__file__).parent
src = (here.parent / "東北角一日遊行程.html").read_text(encoding="utf-8")
V = 2  # 換縮圖時加一
URL = "https://alicebibo.github.io/northeast-coast-trip/"
head = f'''<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="過年北部一日遊兩個方案：開車走東北角吃深澳海鮮、喝海景咖啡；或搭捷運纜車上貓空喝茶看夜景。">
<meta property="og:type" content="website">
<meta property="og:title" content="過年北部一日遊｜東北角海鮮 or 貓空茶山">
<meta property="og:description" content="方案 A 開車去東北角吃小卷、看海喝咖啡；方案 B 逛動物園看熊貓，再搭纜車上貓空吃茶餐配夜景。">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}cover.jpg?v={V}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<style>:root{{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}[hidden]{{display:none!important}}img{{max-width:100%}}</style>
'''
title_end = src.index("</title>") + len("</title>")
html = head + src[:title_end] + src[title_end:].replace("<style>", "</head>\n<style>", 0)
# head 收在第一個 <style> 之前的 link 之後：簡單做法是在 <main 前不動，直接把 body 開頭放在 </style> 後
first_style_close = html.index("</style>", html.index("<title>")) + len("</style>")
html = html[:first_style_close] + "\n</head>\n<body>" + html[first_style_close:] + "\n</body>\n</html>\n"
(here / "index.html").write_text(html, encoding="utf-8")
print("index.html", len(html))
