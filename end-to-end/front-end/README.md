# AI Agent Assistant - Frontend

A modern, responsive React web application for interacting with the AI Agent Assistant API.

## Features

- 🎨 **Modern UI** - Clean, professional design with Tailwind CSS
- 📱 **Fully Responsive** - Mobile-friendly layout that works on all devices
- 💬 **Chat Interface** - Interactive chat UI to communicate with the AI agent
- 🧭 **Multi-page Navigation** - Home, About, and Contact pages
- ⚡ **Fast Performance** - Built with Vite for lightning-fast development
- 🎯 **Easy Configuration** - Environment-based API URL configuration

## Tech Stack

- **Framework**: React 18
- **Build Tool**: Vite
- **Styling**: Tailwind CSS
- **Routing**: React Router v6
- **HTTP Client**: Axios
- **Language**: JavaScript (ES6+)

## Prerequisites

- Node.js 16+ and npm
- Backend API running (see `../back-end/README.md`)

## Installation

1. **Navigate to the frontend directory**
   ```bash
   cd front-end
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Configure environment variables**
   
   Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```
   
   Edit `.env` and set your API URL:
   ```env
   VITE_API_URL=http://localhost:8000
   ```

4. **Start the development server**
   ```bash
   npm run dev
   ```

5. **Open in browser**
   
   Navigate to `http://localhost:5173`

## Available Scripts

### Development

```bash
npm run dev
```
Starts the development server with hot module replacement (HMR).

### Build

```bash
npm run build
```
Creates an optimized production build in the `dist/` directory.

### Preview

```bash
npm run preview
```
Previews the production build locally.

### Lint

```bash
npm run lint
```
Runs ESLint to check code quality.

## Project Structure

```
front-end/
├── public/              # Static assets
├── src/
│   ├── components/      # Reusable components
│   │   ├── Layout.jsx           # Main layout with navigation
│   │   └── ChatInterface.jsx    # Chat UI component
│   ├── pages/          # Page components
│   │   ├── Home.jsx             # Home page with chat
│   │   ├── About.jsx            # About us page
│   │   └── Contact.jsx          # Contact page
│   ├── App.jsx         # Main App component with routing
│   ├── main.jsx        # Application entry point
│   └── index.css       # Global styles with Tailwind
├── .env                # Environment variables (not in git)
├── .env.example        # Environment variables template
├── tailwind.config.js  # Tailwind CSS configuration
├── postcss.config.js   # PostCSS configuration
├── vite.config.js      # Vite configuration
└── package.json        # Dependencies and scripts
```

## Pages

### Home (`/`)
- Hero section with feature highlights
- Interactive chat interface
- Quick tips for using the agent
- Feature cards showcasing data sources

### About (`/about`)
- Mission statement
- What we do section
- Technology stack
- Core values

### Contact (`/contact`)
- Contact form (demo - logs to console)
- Contact information
- FAQ section
- Social media links

## Components

### Layout
- Responsive navigation bar
- Mobile menu
- Footer with links and information
- Consistent across all pages

### ChatInterface
- Message display area
- User input field
- Loading states
- Error handling
- Auto-scroll to latest message
- Clear chat functionality

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `VITE_API_URL` | Backend API base URL | `http://localhost:8000` |

### Tailwind Theme

The app uses a professional blue color scheme:

- **Primary Colors**: Blue tones (`primary-50` to `primary-900`)
- **Gray Scale**: For text and backgrounds
- **Responsive Breakpoints**: `sm`, `md`, `lg`, `xl`

### API Integration

The chat interface communicates with the backend via:

```javascript
POST /query
{
  "input_text": "your question here"
}
```

## Customization

### Changing Colors

Edit `tailwind.config.js` to modify the color palette:

```javascript
theme: {
  extend: {
    colors: {
      primary: {
        // Your custom colors
      },
    },
  },
}
```

### Adding New Pages

1. Create a new component in `src/pages/`
2. Add route in `src/App.jsx`
3. Add navigation link in `src/components/Layout.jsx`

### Modifying Chat Behavior

Edit `src/components/ChatInterface.jsx`:
- Adjust API endpoint
- Customize message rendering
- Change response parsing logic

## Deployment

### Build for Production

```bash
npm run build
```

This creates a `dist/` folder with optimized files.

### Deploy to Static Hosting

The built files can be deployed to:
- Vercel
- Netlify
- GitHub Pages
- AWS S3
- Any static hosting service

### Environment Variables in Production

Make sure to set `VITE_API_URL` to your production API URL.

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Troubleshooting

### API Connection Issues

1. Ensure backend is running at the configured URL
2. Check CORS settings in backend
3. Verify `VITE_API_URL` in `.env`

### Build Errors

1. Delete `node_modules/` and `package-lock.json`
2. Run `npm install` again
3. Clear Vite cache: `npm run dev -- --force`

### Styling Issues

1. Ensure Tailwind is properly configured
2. Check that PostCSS is processing CSS
3. Clear browser cache

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For issues and questions:
- Check the FAQ in the Contact page
- Review backend API documentation
- Open an issue on GitHub

---

**Built with ❤️ using React, Vite, and Tailwind CSS**

