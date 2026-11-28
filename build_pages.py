# -*- coding: utf-8 -*-
"""
Generate complete landing pages for:
1. /villa-moving-in-riyadh/
2. /pickup-furniture-moving-riyadh/
3. /ikea-furniture-moving-riyadh/
"""

import json
import os

def get_page_template(config):
    # JSON-LD Schema
    schema_graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "@id": f"https://jadmoves.com/{config['slug']}/#service",
                "name": config["service_name"],
                "serviceType": config["service_type"],
                "priceRange": config["price_range"],
                "provider": {
                    "@type": "MovingCompany",
                    "@id": "https://jadmoves.com/#organization",
                    "name": "شركة جاد موفز لنقل العفش بالرياض",
                    "url": "https://jadmoves.com",
                    "telephone": "+966541944158",
                    "priceRange": config["price_range"],
                    "address": {
                        "@type": "PostalAddress",
                        "streetAddress": "طريق الملك فهد",
                        "addressLocality": "الرياض",
                        "addressRegion": "منطقة الرياض",
                        "postalCode": "11564",
                        "addressCountry": "SA"
                    },
                    "aggregateRating": {
                        "@type": "AggregateRating",
                        "ratingValue": "4.9",
                        "reviewCount": "468",
                        "bestRating": "5",
                        "worstRating": "1"
                    },
                    "geo": {
                        "@type": "GeoCoordinates",
                        "latitude": 24.7136,
                        "longitude": 46.6753
                    },
                    "image": f"https://jadmoves.com{config['hero_image']}"
                },
                "areaServed": {
                    "@type": "City",
                    "name": "الرياض"
                },
                "description": config["meta_desc"]
            },
            {
                "@type": "BreadcrumbList",
                "@id": f"https://jadmoves.com/{config['slug']}/#breadcrumb",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": "الرئيسية",
                        "item": "https://jadmoves.com/"
                    },
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": "الخدمات",
                        "item": "https://jadmoves.com/services/"
                    },
                    {
                        "@type": "ListItem",
                        "position": 3,
                        "name": config["service_name"],
                        "item": f"https://jadmoves.com/{config['slug']}/"
                    }
                ]
            },
            {
                "@type": "FAQPage",
                "@id": f"https://jadmoves.com/{config['slug']}/#faq",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q["q"],
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": q["a"]
                        }
                    }
                    for q in config["faqs"]
                ]
            }
        ]
    }

    schema_json = json.dumps(schema_graph, ensure_ascii=False, indent=2)

    # Build TOC HTML
    toc_items = ""
    for idx, sec in enumerate(config["sections"], 1):
        toc_items += f'''                                <li><a href="#sec{idx}"
                                        class="flex items-center gap-2 hover:text-[#ff7d03] transition-colors"><span
                                            class="w-2 h-2 bg-[#ff7d03] rounded-full"></span>{idx}. {sec["nav_title"]}</a></li>\n'''

    # Additional standard TOC items
    toc_items += f'''                                <li><a href="#neighborhoods"
                                        class="flex items-center gap-2 hover:text-[#ff7d03] transition-colors"><span
                                            class="w-2 h-2 bg-[#065ac2] rounded-full"></span>تغطية خدماتنا في كافة أحياء الرياض</a></li>
                                <li><a href="#comparisons"
                                        class="flex items-center gap-2 hover:text-[#ff7d03] transition-colors"><span
                                            class="w-2 h-2 bg-[#065ac2] rounded-full"></span>جدول مقارنة جودة الخدمة والضمان</a></li>
                                <li><a href="#faq"
                                        class="flex items-center gap-2 hover:text-[#ff7d03] transition-colors"><span
                                            class="w-2 h-2 bg-[#065ac2] rounded-full"></span>الأسئلة الشائعة وإجاباتها</a></li>'''

    # Build Articles HTML
    articles_html = ""
    for idx, sec in enumerate(config["sections"], 1):
        feature_box = ""
        if "feature_title" in sec and "features" in sec:
            lis = "".join(f"<li>{f}</li>" for f in sec["features"])
            feature_box = f'''                            <div class="p-5 bg-blue-50 border-r-4 border-blue-900 rounded-xl my-6 shadow-sm">
                                <p class="font-bold text-blue-900 mb-2 text-lg">✨ {sec["feature_title"]}:</p>
                                <ul class="list-disc list-inside mr-4 space-y-1.5 text-gray-700">
                                    {lis}
                                </ul>
                            </div>'''

        table_box = ""
        if "table" in sec:
            t = sec["table"]
            rows = ""
            for r in t["rows"]:
                rows += f'''                                <tr class="hover:bg-gray-50 transition-colors">
                                    <td class="p-3.5 font-bold text-gray-800">{r[0]}</td>
                                    <td class="p-3.5 text-gray-700">{r[1]}</td>
                                    <td class="p-3.5 text-[#ff7d03] font-bold">{r[2]}</td>
                                    <td class="p-3.5 text-green-700 font-semibold">{r[3]}</td>
                                </tr>\n'''
            table_box = f'''                            <div class="overflow-x-auto my-6 bg-white rounded-xl border border-gray-200 shadow-sm">
                                <table class="w-full text-right border-collapse text-sm">
                                    <thead>
                                        <tr class="bg-gray-900 text-white">
                                            <th class="p-3.5">{t["headers"][0]}</th>
                                            <th class="p-3.5">{t["headers"][1]}</th>
                                            <th class="p-3.5">{t["headers"][2]}</th>
                                            <th class="p-3.5">{t["headers"][3]}</th>
                                        </tr>
                                    </thead>
                                    <tbody class="divide-y divide-gray-200">
                                        {rows}
                                    </tbody>
                                </table>
                            </div>'''

        articles_html += f'''                        <!-- Section {idx} -->
                        <div id="sec{idx}" class="mb-12 border-b border-gray-200 pb-10">
                            <h2 class="text-2xl md:text-3xl font-extrabold text-gray-900 mb-6 pb-2 border-r-4 border-[#ff7d03] pr-3">
                                {idx}. {sec["title"]}
                            </h2>
                            {sec["content"]}
                            {feature_box}
                            {table_box}
                        </div>\n\n'''

    # Build FAQs HTML
    faqs_html = ""
    for idx, q in enumerate(config["faqs"], 1):
        faqs_html += f'''                    <!-- Q{idx} -->
                    <div class="faq-item bg-gray-800 rounded-2xl border border-gray-700 overflow-hidden">
                        <button onclick="toggleFAQ(this)"
                            class="w-full p-6 text-right font-bold text-lg md:text-xl flex justify-between items-center hover:text-[#ff7d03] transition-colors">
                            <span>{idx}. {q["q"]}</span>
                            <div class="faq-icon w-8 h-8 rounded-full bg-gray-700 flex items-center justify-center flex-shrink-0 mr-3">
                                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24"
                                    fill="none" stroke="currentColor" stroke-width="2"
                                    class="text-[#ff7d03] transition-transform duration-300">
                                    <path d="m6 9 6 6 6-6" />
                                </svg>
                            </div>
                        </button>
                        <div class="faq-answer max-h-0 opacity-0 overflow-hidden transition-all duration-300 ease-in-out">
                            <div class="p-6 pt-0 border-t border-gray-700/50 text-gray-300 leading-relaxed">
                                {q["a"]}
                            </div>
                        </div>
                    </div>\n'''

    # Build Comparison rows
    comp_rows = ""
    for cr in config["comparison_rows"]:
        comp_rows += f'''                            <tr class="hover:bg-white transition-colors">
                                <td class="p-4 font-bold text-gray-900">{cr[0]}</td>
                                <td class="p-4 text-green-600 font-bold">{cr[1]}</td>
                                <td class="p-4 text-red-500 font-bold">{cr[2]}</td>
                            </tr>\n'''

    html = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>{config["title"]}</title>

    <meta name="description" content="{config["meta_desc"]}" />
    <meta name="keywords" content="{config["meta_keywords"]}" />
    <meta name="author" content="شركة جاد موفز" />
    <meta name="robots" content="index, follow, max-image-preview:large" />

    <link rel="canonical" href="https://jadmoves.com/{config["slug"]}/" />

    <!-- Geo Tags -->
    <meta name="geo.region" content="SA-RIY" />
    <meta name="geo.placename" content="Riyadh" />
    <meta name="geo.position" content="24.7136;46.6753" />
    <meta name="ICBM" content="24.7136, 46.6753" />

    <!-- Open Graph -->
    <meta property="og:type" content="article" />
    <meta property="og:title" content="{config["title"]}" />
    <meta property="og:description" content="{config["meta_desc"]}" />
    <meta property="og:url" content="https://jadmoves.com/{config["slug"]}/" />
    <meta property="og:site_name" content="شركة جاد موفز" />
    <meta property="og:image" content="https://jadmoves.com{config["hero_image"]}" />
    <meta property="og:locale" content="ar_SA" />

    <!-- Twitter Card -->
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{config["title"]}" />
    <meta name="twitter:description" content="{config["meta_desc"]}" />
    <meta name="twitter:image" content="https://jadmoves.com{config["hero_image"]}" />

    <!-- Favicons -->
    <link rel="icon" href="/favicon.ico" />
    <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
    <link rel="sitemap" type="application/xml" href="/sitemap.xml" />

    <!-- Structured Data (JSON-LD Graph) -->
    <script type="application/ld+json">
{schema_json}
    </script>

    <!-- Tailwind CSS CDN / Output -->
    <link rel="stylesheet" href="../dist/output.css">
    <link rel="stylesheet" href="../asstes/css/fonts.css">
    <link rel="stylesheet" href="../asstes/css/all.min.css">

    <style>
        * {{
            font-family: 'Tajawal', sans-serif;
        }}
        html {{
            scroll-behavior: smooth;
        }}
        .internal-link {{
            color: #ff7d03;
            font-weight: 700;
            text-decoration: underline;
            text-underline-offset: 3px;
            transition: color 0.2s ease;
        }}
        .internal-link:hover {{
            color: #065ac2;
        }}
    </style>
