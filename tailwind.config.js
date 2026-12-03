/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        accessible: {
          dark: '#0a0d14',
          card: '#121722',
          border: '#2a3447',
          yellow: '#FFDD00',
          yellowHover: '#FFE838',
          cyan: '#00F0FF',
          green: '#00FF66',
          red: '#FF3344',
          amber: '#FFAA00',
        }
      },
      fontFamily: {
        sans: ['system-ui', '-apple-system', 'BlinkMacSystemFont', 'Segoe UI', 'Roboto', 'sans-serif'],
      }
    },
  },
  plugins: [],
}
