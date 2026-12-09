/* ==========================================================================
   ملف خدمات شركة جاد موفز الموحد (Nav Services Data & Handler)
   ==========================================================================
   لإضافة خدمة جديدة تظهر في جميع صفحات الموقع وفي دروب دون الخدمات:
   قم بفتح هذا الملف وأضف كائن جديد داخل مصفوفة SERVICES_LIST بالشكل التالي:

   {
       title: "اسم الخدمة الجديدة",
       url: "/اسم-المجلد-أو-الرابط/",
       mobileEmoji: "📦", // إيموجي اختياري للجوال
       iconSvg: `<svg ...></svg>` // آيقونة اختيارية لسطح المكتب
   }
   ========================================================================== */

window.SERVICES_LIST = [
    {
        title: "جميع خدماتنا",
        url: "/services/",
        badge: "✨",
        dividerAfter: true
    },
    {
        title: "أفضل شركة نقل عفش بالرياض",
        url: "/best-furniture-moving-company-riyadh/",
        mobileEmoji: "⭐",
        badge: "الأكثر طلباً",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>`
    },
    {
        title: "نقل عفش في الرياض",
        url: "/transportation/",
        mobileEmoji: "🚚",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/></svg>`
    },
    {
        title: "تغليف محترف للأثاث",
        url: "/packaging/",
        mobileEmoji: "📦",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M11 21.73a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73z"/><path d="M12 22V12"/><path d="m3.3 7 7.703 4.734a2 2 0 0 0 1.994 0L20.7 7"/><path d="m7.5 4.27 9 5.15"/></svg>`
    },
    {
        title: "فك وتركيب الأثاث",
        url: "/furniture-assembly/",
        mobileEmoji: "🔧",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M15.707 21.293a1 1 0 0 1-1.414 0l-1.586-1.586a1 1 0 0 1 0-1.414l5.586-5.586a1 1 0 0 1 1.414 0l1.586 1.586a1 1 0 0 1 0 1.414z"/><path d="m18 13-1.375-6.874a1 1 0 0 0-.746-.776L3.235 2.028a1 1 0 0 0-1.207 1.207L5.35 15.879a1 1 0 0 0 .776.746L13 18"/><path d="m2.3 2.3 7.286 7.286"/><circle cx="11" cy="11" r="2"/></svg>`
    },
    {
        title: "خدمات اضافية",
        url: "/additional-services/",
        mobileEmoji: "⚡",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>`
    },
    {
        title: "نقل أثاث الفنادق والشقق المفروشة",
        url: "/hotel-furniture-moving-riyadh/",
        mobileEmoji: "🏨",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2Z"/><path d="m9 16 .348-.24c1.465-1.013 3.84-1.013 5.304 0L15 16"/><path d="M8 7h.01"/><path d="M16 7h.01"/><path d="M12 7h.01"/><path d="M12 11h.01"/><path d="M16 11h.01"/><path d="M8 11h.01"/></svg>`
    },
    {
        title: "نقل غرف نوم الأطفال",
        url: "/kids-room-moving-riyadh/",
        mobileEmoji: "🧸",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 4v16"/><path d="M2 8h18a2 2 0 0 1 2 2v10"/><path d="M2 17h20"/><path d="M6 8v9"/></svg>`
    },
    {
        title: "نقل المكاتب بالرياض",
        url: "/office-moving-in-riyadh/",
        mobileEmoji: "⚡",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>`
    },
    {
        title: "نقل وتركيب المطابخ بالرياض",
        url: "/kitchen-moving-in-riyadh/",
        mobileEmoji: "🍳",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"/><path d="M7 2v20"/><path d="M21 15V2v0a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3Zm0 0v7"/></svg>`
    },
    {
        title: "نقل غرف النوم بالرياض",
        url: "/bedroom-moving/",
        mobileEmoji: "🛏️",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 4v16"/><path d="M2 8h18a2 2 0 0 1 2 2v10"/><path d="M2 17h20"/><path d="M6 8v9"/></svg>`
    },
    {
        title: "نقل الأجهزة بالرياض",
        url: "/electronics-moving-in-riyadh/",
        mobileEmoji: "📺",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect width="20" height="14" x="2" y="3" rx="2"/><line x1="8" x2="16" y1="21" y2="21"/><line x1="12" x2="12" y1="17" y2="21"/></svg>`
    },
    {
        title: "نقل عفش فلل وقصور",
        url: "/villa-moving-in-riyadh/",
        mobileEmoji: "🏰",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 21h18"/><path d="M5 21V7l7-4 7 4v14"/><path d="M9 21v-6a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v6"/></svg>`
    },
    {
        title: "دباب نقل عفش وأغراض",
        url: "/pickup-furniture-moving-riyadh/",
        mobileEmoji: "🛻",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/></svg>`
    },
    {
        title: "نقل وتركيب أثاث إيكيا",
        url: "/ikea-furniture-moving-riyadh/",
        mobileEmoji: "🛋️",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M15.707 21.293a1 1 0 0 1-1.414 0l-1.586-1.586a1 1 0 0 1 0-1.414l5.586-5.586a1 1 0 0 1 1.414 0l1.586 1.586a1 1 0 0 1 0 1.414z"/><path d="m2.3 2.3 7.286 7.286"/><circle cx="11" cy="11" r="2"/></svg>`
    },
    {
        title: "دليل نقل العفش بين المدن",
        url: "/cities/",
        mobileEmoji: "🗺️",
        badge: "أهم 5 مدن",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>`
    },
    {
        title: "نقل عفش خارج الرياض",
        url: "/furniture-moving-outside-riyadh/",
        mobileEmoji: "🛣️",
        iconSvg: `<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect width="20" height="14" x="2" y="3" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/></svg>`
    }
];

// دالة لتكييف مسارات الرابط حسب البيئة (موقع ويب أم فتح ملفات محلية)
function getPathPrefix() {
    const scriptTag = document.querySelector('script[src*="nav-services.js"]');
    if (scriptTag) {
        const src = scriptTag.getAttribute('src');
        if (src.startsWith('../../')) return '../../';
        if (src.startsWith('../')) return '../';
        if (src.startsWith('./') || src.startsWith('js/')) return './';
    }
    if (window.location.protocol === 'file:') {
        const pathSegments = window.location.pathname.replace(/\\/g, '/').split('/').filter(Boolean);
        const rootIndex = pathSegments.findLastIndex(seg => seg.toLowerCase() === 'jadmove');
        if (rootIndex !== -1) {
            const depth = pathSegments.length - 1 - rootIndex;
            return depth > 1 ? '../'.repeat(depth - 1) : './';
        }
    }
    return '';
}

function resolveServiceUrl(url) {
    if (!url) return './';
    const prefix = getPathPrefix();
    if (!prefix) return url;
    if (url === '/' || url === '/index.html') return prefix;
    if (url.startsWith('/')) return prefix + url.substring(1);
    return url;
}

function initNavbarServices() {
    const desktopContainer = document.getElementById('desktop-services-list');
    const mobileContainer = document.getElementById('mobile-services-dropdown');

    if (!window.SERVICES_LIST || !Array.isArray(window.SERVICES_LIST)) return;

    // 1. بناء قائمة سطح المكتب (Desktop)
    if (desktopContainer) {
        let desktopHtml = '';
        window.SERVICES_LIST.forEach(item => {
            const resolvedUrl = resolveServiceUrl(item.url);
            const iconContent = item.badge ? `<span class="text-amber-400 font-bold">${item.badge}</span>` : (item.iconSvg || '');
            desktopHtml += `
                <a href="${resolvedUrl}" class="block px-4 py-2 text-sm text-gray-300 hover:text-white hover:bg-[#ff7d03]/30 transition-colors duration-200 flex items-center gap-2">
                    ${iconContent}
                    <span>${item.title}</span>
                </a>
            `;
            if (item.dividerAfter) {
                desktopHtml += `<div class="border-t border-gray-700 my-1"></div>`;
            }
        });
        desktopContainer.innerHTML = desktopHtml;
    }

    // 2. بناء قائمة الجوال (Mobile)
    if (mobileContainer) {
        let mobileHtml = '';
        window.SERVICES_LIST.forEach(item => {
            const resolvedUrl = resolveServiceUrl(item.url);
            const prefix = item.badge ? `${item.badge} ` : (item.mobileEmoji ? `${item.mobileEmoji} ` : '');
            mobileHtml += `
                <a href="${resolvedUrl}" class="service-link-mobile block px-4 py-2 rounded-md text-sm text-gray-300 hover:text-white hover:bg-[#ff7d03]/30">
                    ${prefix}${item.title}
                </a>
            `;
        });
        mobileContainer.innerHTML = mobileHtml;
    }

    // 3. أحداث التفاعل للجوال (Mobile Navigation Toggles)
    const menuBtn = document.getElementById('mobile-menu-btn');
    const mobileMenu = document.getElementById('mobile-menu');
    const servicesBtn = document.getElementById('mobile-services-btn');
    const servicesDropdown = document.getElementById('mobile-services-dropdown');
    const servicesIcon = document.getElementById('mobile-services-icon');

    if (menuBtn && mobileMenu && !menuBtn.dataset.listenerAttached) {
        menuBtn.dataset.listenerAttached = "true";
        menuBtn.addEventListener('click', function(e) {
            e.stopPropagation();
            mobileMenu.classList.toggle('hidden');
        });
    }

    if (servicesBtn && servicesDropdown && !servicesBtn.dataset.listenerAttached) {
        servicesBtn.dataset.listenerAttached = "true";
        servicesBtn.addEventListener('click', function(e) {
            e.preventDefault();
            e.stopPropagation();
            const isHidden = servicesDropdown.classList.contains('hidden');
            if (isHidden) {
                servicesDropdown.classList.remove('hidden');
                if (servicesIcon) servicesIcon.classList.add('rotate-180');
            } else {
                servicesDropdown.classList.add('hidden');
                if (servicesIcon) servicesIcon.classList.remove('rotate-180');
            }
        });
    }

    // إغلاق قائمة الجوال عند اختيار أي رابط داخلها
    const mobileLinks = document.querySelectorAll('#mobile-menu a');
    mobileLinks.forEach(link => {
        link.addEventListener('click', function() {
            if (mobileMenu && !mobileMenu.classList.contains('hidden')) {
                mobileMenu.classList.add('hidden');
            }
        });
    });

    // إغلاق القائمة عند الضغط بالخارج
    if (!document.datasetNavClickAttached) {
        document.datasetNavClickAttached = true;
        document.addEventListener('click', function(event) {
            if (mobileMenu && !mobileMenu.classList.contains('hidden')) {
                if (!mobileMenu.contains(event.target) && !menuBtn.contains(event.target)) {
                    mobileMenu.classList.add('hidden');
                    if (servicesDropdown && !servicesDropdown.classList.contains('hidden')) {
                        servicesDropdown.classList.add('hidden');
                        if (servicesIcon) servicesIcon.classList.remove('rotate-180');
                    }
                }
            }
        });
    }

    // إضافة تأثير التمرير للـ nav
    window.addEventListener('scroll', function() {
        const nav = document.querySelector('nav');
        if (nav) {
            if (window.scrollY > 50) {
                nav.classList.add('bg-gray-900/95', 'backdrop-blur-lg', 'shadow-lg');
                nav.classList.remove('bg-transparent');
            } else {
                nav.classList.remove('bg-gray-900/95', 'backdrop-blur-lg', 'shadow-lg');
                nav.classList.add('bg-transparent');
            }
        }
    });
}

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initNavbarServices);
} else {
    initNavbarServices();
}
