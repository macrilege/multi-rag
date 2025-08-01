/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        techcorp: {
          primary: '#1e40af',
          secondary: '#3b82f6',
          accent: '#60a5fa'
        },
        healthcare: {
          primary: '#059669',
          secondary: '#10b981',
          accent: '#34d399'
        },
        legal: {
          primary: '#7c2d12',
          secondary: '#ea580c',
          accent: '#fb923c'
        },
        example: {
          primary: '#1976d2',
          secondary: '#42a5f5',
          accent: '#64b5f6'
        }
      }
    },
  },
  plugins: [],
}
