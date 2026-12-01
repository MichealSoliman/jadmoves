/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./*.html",
    "./**/*.html",
    "./src/**/*.{html,js}",
    "./js/**/*.js",
  ],
  theme: {
    extend: {
      colors: {
        brand: '#ff7d03',
        'brand-hover': '#f77416',
        primary: '#065ac2',
        'primary-hover': '#0548a0',
        'gray-850': '#18202f',
      },
      animation: {
        'gradient-x': 'gradient-x 3s ease infinite',
        'subtle-zoom': 'subtle-zoom 20s ease-out forwards',
        'bounce': 'bounce 1s infinite',
        'fade-up': 'fade-up 0.7s cubic-bezier(0.2, 0.9, 0.4, 1.1) forwards',
        'pulse-slow': 'pulse 3s ease-in-out infinite',
      },
      keyframes: {
        'gradient-x': {
          '0%, 100%': { backgroundPosition: 'left center' },
          '50%': { backgroundPosition: 'right center' },
        },
        'subtle-zoom': {
          '0%': { transform: 'scale(1)' },
          '100%': { transform: 'scale(1.05)' },
        },
        'fade-up': {
          '0%': { opacity: '0', transform: 'translateY(30px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        },
      },
      backgroundSize: {
        '200': '200% 200%',
      },
    },
  },
  plugins: [],
}