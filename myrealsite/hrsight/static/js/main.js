// // static/js/main.js
//
// document.addEventListener('DOMContentLoaded', function() {
//     // مدیریت منوهای کشویی برای موبایل و دسکتاپ
//     const dropdownToggles = document.querySelectorAll('.dropdown > a');
//
//     dropdownToggles.forEach(toggle => {
//         toggle.addEventListener('click', function(e) {
//             // فقط در حالت موبایل منو را باز کنیم
//             if (window.innerWidth <= 992) {
//                 e.preventDefault();
//                 const menu = this.nextElementSibling;
//                 const isOpen = menu.style.display === 'block';
//
//                 // بستن تمام منوهای دیگر
//                 document.querySelectorAll('.dropdown-menu').forEach(m => {
//                     m.style.display = 'none';
//                 });
//
//                 // باز کردن یا بستن منوی فعلی
//                 menu.style.display = isOpen ? 'none' : 'block';
//             }
//         });
//     });
//
//     // بستن منوها با کلیک خارج از آنها
//     document.addEventListener('click', function(e) {
//         if (!e.target.closest('.dropdown')) {
//             document.querySelectorAll('.dropdown-menu').forEach(menu => {
//                 menu.style.display = 'none';
//             });
//         }
//     });
//
//     // مدیریت باز شدن منوها در حالت هاور برای دسکتاپ
//     const dropdowns = document.querySelectorAll('.dropdown');
//
//     dropdowns.forEach(dropdown => {
//         dropdown.addEventListener('mouseenter', function() {
//             if (window.innerWidth > 992) {
//                 this.querySelector('.dropdown-menu').style.display = 'block';
//             }
//         });
//
//         dropdown.addEventListener('mouseleave', function() {
//             if (window.innerWidth > 992) {
//                 this.querySelector('.dropdown-menu').style.display = 'none';
//             }
//         });
//     });
// });

// مدیریت منوهای کشویی
document.addEventListener('DOMContentLoaded', function() {
    // مدیریت منو در حالت موبایل
    const mobileMenuToggle = document.querySelector('.navbar-toggler');
    const mobileMenu = document.querySelector('#navbarNav');

    if (mobileMenuToggle && mobileMenu) {
        mobileMenuToggle.addEventListener('click', function() {
            mobileMenu.classList.toggle('show');
        });
    }

    // مدیریت منوهای کشویی کاربر
    const dropdownToggles = document.querySelectorAll('.dropdown > a');

    dropdownToggles.forEach(toggle => {
        toggle.addEventListener('click', function(e) {
            if (window.innerWidth <= 992) {
                e.preventDefault();
                const menu = this.nextElementSibling;
                menu.style.display = menu.style.display === 'block' ? 'none' : 'block';
            }
        });
    });

    // بستن منوها با کلیک خارج از آنها
    document.addEventListener('click', function(e) {
        if (!e.target.closest('.dropdown')) {
            document.querySelectorAll('.dropdown-menu').forEach(menu => {
                menu.style.display = 'none';
            });
        }
    });
});