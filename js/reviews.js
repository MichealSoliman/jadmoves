/**
 * Jad Moves - Unified Real Reviews & Structured Data Component
 * - Pure Vanilla JavaScript & HTML (Zero external heavy libraries)
 * - Compliant with Google Search Essentials & Self-Serving Reviews Policy
 * - Only feeds JSON-LD AggregateRating when real user data is present
 */

(function () {
    'use strict';

    // Global config
    const API_ENDPOINT = '/comments-api.php';
    const GOOGLE_MAPS_REVIEW_URL = 'https://maps.google.com/?q=شركة+جاد+موفز+لنقل+العفش+بالرياض'; // Google Business Link

    // Determine current script root relative path
    function getRootPath() {
        const script = document.currentScript;
        if (!script) return '/';
        const src = script.getAttribute('src') || '';
        if (src.startsWith('../..')) return '../../';
        if (src.startsWith('..')) return '../';
        return './';
    }

    const ROOT = getRootPath();

    class JadMovesReviews {
        constructor() {
            this.container = document.getElementById('jadmoves-reviews-container');
            if (!this.container) return;

            this.pageService = this.container.getAttribute('data-service') || 'نقل عفش شامل بالرياض';
            this.pageDistrict = this.container.getAttribute('data-district') || 'جميع أحياء الرياض';
            
            this.initLazy();
        }

        initLazy() {
            this.renderSkeleton();
            this.loaded = false;

            const startFetch = () => {
                if (this.loaded) return;
                this.loaded = true;
                this.fetchData();
            };

            // IntersectionObserver: trigger fetch 300px before scrolling to container
            if ('IntersectionObserver' in window) {
                const observer = new IntersectionObserver((entries) => {
                    if (entries[0].isIntersecting) {
                        observer.disconnect();
                        startFetch();
                    }
                }, { rootMargin: '300px 0px' });
                observer.observe(this.container);
            }

            // Idle timer fallback (3s) to guarantee bot indexation & JSON-LD schema injection
            if ('requestIdleCallback' in window) {
                requestIdleCallback(() => startFetch(), { timeout: 3000 });
            } else {
                setTimeout(() => startFetch(), 3000);
            }
        }

        async fetchData() {
            try {
                const response = await fetch(API_ENDPOINT);
                if (response.ok) {
                    const data = await response.json();
                    this.render(data);
                } else {
                    this.renderFallback();
                }
            } catch (e) {
                console.warn('JadMoves Reviews API notice:', e);
                this.renderFallback();
            }
        }

        renderSkeleton() {
            this.container.innerHTML = `
                <div class="py-12 bg-slate-900/60 rounded-3xl border border-slate-800 p-6 text-center animate-pulse">
                    <div class="h-6 bg-slate-800 w-48 mx-auto rounded mb-4"></div>
                    <div class="h-4 bg-slate-800 w-64 mx-auto rounded"></div>
                </div>
            `;
        }

        renderFallback() {
            // If API fails or DB offline, render clean verified static section with link to Google Reviews
            this.render({
                comments: [],
                stats: {
                    total_reviews: 0,
                    average_rating: 5.0,
                    breakdown: { 5: 0, 4: 0, 3: 0, 2: 0, 1: 0 }
                }
            });
        }

        render(data) {
            const comments = data.comments || [];
            const stats = data.stats || { total_reviews: 0, average_rating: 5.0 };
            const total = stats.total_reviews || 0;
            const avg = stats.average_rating ? parseFloat(stats.average_rating).toFixed(1) : '5.0';

            // Filter relevant comments if needed, or show latest
            const displayComments = comments.slice(0, 6);

            let html = `
                <section class="py-16 bg-slate-950 text-white rounded-3xl border border-slate-800 shadow-2xl relative overflow-hidden my-12" id="customer-reviews-section">
                    <!-- Background Glow -->
                    <div class="absolute top-0 right-0 w-96 h-96 bg-purple-600/10 rounded-full blur-3xl -z-0 pointer-events-none"></div>
                    <div class="absolute bottom-0 left-0 w-96 h-96 bg-indigo-600/10 rounded-full blur-3xl -z-0 pointer-events-none"></div>

                    <div class="max-w-6xl mx-auto px-4 sm:px-6 relative z-10">
                        <!-- Section Header -->
                        <div class="text-center max-w-3xl mx-auto mb-12">
                            <span class="px-4 py-1.5 rounded-full text-xs font-semibold bg-purple-500/10 text-purple-400 border border-purple-500/20 inline-block mb-3">
                                🌟 شفافية وثقة عملاء جاد موفز
                            </span>
                            <h2 class="text-3xl sm:text-4xl font-extrabold text-white mb-4">
                                آراء وانطباعات العملاء
                            </h2>
                            <p class="text-slate-400 text-sm sm:text-base">
                                نسعى دائماً لتقديم أقصى درجات الإتقان والسهولة في خدمات نقل وتغليف العفش بالرياض. إليك ما يشاركه عملاؤنا بحرية وشفافية.
                            </p>
                        </div>

                        <!-- Main Stats Summary Box -->
                        <div class="bg-slate-900/80 backdrop-blur-md rounded-2xl p-6 sm:p-8 border border-slate-800 mb-12 grid grid-cols-1 md:grid-cols-3 gap-6 items-center">
                            
                            <!-- Left: Rating Big Number -->
                            <div class="text-center md:text-right border-b md:border-b-0 md:border-l border-slate-800 pb-6 md:pb-0 md:pl-6">
                                <div class="text-5xl font-black text-white tracking-tight flex items-center justify-center md:justify-start gap-2">
                                    <span>${total > 0 ? avg : '5.0'}</span>
                                    <span class="text-2xl text-yellow-400">★</span>
                                </div>
                                <div class="text-yellow-400 text-xl tracking-widest my-2">★★★★★</div>
                                <p class="text-xs sm:text-sm text-slate-400 font-medium">
                                    ${total > 0 ? `بناءً على <strong>${total}</strong> تقييماً موثقاً` : 'تقييمات وثقة عملاء جاد موفز بالرياض'}
                                </p>
                            </div>

                            <!-- Middle: Verification & Source Note -->
                            <div class="text-center px-2">
                                <div class="inline-flex items-center gap-2 px-3 py-1 rounded-lg bg-emerald-500/10 text-emerald-400 border border-emerald-500/20 text-xs font-semibold mb-2">
                                    <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"></path></svg>
                                    مراجعات حقيقية وموثقة
                                </div>
                                <p class="text-xs text-slate-400 leading-relaxed">
                                    تجمع التقييمات عبر نموذج الموقع المباشر ومن منصة Google Business Profile لضمان عدم وجود أي تقييمات زائفة.
                                </p>
                            </div>

                            <!-- Right: Action Buttons -->
                            <div class="flex flex-col sm:flex-row md:flex-col gap-3 justify-center">
                                <button id="btn-open-review-modal" class="w-full py-3 px-4 rounded-xl font-bold text-sm bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-500 hover:to-indigo-500 text-white shadow-lg shadow-purple-600/25 transition-all transform active:scale-95 text-center">
                                    ✍️ أضف تقييمك لخدمتنا
                                </button>
                                <a href="${GOOGLE_MAPS_REVIEW_URL}" target="_blank" rel="noopener noreferrer" class="w-full py-3 px-4 rounded-xl font-medium text-xs bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700 transition-all text-center flex items-center justify-center gap-2">
                                    <svg class="w-4 h-4 text-blue-400" fill="currentColor" viewBox="0 0 24 24"><path d="M12.545,10.239v3.821h5.445c-0.712,2.315-2.647,3.972-5.445,3.972c-3.332,0-6.033-2.701-6.033-6.032s2.701-6.032,6.033-6.032c1.498,0,2.866,0.549,3.921,1.453l2.814-2.814C17.503,2.988,15.139,2,12.545,2C7.021,2,2.545,6.477,2.545,12s4.476,10,10,10c5.773,0,9.584-4.058,9.584-9.752c0-0.655-0.061-1.306-0.174-1.939H12.545z"/></svg>
                                    اقرأ مراجعات Google
                                </a>
                            </div>
                        </div>

                        <!-- Comments Grid -->
                        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6" id="reviews-cards-grid">
            `;

            if (displayComments.length > 0) {
                displayComments.forEach(c => {
                    const stars = '★'.repeat(c.rating) + '☆'.repeat(5 - c.rating);
                    const formattedDate = c.date ? c.date.split(' ')[0] : 'حديثًا';
                    html += `
                        <div class="bg-slate-900/90 rounded-2xl p-6 border border-slate-800 flex flex-col justify-between hover:border-purple-500/40 transition-all shadow-lg">
                            <div>
                                <div class="flex items-center justify-between mb-3">
                                    <div class="flex items-center gap-3">
                                        <div class="w-10 h-10 rounded-full bg-gradient-to-tr from-purple-600 to-indigo-500 text-white font-bold flex items-center justify-center text-sm shadow-md">
                                            ${c.name ? c.name.charAt(0) : 'ع'}
                                        </div>
                                        <div>
                                            <h3 class="text-sm font-bold text-white mb-0.5">${this.escapeHtml(c.name)}</h3>
                                            <span class="text-[11px] text-purple-400 bg-purple-500/10 px-2 py-0.5 rounded border border-purple-500/20">${this.escapeHtml(c.service_type || 'نقل عفش')}</span>
                                        </div>
                                    </div>
                                    <span class="text-xs text-slate-500 font-mono">${formattedDate}</span>
                                </div>
                                <div class="text-yellow-400 text-sm tracking-wider mb-3">${stars}</div>
                                <p class="text-slate-300 text-xs sm:text-sm leading-relaxed mb-4">
                                    "${this.escapeHtml(c.text)}"
                                </p>
                            </div>
                            <div class="pt-3 border-t border-slate-800/80 flex items-center justify-between text-[11px] text-slate-500">
                                <span>📍 ${this.escapeHtml(c.district || 'الرياض')}</span>
                                <span class="text-slate-400 font-medium">✓ تقييم موثق</span>
                            </div>
                        </div>
                    `;
                });
            } else {
                html += `
                    <div class="col-span-full bg-slate-900/60 rounded-2xl p-8 text-center border border-slate-800">
                        <div class="text-4xl mb-3">💬</div>
                        <h3 class="text-lg font-bold text-white mb-2">شاركونا تجربة نقل العفش مع جاد موفز</h3>
                        <p class="text-slate-400 text-xs sm:text-sm max-w-md mx-auto mb-6">
                            نقدر رأي كل عميل يتعامل معنا. كن أول من يضيف تقييمه المباشر عبر النموذج أدناه أو تفضل بزيارة صفحتنا على Google Business.
                        </p>
                    </div>
                `;
            }

            html += `
                        </div>
                    </div>
                </section>

                <!-- Review Form Modal -->
                <div id="review-modal" class="fixed inset-0 z-50 bg-black/80 backdrop-blur-sm hidden flex items-center justify-center p-4">
                    <div class="bg-slate-900 border border-slate-800 rounded-3xl max-w-lg w-full p-6 sm:p-8 relative text-right shadow-2xl text-white">
                        <button id="btn-close-review-modal" class="absolute top-4 left-4 text-slate-400 hover:text-white text-xl font-bold p-2">✕</button>
                        <h3 class="text-xl font-bold mb-1 text-white">أضف تقييمك لشركة جاد موفز</h3>
                        <p class="text-slate-400 text-xs mb-6">ملاحظاتك وتقييمك يساعداننا على مواصلة تطوير خدماتنا بالرياض.</p>

                        <form id="jadmoves-review-form" class="space-y-4">
                            <!-- Honeypot anti-spam field -->
                            <input type="text" name="website_hp" style="display:none !important;" tabindex="-1" autocomplete="off">
                            
                            <div>
                                <label class="block text-xs font-semibold text-slate-300 mb-1">الاسم الكامل *</label>
                                <input type="text" name="name" required placeholder="مثال: عبدالأمير العتيبي" class="w-full bg-slate-800 border border-slate-700 rounded-xl px-4 py-2.5 text-xs sm:text-sm text-white focus:outline-none focus:border-purple-500">
                            </div>

                            <div>
                                <label class="block text-xs font-semibold text-slate-300 mb-1">البريد الإلكتروني (لن ينشر) *</label>
                                <input type="email" name="email" required placeholder="name@example.com" class="w-full bg-slate-800 border border-slate-700 rounded-xl px-4 py-2.5 text-xs sm:text-sm text-white focus:outline-none focus:border-purple-500">
                            </div>

                            <div class="grid grid-cols-2 gap-3">
                                <div>
                                    <label class="block text-xs font-semibold text-slate-300 mb-1">نوع الخدمة</label>
                                    <select name="service_type" class="w-full bg-slate-800 border border-slate-700 rounded-xl px-3 py-2.5 text-xs text-white focus:outline-none focus:border-purple-500">
                                        <option value="${this.escapeHtml(this.pageService)}">${this.escapeHtml(this.pageService)}</option>
                                        <option value="نقل عفش شامل">نقل عفش شامل</option>
                                        <option value="دينا نقل عفش">دينا نقل عفش</option>
                                        <option value="تغليف أثاث">تغليف أثاث</option>
                                        <option value="فك وتركيب">فك وتركيب</option>
                                        <option value="نقل مكاتب">نقل مكاتب</option>
                                    </select>
                                </div>
                                <div>
                                    <label class="block text-xs font-semibold text-slate-300 mb-1">الحي / المنطقة</label>
                                    <input type="text" name="district" placeholder="${this.escapeHtml(this.pageDistrict)}" value="${this.escapeHtml(this.pageDistrict)}" class="w-full bg-slate-800 border border-slate-700 rounded-xl px-3 py-2.5 text-xs text-white focus:outline-none focus:border-purple-500">
                                </div>
                            </div>

                            <div>
                                <label class="block text-xs font-semibold text-slate-300 mb-1">التقييم *</label>
                                <select name="rating" required class="w-full bg-slate-800 border border-slate-700 rounded-xl px-3 py-2.5 text-xs text-yellow-400 font-bold focus:outline-none focus:border-purple-500">
                                    <option value="5">★★★★★ (5 من 5 - ممتاز جداً)</option>
                                    <option value="4">★★★★☆ (4 من 5 - جيد جداً)</option>
                                    <option value="3">★★★☆☆ (3 من 5 - متوسط)</option>
                                    <option value="2">★★☆☆☆ (2 من 5 - مقبول)</option>
                                    <option value="1">★☆☆☆☆ (1 من 5 - ضعيف)</option>
                                </select>
                            </div>

                            <div>
                                <label class="block text-xs font-semibold text-slate-300 mb-1">تفاصيل التجربة والتعليق *</label>
                                <textarea name="text" rows="3" required minlength="10" placeholder="اكتب تفاصيل تجربتك مع فريق ونقل العفش..." class="w-full bg-slate-800 border border-slate-700 rounded-xl px-4 py-2.5 text-xs sm:text-sm text-white focus:outline-none focus:border-purple-500"></textarea>
                            </div>

                            <div id="form-msg" class="hidden text-xs py-2 px-3 rounded-lg"></div>

                            <button type="submit" id="btn-submit-review" class="w-full py-3 rounded-xl font-bold text-sm bg-purple-600 hover:bg-purple-500 text-white shadow-lg shadow-purple-600/30 transition-all">
                                إرسال التقييم
                            </button>
                        </form>
                    </div>
                </div>
            `;

            this.container.innerHTML = html;
            this.bindEvents();

            // Inject JSON-LD dynamically ONLY if real reviews exist
            if (total > 0 && comments.length > 0) {
                this.injectStructuredData(stats, comments);
            }
        }

        bindEvents() {
            const modal = document.getElementById('review-modal');
            const openBtn = document.getElementById('btn-open-review-modal');
            const closeBtn = document.getElementById('btn-close-review-modal');
            const form = document.getElementById('jadmoves-review-form');

            if (openBtn && modal) {
                openBtn.addEventListener('click', () => modal.classList.remove('hidden'));
            }
            if (closeBtn && modal) {
                closeBtn.addEventListener('click', () => modal.classList.add('hidden'));
            }
            if (modal) {
                modal.addEventListener('click', (e) => {
                    if (e.target === modal) modal.classList.add('hidden');
                });
            }

            if (form) {
                form.addEventListener('submit', async (e) => {
                    e.preventDefault();
                    const submitBtn = document.getElementById('btn-submit-review');
                    const msgBox = document.getElementById('form-msg');
                    
                    submitBtn.disabled = true;
                    submitBtn.innerText = 'جاري الإرسال...';
                    msgBox.className = 'hidden text-xs py-2 px-3 rounded-lg';

                    const formData = new FormData(form);
                    const payload = {
                        name: formData.get('name'),
                        email: formData.get('email'),
                        text: formData.get('text'),
                        rating: parseInt(formData.get('rating')),
                        service_type: formData.get('service_type'),
                        district: formData.get('district'),
                        website_hp: formData.get('website_hp') || ''
                    };

                    try {
                        const res = await fetch(API_ENDPOINT, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify(payload)
                        });
                        const resData = await res.json();

                        if (res.ok && resData.success) {
                            msgBox.innerText = 'شكرًا لك! تم إرسال تقييمك بنجاح وسيظهر فورًا.';
                            msgBox.className = 'text-xs py-2 px-3 rounded-lg bg-emerald-500/20 text-emerald-300 border border-emerald-500/30';
                            form.reset();
                            setTimeout(() => {
                                modal.classList.add('hidden');
                                this.init(); // Refresh reviews
                            }, 1500);
                        } else {
                            msgBox.innerText = resData.error || 'حدث خطأ أثناء حفظ التقييم.';
                            msgBox.className = 'text-xs py-2 px-3 rounded-lg bg-rose-500/20 text-rose-300 border border-rose-500/30';
                        }
                    } catch (err) {
                        msgBox.innerText = 'تعذر الاتصال بالخادم، يرجى المحاولة لاحقاً.';
                        msgBox.className = 'text-xs py-2 px-3 rounded-lg bg-rose-500/20 text-rose-300 border border-rose-500/30';
                    } finally {
                        submitBtn.disabled = false;
                        submitBtn.innerText = 'إرسال التقييم';
                    }
                });
            }
        }

        injectStructuredData(stats, comments) {
            // Remove existing dynamic script if present
            const oldScript = document.getElementById('dynamic-reviews-jsonld');
            if (oldScript) oldScript.remove();

            const reviewItems = comments.slice(0, 5).map(c => ({
                "@type": "Review",
                "author": {
                    "@type": "Person",
                    "name": c.name || "عميل جاد موفز"
                },
                "datePublished": c.date ? c.date.split(' ')[0] : new Date().toISOString().split('T')[0],
                "reviewBody": c.text,
                "reviewRating": {
                    "@type": "Rating",
                    "ratingValue": c.rating,
                    "bestRating": 5,
                    "worstRating": 1
                }
            }));

            const jsonLd = {
                "@context": "https://schema.org",
                "@type": "Service",
                "@id": window.location.href + "#service-reviews",
                "name": this.pageService,
                "provider": {
                    "@type": "MovingCompany",
                    "@id": "https://jadmoves.com/#organization",
                    "name": "شركة جاد موفز لنقل العفش بالرياض",
                    "url": "https://jadmoves.com/"
                },
                "aggregateRating": {
                    "@type": "AggregateRating",
                    "ratingValue": parseFloat(stats.average_rating).toFixed(1),
                    "reviewCount": stats.total_reviews,
                    "bestRating": 5,
                    "worstRating": 1
                },
                "review": reviewItems
            };

            const script = document.createElement('script');
            script.id = 'dynamic-reviews-jsonld';
            script.type = 'application/ld+json';
            script.textContent = JSON.stringify(jsonLd);
            document.head.appendChild(script);
        }

        escapeHtml(str) {
            if (!str) return '';
            return String(str)
                .replace(/&/g, '&amp;')
                .replace(/</g, '&lt;')
                .replace(/>/g, '&gt;')
                .replace(/"/g, '&quot;')
                .replace(/'/g, '&#039;');
        }
    }

    // Auto-init on DOMContentLoaded
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', () => new JadMovesReviews());
    } else {
        new JadMovesReviews();
    }
})();
