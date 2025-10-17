# End-to-End AI Agent Assistant - Quick Start Guide

## 🎉 Project Overview

A full-stack AI Agent application with:
- **Backend**: FastAPI REST API with AI agent (Wikipedia, ArXiv, Google Search, RAG)
- **Frontend**: React web application with chat interface

---

## 🚀 Running the Application

### Backend (FastAPI)

1. **Navigate to backend**
   ```bash
   cd c:\b3demonstrations\end-to-end\back-end
   ```

2. **Activate virtual environment**
   ```bash
   C:/b3demonstrations/end-to-end/env/Scripts/activate
   ```

3. **Start the server**
   ```bash
   python main.py
   ```
   
   Or with uvicorn:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

4. **Access endpoints**
   - API: http://localhost:8000
   - Swagger UI: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health

### Frontend (React + Vite)

1. **Navigate to frontend**
   ```bash
   cd c:\b3demonstrations\end-to-end\front-end
   ```

2. **Start dev server**
   ```bash
   npm run dev
   ```

3. **Access application**
   - Frontend: http://localhost:5173

---

## 📦 Docker Deployment

### Backend Only

```bash
cd c:\b3demonstrations\end-to-end\back-end
docker-compose up --build
```

### Full Stack (Future)

You can create a docker-compose.yml in the root to run both services together.

---

## 🔑 Environment Variables

### Backend (.env)
```env
OPENAI_API_KEY=your_openai_api_key_here
SERPER_API_KEY=your_google_serper_api_key_here
PORT=8000
```

### Frontend (.env)
```env
VITE_API_URL=http://localhost:8000
```

---

## 📁 Project Structure

```
end-to-end/
├── back-end/                    # FastAPI Backend
│   ├── agent.py                 # AI agent configuration
│   ├── main.py                  # FastAPI application
│   ├── requirements.txt         # Python dependencies
│   ├── Dockerfile              # Docker configuration
│   ├── docker-compose.yml      # Docker Compose
│   ├── .env                    # Environment variables
│   ├── .env.example            # Environment template
│   ├── .gitignore             # Git ignore
│   ├── .dockerignore          # Docker ignore
│   ├── LICENSE                # MIT License
│   └── README.md              # Backend documentation
│
├── front-end/                   # React Frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── Layout.jsx           # Navigation & footer
│   │   │   └── ChatInterface.jsx    # Chat UI
│   │   ├── pages/
│   │   │   ├── Home.jsx             # Home page with chat
│   │   │   ├── About.jsx            # About us page
│   │   │   └── Contact.jsx          # Contact page
│   │   ├── App.jsx                  # Router setup
│   │   └── index.css                # Tailwind styles
│   ├── public/                      # Static assets
│   ├── .env                         # Environment variables
│   ├── .env.example                 # Environment template
│   ├── .gitignore                   # Git ignore
│   ├── tailwind.config.js           # Tailwind config
│   ├── postcss.config.js            # PostCSS config
│   ├── vite.config.js               # Vite config
│   ├── package.json                 # Dependencies
│   └── README.md                    # Frontend documentation
│
└── env/                         # Python virtual environment
```

---

## 🎯 Features Implemented

### Backend
- ✅ FastAPI REST API
- ✅ CORS enabled for all origins
- ✅ Health check endpoint
- ✅ Query endpoint for AI agent
- ✅ Swagger/OpenAPI documentation
- ✅ Docker support
- ✅ Environment-based configuration
- ✅ Multi-source agent (Wikipedia, ArXiv, Google, RAG)

### Frontend
- ✅ React 18 with Vite
- ✅ Tailwind CSS styling
- ✅ Fully responsive design
- ✅ Mobile-friendly navigation
- ✅ Chat interface
- ✅ Multiple pages (Home, About, Contact)
- ✅ Professional color scheme
- ✅ Environment-based API configuration
- ✅ Error handling
- ✅ Loading states

---

## 🧪 Testing the Application

### 1. Test Backend Health
```bash
curl http://localhost:8000/health
```

### 2. Test Backend Query
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d "{\"input_text\": \"What is machine learning?\"}"
```

### 3. Test Frontend
- Open http://localhost:5173
- Navigate between pages
- Try the chat interface
- Test on mobile (resize browser)

---

## 📝 Common Commands

### Backend

```bash
# Install dependencies
pip install -r requirements.txt

# Run server
python main.py

# Build Docker image
docker build -t ai-agent-api .

# Run with Docker Compose
docker-compose up -d

# View logs
docker-compose logs -f

# Stop containers
docker-compose down
```

### Frontend

```bash
# Install dependencies
npm install

# Development server
npm run dev

# Production build
npm run build

# Preview production build
npm run preview

# Lint code
npm run lint
```

---

## 🎨 Customization Tips

### Change API URL
Edit `front-end/.env`:
```env
VITE_API_URL=http://your-api-url:8000
```

### Change Colors
Edit `front-end/tailwind.config.js` under `theme.extend.colors`

### Add New Page
1. Create component in `front-end/src/pages/`
2. Add route in `front-end/src/App.jsx`
3. Add link in `front-end/src/components/Layout.jsx`

### Modify Agent Behavior
Edit `back-end/agent.py` to add/remove tools or change prompts

---

## 🐛 Troubleshooting

### Backend Issues

**Import errors**
```bash
pip install -r requirements.txt
```

**API key errors**
- Check `.env` file exists
- Verify API keys are correct

**Port already in use**
- Change PORT in `.env`
- Or kill process using port 8000

### Frontend Issues

**Module not found**
```bash
npm install
```

**API connection failed**
- Ensure backend is running at http://localhost:8000
- Check CORS settings
- Verify `VITE_API_URL` in `.env`

**Build errors**
```bash
rm -rf node_modules package-lock.json
npm install
```

---

## 📚 Documentation

- Backend API: http://localhost:8000/docs
- Backend README: `back-end/README.md`
- Frontend README: `front-end/README.md`

---

## 🔐 Security Notes

- Never commit `.env` files
- Use `.env.example` as template
- Rotate API keys regularly
- In production, restrict CORS origins
- Use HTTPS in production

---

## 📄 License

MIT License - See LICENSE files in respective directories

---

## 🎓 Next Steps

1. **Add Authentication** - Implement user login/signup
2. **Conversation History** - Store chat history in database
3. **Rate Limiting** - Protect API from abuse
4. **Monitoring** - Add logging and analytics
5. **Testing** - Add unit and integration tests
6. **CI/CD** - Set up automated deployment
7. **Production Deployment** - Deploy to cloud services

---

**Happy Coding! 🚀**
