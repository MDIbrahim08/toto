/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        fintech: {
          dark: '#0B0F19',
          card: '#121826',
          border: '#1F2937',
          accent: '#2563EB',
          red: '#DC2626',
          emerald: '#059669',
        }
      }
    },
  },
  plugins: [],
}