</head>

<body class="bg-gray-900 text-white font-sans">

    <!-- Navigation Bar -->
    <nav class="fixed w-full z-50 transition-all duration-300 bg-transparent" aria-label="القائمة الرئيسية">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex justify-between items-center h-20">
                <div class="flex items-center gap-2">
                    <a href="../" class="flex items-center gap-2">
                        <img src="../img/logo.webp" class="w-14 h-14 object-contain"
                            alt="شعار شركة جاد موفز افضل شركة نقل عفش بالرياض" width="56" height="56">
                        <span class="text-2xl font-bold text-white hover:text-[#f77416] transition-colors duration-300">
                            جاد موفز
                        </span>
                    </a>
                </div>

                <!-- Desktop Menu -->
                <div class="hidden md:flex items-center space-x-4 space-x-reverse">
                    <a href="../"
                        class="px-3 py-2 rounded-md text-sm font-medium text-gray-300 hover:text-white hover:bg-white/20 transition-all duration-300">الرئيسية</a>

                    <!-- Services Dropdown Desktop -->
                    <div class="relative group">
                        <button id="desktop-services-btn" type="button"
                            class="flex items-center gap-1 px-3 py-2 rounded-md text-sm font-medium text-gray-300 hover:text-white hover:bg-white/20 transition-all duration-300">
                            <span>خدماتنا</span>
                            <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24"
                                fill="none" stroke="currentColor" stroke-width="2"
                                class="transition-transform duration-300 group-hover:rotate-180">
                                <path d="m6 9 6 6 6-6" />
                            </svg>
                        </button>
                        <div id="desktop-services-dropdown"
                            class="absolute right-0 mt-2 w-72 bg-gray-900/95 backdrop-blur-lg rounded-xl border border-purple-500/30 shadow-xl opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all duration-300 transform origin-top-right scale-95 group-hover:scale-100 z-50">
                            <div id="desktop-services-list" class="py-2">
                                <a href="../services/"
                                    class="block px-4 py-2 text-sm text-gray-300 hover:text-white hover:bg-[#ff7d03]/30 transition-colors duration-200 flex items-center gap-2">
                                    <span class="text-amber-400 font-bold">✨</span>
                                    <span>جميع خدماتنا</span>
                                </a>
                                <div class="border-t border-gray-700 my-1"></div>
                                <a href="../transportation/"
                                    class="block px-4 py-2 text-sm text-gray-300 hover:text-white hover:bg-[#ff7d03]/30 transition-colors duration-200 flex items-center gap-2">
                                    <span>🚚</span>
                                    <span>دينا نقل عفش بالرياض</span>
                                </a>
                                <a href="../villa-moving-in-riyadh/"
                                    class="block px-4 py-2 text-sm text-gray-300 hover:text-white hover:bg-[#ff7d03]/30 transition-colors duration-200 flex items-center gap-2">
                                    <span>🏰</span>
                                    <span>نقل عفش فلل وقصور</span>
                                </a>
                                <a href="../pickup-furniture-moving-riyadh/"
                                    class="block px-4 py-2 text-sm text-gray-300 hover:text-white hover:bg-[#ff7d03]/30 transition-colors duration-200 flex items-center gap-2">
                                    <span>🛻</span>
                                    <span>دباب نقل عفش وأغراض</span>
                                </a>
                                <a href="../ikea-furniture-moving-riyadh/"
                                    class="block px-4 py-2 text-sm text-gray-300 hover:text-white hover:bg-[#ff7d03]/30 transition-colors duration-200 flex items-center gap-2">
                                    <span>🛋️</span>
                                    <span>نقل وتركيب أثاث إيكيا</span>
                                </a>
                                <a href="../packaging/"
                                    class="block px-4 py-2 text-sm text-gray-300 hover:text-white hover:bg-[#ff7d03]/30 transition-colors duration-200 flex items-center gap-2">
                                    <span>📦</span>
                                    <span>تغليف محترف للأثاث</span>
                                </a>
                                <a href="../furniture-assembly/"
                                    class="block px-4 py-2 text-sm text-gray-300 hover:text-white hover:bg-[#ff7d03]/30 transition-colors duration-200 flex items-center gap-2">
                                    <span>🔧</span>
                                    <span>فك وتركيب الأثاث</span>
                                </a>
                                <a href="../bedroom-moving/"
                                    class="block px-4 py-2 text-sm text-gray-300 hover:text-white hover:bg-[#ff7d03]/30 transition-colors duration-200 flex items-center gap-2">
                                    <span>🛏️</span>
                                    <span>نقل غرف النوم</span>
                                </a>
                                <a href="../office-moving-in-riyadh/"
                                    class="block px-4 py-2 text-sm text-gray-300 hover:text-white hover:bg-[#ff7d03]/30 transition-colors duration-200 flex items-center gap-2">
                                    <span>🏢</span>
                                    <span>نقل مكاتب وشركات</span>
                                </a>
                                <a href="../furniture-moving-outside-riyadh/"
                                    class="block px-4 py-2 text-sm text-gray-300 hover:text-white hover:bg-[#ff7d03]/30 transition-colors duration-200 flex items-center gap-2">
                                    <span>🛣️</span>
                                    <span>نقل عفش خارج الرياض</span>
                                </a>
                            </div>
                        </div>
                    </div>

                    <a href="../about/"
                        class="px-3 py-2 rounded-md text-sm font-medium text-gray-300 hover:text-white hover:bg-white/20 transition-all duration-300">من نحن</a>
                    <a href="../areas/"
                        class="px-3 py-2 rounded-md text-sm font-medium text-amber-400 hover:text-white hover:bg-white/20 transition-all duration-300 font-bold">أحياء الرياض</a>
                    <a href="../blog/"
                        class="px-3 py-2 rounded-md text-sm font-medium text-gray-300 hover:text-white hover:bg-white/20 transition-all duration-300">المدونة</a>
                    <a href="tel:0541944158"
                        class="px-4 py-2 rounded-full bg-[#065ac2] text-white text-sm font-bold hover:bg-[#f77416] transition-all duration-300 shadow-lg">
                        اتصل بنا
                    </a>
                </div>

                <!-- Mobile Menu Button -->
                <div class="md:hidden">
                    <button id="mobile-menu-btn" type="button"
                        class="p-2 rounded-md text-white hover:bg-white/10 focus:outline-none transition-colors duration-300"
                        aria-label="فتح القائمة">
                        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none"
                            stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"
                            class="block h-6 w-6">
                            <line x1="4" x2="20" y1="12" y2="12"></line>
                            <line x1="4" x2="20" y1="6" y2="6"></line>
                            <line x1="4" x2="20" y1="18" y2="18"></line>
                        </svg>
                    </button>
                </div>
            </div>
        </div>

        <!-- Mobile Menu -->
        <div id="mobile-menu"
            class="hidden md:hidden bg-gray-900/95 backdrop-blur-lg border-b border-purple-500/20 max-h-[85vh] overflow-y-auto">
            <div class="px-4 py-4 space-y-2">
                <a href="../"
                    class="block px-3 py-2 rounded-md text-sm font-medium text-gray-300 hover:text-white hover:bg-white/20 transition-all duration-300">الرئيسية</a>

                <div class="relative w-full">
                    <button id="mobile-services-btn" type="button"
                        class="w-full flex justify-between items-center px-3 py-2 rounded-md text-sm font-medium text-gray-300 hover:text-white hover:bg-white/20 transition-all duration-300">
                        <span>خدماتنا</span>
                        <svg id="mobile-services-icon" xmlns="http://www.w3.org/2000/svg" width="16" height="16"
                            viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
                            class="transition-transform duration-300">
                            <path d="m6 9 6 6 6-6" />
                        </svg>
                    </button>
                    <div id="mobile-services-dropdown"
                        class="hidden mt-1 mr-3 pr-2 border-r-2 border-[#ff7d03]/40 space-y-1">
                        <a href="../services/"
                            class="service-link-mobile block px-3 py-2 rounded-md text-xs font-medium text-gray-300 hover:text-white hover:bg-[#ff7d03]/30">✨ جميع خدماتنا</a>
                        <a href="../transportation/"
                            class="service-link-mobile block px-3 py-2 rounded-md text-xs font-medium text-gray-300 hover:text-white hover:bg-[#ff7d03]/30">🚚 دينا نقل عفش بالرياض</a>
                        <a href="../villa-moving-in-riyadh/"
                            class="service-link-mobile block px-3 py-2 rounded-md text-xs font-medium text-gray-300 hover:text-white hover:bg-[#ff7d03]/30">🏰 نقل عفش فلل وقصور</a>
                        <a href="../pickup-furniture-moving-riyadh/"
                            class="service-link-mobile block px-3 py-2 rounded-md text-xs font-medium text-gray-300 hover:text-white hover:bg-[#ff7d03]/30">🛻 دباب نقل عفش وأغراض</a>
                        <a href="../ikea-furniture-moving-riyadh/"
                            class="service-link-mobile block px-3 py-2 rounded-md text-xs font-medium text-gray-300 hover:text-white hover:bg-[#ff7d03]/30">🛋️ نقل وتركيب أثاث إيكيا</a>
                        <a href="../packaging/"
                            class="service-link-mobile block px-3 py-2 rounded-md text-xs font-medium text-gray-300 hover:text-white hover:bg-[#ff7d03]/30">📦 تغليف محترف للأثاث</a>
                        <a href="../furniture-assembly/"
                            class="service-link-mobile block px-3 py-2 rounded-md text-xs font-medium text-gray-300 hover:text-white hover:bg-[#ff7d03]/30">🔧 فك وتركيب الأثاث</a>
                        <a href="../bedroom-moving/"
                            class="service-link-mobile block px-3 py-2 rounded-md text-xs font-medium text-gray-300 hover:text-white hover:bg-[#ff7d03]/30">🛏️ نقل غرف النوم</a>
                    </div>
                </div>

                <a href="../about/"
                    class="block px-3 py-2 rounded-md text-sm font-medium text-gray-300 hover:text-white hover:bg-white/20 transition-all duration-300">من نحن</a>
                <a href="../areas/"
                    class="block px-3 py-2 rounded-md text-sm font-medium text-amber-400 hover:text-white hover:bg-white/20 transition-all duration-300 font-bold">أحياء الرياض</a>
                <a href="../blog/"
                    class="block px-3 py-2 rounded-md text-sm font-medium text-gray-300 hover:text-white hover:bg-white/20 transition-all duration-300">المدونة</a>
                <a href="tel:0541944158"
                    class="block px-3 py-2 rounded-md text-sm font-bold bg-[#065ac2] text-white text-center hover:bg-[#f77416] transition-all duration-300">اتصل بنا: 0541944158</a>
            </div>
        </div>
    </nav>

    <main class="min-h-screen">

        <!-- Hero Section -->
        <section class="relative pt-32 pb-16 md:pt-40 md:pb-20 overflow-hidden">
            <div class="absolute inset-0 z-0">
                <div class="absolute inset-0 bg-gray-900/85 z-10"></div>
                <div class="absolute inset-0 bg-[url('{config["hero_image"]}')] bg-cover bg-center opacity-30"></div>
                <div class="absolute top-10 right-10 w-72 h-72 bg-purple-500/20 rounded-full blur-3xl animate-pulse"></div>
                <div class="absolute bottom-10 left-10 w-80 h-80 bg-orange-500/20 rounded-full blur-3xl animate-pulse delay-700"></div>
            </div>
            <div class="relative z-10 container mx-auto px-4 md:px-8">
                <div class="text-center max-w-4xl mx-auto">
                    <span class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-white/10 backdrop-blur-sm border border-white/20 text-white text-sm font-medium mb-6">
                        <span class="text-amber-400">✨</span>
                        <span>{config["badge_text"]}</span>
                    </span>
                    <h1 class="text-3xl md:text-5xl lg:text-6xl font-extrabold mb-6 leading-tight text-[#ff7d03]">
                        {config["h1"]}
                    </h1>
                    <p class="text-lg md:text-xl text-gray-300 max-w-3xl mx-auto leading-relaxed">
                        {config["hero_p"]}
                    </p>
                    <div class="mt-8 flex flex-wrap justify-center gap-4">
                        <a href="tel:0541944158" class="bg-[#065ac2] hover:bg-[#f77416] text-white px-8 py-3.5 rounded-full font-bold text-lg shadow-xl transition duration-300 flex items-center gap-2">
                            <span>📞</span> اتصل لمعاينة فورية: 0541944158
                        </a>
                        <a href="https://wa.me/966541944158" target="_blank" class="bg-green-600 hover:bg-green-700 text-white px-8 py-3.5 rounded-full font-bold text-lg shadow-xl transition duration-300 flex items-center gap-2">
                            <span>💬</span> تواصل واتساب بخصم 30%
                        </a>
                    </div>
                </div>
            </div>
        </section>

        <!-- Main Content Section: Sidebar Right + Articles Left -->
        <section class="py-12 bg-white relative text-gray-800">
            <div class="container mx-auto px-4 md:px-8">
                <div class="flex flex-col lg:flex-row gap-10">

                    <!-- Sticky Sidebar -->
                    <aside class="lg:w-1/3">
                        <div class="sticky top-28 bg-gray-50 rounded-2xl shadow-lg p-6 border border-gray-200">
                            <h3 class="text-xl font-bold text-gray-800 border-r-4 border-[#ff7d03] pr-3 mb-5">فهرس المحتويات الشامل</h3>
                            <ul class="space-y-2.5 text-sm text-gray-700 font-medium">
{toc_items}
                            </ul>
                            <div class="mt-8 pt-6 border-t border-gray-200">
                                <div class="bg-gradient-to-r from-orange-50 to-purple-50 rounded-xl p-4 text-center">
                                    <p class="text-sm font-bold text-gray-800 mb-2">معاينة مجانية وعرض سعر فوري</p>
                                    <a href="tel:0541944158"
                                        class="inline-flex items-center justify-center gap-2 bg-[#ff7d03] text-white px-5 py-2.5 rounded-full text-sm font-bold hover:bg-[#065ac2] transition shadow-md w-full">📞
                                        اتصل الآن: 0541944158</a>
                                </div>
                            </div>
                        </div>
                    </aside>

                    <!-- Main Article Content -->
                    <article class="lg:w-2/3 prose prose-lg max-w-none text-gray-700 leading-relaxed">
{articles_html}
                    </article>

                </div>
            </div>
        </section>

        <!-- Neighborhoods Section -->
        <section id="neighborhoods" class="py-16 bg-gray-50 text-gray-800 border-t border-gray-200">
            <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <div class="text-center mb-12">
                    <span class="inline-block bg-[#065ac2]/10 text-[#065ac2] text-sm font-bold px-4 py-1.5 rounded-full mb-3">تغطية شاملة 100%</span>
                    <h2 class="text-3xl md:text-4xl font-extrabold text-gray-900 mb-4">{config["neighborhood_title"]}</h2>
                    <p class="text-gray-600 text-lg max-w-3xl mx-auto">تنتشر سياراتنا وفرقنا المدربة في كل ركن من أركان مدينة الرياض لنصلك أينما كنت بأقصى سرعة واحترافية.</p>
                </div>

                <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                    <div class="bg-white p-6 rounded-2xl shadow-md border border-gray-100 hover:shadow-xl transition-all duration-300">
                        <div class="w-12 h-12 bg-blue-100 text-[#065ac2] rounded-xl flex items-center justify-center font-bold text-xl mb-4">📍</div>
                        <h3 class="text-xl font-bold text-gray-900 mb-3">شمال الرياض</h3>
                        <p class="text-sm text-gray-600 mb-4 leading-relaxed">خدمات سريعة ونخبوية مع سيارات حديثة مجهزة.</p>
                        <ul class="space-y-1.5 text-xs text-gray-700 font-semibold border-t pt-3">
                            <li>• <a href="../areas/hayu-almalqa/" class="hover:text-[#ff7d03]">حي الملقا</a> • <a href="../areas/hayu-hittin/" class="hover:text-[#ff7d03]">حي حطين</a> • <a href="../areas/hayu-alyasmin/" class="hover:text-[#ff7d03]">حي الياسمين</a></li>
                            <li>• <a href="../areas/hayu-alnakheel/" class="hover:text-[#ff7d03]">حي النخيل</a> • <a href="../areas/hayu-alnarjis/" class="hover:text-[#ff7d03]">حي النرجس</a> • حي العارض</li>
                            <li>• حي الصحافة • حي العقيق • حي الغدير</li>
                        </ul>
                    </div>

                    <div class="bg-white p-6 rounded-2xl shadow-md border border-gray-100 hover:shadow-xl transition-all duration-300">
                        <div class="w-12 h-12 bg-orange-100 text-[#ff7d03] rounded-xl flex items-center justify-center font-bold text-xl mb-4">📍</div>
                        <h3 class="text-xl font-bold text-gray-900 mb-3">شرق الرياض</h3>
                        <p class="text-sm text-gray-600 mb-4 leading-relaxed">تغطية واسعة واستجابة خلال أقل من ساعة واحدة.</p>
                        <ul class="space-y-1.5 text-xs text-gray-700 font-semibold border-t pt-3">
                            <li>• <a href="../areas/hayu-alrawdah/" class="hover:text-[#ff7d03]">حي الروضة</a> • حي اليرموك • حي الحمراء</li>
                            <li>• حي المونسية • حي إشبيلية • حي القادسية</li>
                            <li>• حي الخليج • حي الرمال • حي النهضة</li>
                        </ul>
                    </div>

                    <div class="bg-white p-6 rounded-2xl shadow-md border border-gray-100 hover:shadow-xl transition-all duration-300">
                        <div class="w-12 h-12 bg-purple-100 text-purple-600 rounded-xl flex items-center justify-center font-bold text-xl mb-4">📍</div>
                        <h3 class="text-xl font-bold text-gray-900 mb-3">غرب الرياض</h3>
                        <p class="text-sm text-gray-600 mb-4 leading-relaxed">كفاءة عالية وأسعار منافسة تناسب الشقق والفلل.</p>
                        <ul class="space-y-1.5 text-xs text-gray-700 font-semibold border-t pt-3">
                            <li>• حي ظهرة لبن • حي السويدي • حي العريجاء</li>
                            <li>• حي طويق • حي البديعة • حي الدخل المحدود</li>
                            <li>• حي الخزامى • حي السفارات • حي المهدية</li>
                        </ul>
                    </div>

                    <div class="bg-white p-6 rounded-2xl shadow-md border border-gray-100 hover:shadow-xl transition-all duration-300">
                        <div class="w-12 h-12 bg-green-100 text-green-600 rounded-xl flex items-center justify-center font-bold text-xl mb-4">📍</div>
                        <h3 class="text-xl font-bold text-gray-900 mb-3">وسط وجنوب الرياض</h3>
                        <p class="text-sm text-gray-600 mb-4 leading-relaxed">عروض أسعار خاصة لنقل المكاتب والشقق والأغراض.</p>
                        <ul class="space-y-1.5 text-xs text-gray-700 font-semibold border-t pt-3">
                            <li>• <a href="../areas/hayu-alolaya/" class="hover:text-[#ff7d03]">حي العليا</a> • <a href="../areas/hayu-almalaz/" class="hover:text-[#ff7d03]">حي الملز</a> • حي السليمانية</li>
                            <li>• حي الشفا • حي العزيزية • حي البطحاء</li>
                            <li>• حي بدر • حي المصانع • حي المروة</li>
                        </ul>
                    </div>
                </div>
            </div>
        </section>

        <!-- Comparisons Section -->
        <section id="comparisons" class="py-16 bg-white text-gray-800 border-t border-gray-200">
            <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <div class="text-center mb-12">
                    <span class="inline-block bg-[#ff7d03]/10 text-[#ff7d03] text-sm font-bold px-4 py-1.5 rounded-full mb-3">مقارنة الخدمات</span>
                    <h2 class="text-3xl md:text-4xl font-extrabold text-gray-900 mb-4">{config["comp_title"]}</h2>
                    <p class="text-gray-600 text-lg max-w-3xl mx-auto">تعرف على الفارق الجوهري بين خدمات جاد موفز الاحترافية وبين النقل العشوائي غير المضمون.</p>
                </div>

                <div class="bg-gray-50 rounded-2xl p-6 shadow-md border border-gray-200 overflow-x-auto">
                    <h3 class="text-2xl font-bold text-gray-900 mb-6 flex items-center gap-2">
                        <span class="text-[#ff7d03]">⚖️</span> مقارنة بين {config["service_name"]} مع جاد موفز والنقل التقليدي
                    </h3>
                    <table class="w-full text-right border-collapse min-w-[600px]">
                        <thead>
                            <tr class="bg-gray-800 text-white">
                                <th class="p-4 rounded-tr-xl">وجه المقارنة</th>
                                <th class="p-4 bg-[#065ac2]">خدمات جاد موفز الاحترافية</th>
                                <th class="p-4 rounded-tl-xl bg-gray-600">النقل العشوائي التقليدي</th>
                            </tr>
                        </thead>
                        <tbody class="divide-y divide-gray-200 text-sm">
{comp_rows}
                        </tbody>
                    </table>
                </div>
            </div>
        </section>

        <!-- FAQ Section -->
        <section id="faq" class="py-20 bg-gray-900 text-white relative overflow-hidden">
            <div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
                <div class="text-center mb-16">
                    <span class="inline-block bg-[#ff7d03]/20 text-[#ff7d03] text-sm font-bold px-4 py-1.5 rounded-full mb-3">الأسئلة الشائعة</span>
                    <h2 class="text-3xl md:text-5xl font-black mb-4">الأسئلة الشائعة حول {config["service_name"]}</h2>
                    <p class="text-gray-400 max-w-2xl mx-auto">إجابات وافية وشاملة على كافة الاستفسارات التي تهم عملاءنا الكرام.</p>
                </div>

                <div class="space-y-4">
{faqs_html}
                </div>
            </div>
        </section>

        <!-- Reviews Widget -->
        <div id="jadmoves-reviews-container" data-service="{config["service_name"]}" data-district="جميع أحياء الرياض"></div>
        <script src="../js/reviews.js" defer></script>

        <!-- Footer -->
        <footer class="bg-gradient-to-br from-gray-900 via-gray-800 to-gray-900 text-white relative overflow-hidden border-t border-white/10">
            <div class="absolute inset-0 bg-grid-white/[0.02] bg-[size:30px_30px]"></div>
            <div class="max-w-7xl mx-auto py-16 px-4 sm:px-6 lg:py-20 lg:px-8 relative z-10">
                <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 mb-12">
                    <div class="space-y-4">
                        <div class="flex items-center gap-2 mb-4">
                            <a href="../" class="flex items-center gap-2">
                                <img src="../img/logo.webp" class="w-14 h-14 object-contain" alt="شعار شركة جاد موفز" loading="lazy">
                                <span class="text-2xl font-bold text-[#ff7d03]">جاد موفز</span>
                            </a>
                        </div>
                        <p class="text-gray-400 text-sm leading-relaxed">شركة جاد موفز متخصصة في {config["service_name"]} وكافة أعمال نقل وتغليف الأثاث بالرياض بخبرة تمتد لسنوات وضمان شامل على سلامة المنقولات.</p>
                    </div>

                    <div class="space-y-4">
                        <h3 class="text-lg font-semibold text-white mb-4 border-r-2 border-[#ff7d03] pr-2">خدمات النقل المتخصصة</h3>
                        <ul class="space-y-2.5 text-sm text-gray-400">
                            <li><a href="../villa-moving-in-riyadh/" class="hover:text-[#ff7d03]">🏰 نقل عفش فلل وقصور بالرياض</a></li>
                            <li><a href="../pickup-furniture-moving-riyadh/" class="hover:text-[#ff7d03]">🛻 دباب نقل عفش وأغراض بالرياض</a></li>
                            <li><a href="../ikea-furniture-moving-riyadh/" class="hover:text-[#ff7d03]">🛋️ نقل وتركيب أثاث إيكيا وميداس</a></li>
                            <li><a href="../bedroom-moving/" class="hover:text-[#ff7d03]">🛏️ نقل غرف النوم بالفك والتركيب</a></li>
                            <li><a href="../transportation/" class="hover:text-[#ff7d03]">🚚 دينا نقل عفش بالرياض</a></li>
                        </ul>
                    </div>

                    <div class="space-y-4">
                        <h3 class="text-lg font-semibold text-white mb-4 border-r-2 border-[#ff7d03] pr-2">روابط سريعة</h3>
                        <ul class="space-y-2.5 text-sm text-gray-400">
                            <li><a href="../about/" class="hover:text-[#ff7d03]">من نحن</a></li>
                            <li><a href="../services/" class="hover:text-[#ff7d03]">دليل الخدمات الشامل</a></li>
                            <li><a href="../areas/" class="hover:text-[#ff7d03]">مناطق وتغطية الأحياء</a></li>
                            <li><a href="../blog/" class="hover:text-[#ff7d03]">مدونة نقل الأثاث</a></li>
                        </ul>
                    </div>

                    <div class="space-y-4">
                        <h3 class="text-lg font-semibold text-white mb-4 border-r-2 border-[#ff7d03] pr-2">تواصل معنا 24 ساعة</h3>
                        <ul class="space-y-3 text-sm text-gray-400">
                            <li>الهاتف المباشر: <a href="tel:0541944158" class="text-white hover:text-[#ff7d03] font-bold">0541944158</a></li>
                            <li>الواتساب: <a href="https://wa.me/966541944158" target="_blank" class="text-white hover:text-[#ff7d03] font-bold">0541944158</a></li>
                            <li>طريق الملك فهد، الرياض - المملكة العربية السعودية</li>
                            <li class="text-amber-400 text-xs">خدمة مستمرة 24 ساعة في جميع أيام الأسبوع والعطلات</li>
                        </ul>
                    </div>
                </div>

                <div class="border-t border-white/10 pt-8 text-center md:text-right flex flex-col md:flex-row justify-between items-center gap-4 text-sm text-gray-500">
                    <p>© 2026 شركة جاد موفز لنقل العفش والأثاث بالرياض. جميع الحقوق محفوظة.</p>
                    <div class="flex gap-6">
                        <a href="/privacy-policy/" class="hover:text-[#ff7d03] text-gray-500 transition-colors">سياسة الخصوصية</a>
                        <a href="/terms-and-conditions/" class="hover:text-[#ff7d03] text-gray-500 transition-colors">الشروط والأحكام</a>
                        <a href="../sitemap.xml" class="hover:text-[#ff7d03]">خريطة الموقع (Sitemap)</a>
                    </div>
                </div>
            </div>
        </footer>

    </main>

    <!-- Floating Action Buttons -->
    <div class="fixed bottom-4 left-4 flex flex-col space-y-4 z-50">
        <a href="tel:0541944158" class="bg-blue-600 text-white p-3.5 rounded-full shadow-2xl hover:bg-blue-700 transition transform hover:scale-110" aria-label="اتصل بنا">
            <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" class="h-6 w-6">
                <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z" />
            </svg>
        </a>
        <a href="https://wa.me/966541944158" target="_blank" class="bg-green-500 text-white p-3.5 rounded-full shadow-2xl hover:bg-green-600 transition transform hover:scale-110" aria-label="واتساب">
            <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" class="h-6 w-6">
                <path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z" />
            </svg>
        </a>
    </div>

    <script>
        (function () {{
            'use strict';
            function initNavbar() {{
                const menuBtn = document.getElementById('mobile-menu-btn');
                const mobileMenu = document.getElementById('mobile-menu');
                const servicesBtn = document.getElementById('mobile-services-btn');
                const servicesDropdown = document.getElementById('mobile-services-dropdown');
                const servicesIcon = document.getElementById('mobile-services-icon');

                if (menuBtn && mobileMenu) {{
                    menuBtn.addEventListener('click', function (e) {{
                        e.stopPropagation();
                        mobileMenu.classList.toggle('hidden');
                    }});
                }}

                if (servicesBtn && servicesDropdown) {{
                    servicesBtn.addEventListener('click', function (e) {{
                        e.preventDefault();
                        e.stopPropagation();
                        const isHidden = servicesDropdown.classList.contains('hidden');
                        if (isHidden) {{
                            servicesDropdown.classList.remove('hidden');
                            if (servicesIcon) servicesIcon.classList.add('rotate-180');
                        }} else {{
                            servicesDropdown.classList.add('hidden');
                            if (servicesIcon) servicesIcon.classList.remove('rotate-180');
                        }}
                    }});
                }}

                document.addEventListener('click', function (e) {{
                    if (mobileMenu && !mobileMenu.classList.contains('hidden')) {{
                        if (!mobileMenu.contains(e.target) && (!menuBtn || !menuBtn.contains(e.target))) {{
                            mobileMenu.classList.add('hidden');
                        }}
                    }}
                }});

                window.addEventListener('scroll', function () {{
                    const nav = document.querySelector('nav');
                    if (nav) {{
                        if (window.scrollY > 50) {{
                            nav.classList.add('bg-gray-900/95', 'backdrop-blur-lg', 'shadow-lg');
                            nav.classList.remove('bg-transparent');
                        }} else {{
                            nav.classList.remove('bg-gray-900/95', 'backdrop-blur-lg', 'shadow-lg');
                            nav.classList.add('bg-transparent');
                        }}
                    }}
                }});
            }}

            if (document.readyState === 'loading') {{
                document.addEventListener('DOMContentLoaded', initNavbar);
            }} else {{
                initNavbar();
            }}

            window.toggleFAQ = function (button) {{
                const item = button.closest('.faq-item');
                const answer = item.querySelector('.faq-answer');
                const icon = button.querySelector('.faq-icon svg');
                const isOpen = answer.style.maxHeight && answer.style.maxHeight !== '0px';

                document.querySelectorAll('.faq-item').forEach(otherItem => {{
                    if (otherItem !== item) {{
                        const otherAnswer = otherItem.querySelector('.faq-answer');
                        const otherIcon = otherItem.querySelector('.faq-icon svg');
                        if (otherAnswer) otherAnswer.style.maxHeight = '0';
                        if (otherAnswer) otherAnswer.style.opacity = '0';
                        if (otherIcon) otherIcon.style.transform = 'rotate(0deg)';
                    }}
                }});

                if (!isOpen) {{
                    answer.style.maxHeight = answer.scrollHeight + 'px';
                    answer.style.opacity = '1';
                    if (icon) icon.style.transform = 'rotate(180deg)';
                }} else {{
                    answer.style.maxHeight = '0';
                    answer.style.opacity = '0';
                    if (icon) icon.style.transform = 'rotate(0deg)';
                }}
            }};
        }})();
    </script>
</body>

</html>'''
    return html

print("Template builder loaded successfully")
