# AI Support Chatbot

A full-stack AI-powered support chatbot application built with React (Next.js) frontend, FastAPI backend, LangChain integration, and MongoDB database.

## 🚀 Features

- **AI-Powered Chat**: Intelligent responses using OpenAI GPT models via LangChain
- **User Authentication**: JWT-based authentication system
- **Real-time Chat**: Interactive chat interface with message history
- **Persistent Storage**: MongoDB for user data and chat history
- **Responsive Design**: Modern UI with Tailwind CSS
- **Docker Support**: Full containerization for easy deployment
- **RESTful API**: Well-documented FastAPI backend
- **Security**: Password hashing, JWT tokens, input validation

## 🏗️ Architecture

```
ai-support-chatbot/
│
├── client/                      # 🌐 FRONTEND (React / Next.js)
│   ├── public/                  # Static files
│   ├── src/
│   │   ├── components/          # UI components (ChatBox, Navbar)
│   │   ├── pages/               # Next.js pages (index.js, login.js)
│   │   ├── services/            # API calls (axios setup)
│   │   ├── context/             # React context (AuthProvider)
│   │   ├── styles/              # Tailwind CSS
│   │   └── utils/               # Utility functions
│   └── package.json
│
├── server/                      # ⚙️ BACKEND (FastAPI)
│   ├── app/
│   │   ├── main.py              # Entry point
│   │   ├── routes/              # API routes
│   │   ├── models/              # Data models
│   │   ├── core/                # Configuration & security
│   │   ├── ai/                  # LangChain & AI logic
│   │   ├── database/            # MongoDB connection
│   │   ├── schemas/             # Pydantic schemas
│   │   └── utils/               # Utilities & helpers
│   └── requirements.txt
│
├── database/                    # 🗄️ DATABASE
│   ├── init_data.js             # MongoDB initialization
│   └── scripts/                 # Backup/restore scripts
│
├── docker-compose.yml           # 🐳 Docker orchestration
└── .env.example                 # Environment variables template
```

## 🛠️ Technology Stack

### Frontend
- **Next.js 14** - React framework
- **React 18** - UI library
- **Tailwind CSS** - Styling
- **Axios** - HTTP client
- **JWT** - Authentication

### Backend
- **FastAPI** - Python web framework
- **LangChain** - AI framework
- **OpenAI** - Language model
- **PyMongo/Motor** - MongoDB driver
- **JWT** - Authentication
- **Pydantic** - Data validation

### Database
- **MongoDB** - NoSQL database
- **Motor** - Async MongoDB driver

### DevOps
- **Docker** - Containerization
- **Docker Compose** - Multi-container orchestration

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ and npm
- Python 3.11+
- MongoDB 7.0+
- OpenAI API key
- Docker (optional)

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd ai-support-chatbot
```

### 2. Environment Setup
```bash
# Copy environment template
cp .env.example .env

# Edit .env file with your configuration
# Add your OpenAI API key and other settings
```

### 3. Database Setup
```bash
# Start MongoDB (if not using Docker)
mongod

# Initialize database
mongo AI_Support_DB < database/init_data.js
```

### 4. Backend Setup
```bash
cd server
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 5. Frontend Setup
```bash
cd client
npm install
npm run dev
```

### 6. Docker Setup (Alternative)
```bash
# Start all services with Docker Compose
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

## 📋 API Documentation

Once the backend is running, visit:
- **API Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Key Endpoints

#### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `POST /api/auth/refresh` - Refresh JWT token

#### Chat
- `POST /api/chat/message` - Send message to AI
- `GET /api/chat/history` - Get chat history
- `DELETE /api/chat/history/{id}` - Delete specific message

#### User
- `GET /api/user/profile` - Get user profile
- `PUT /api/user/profile` - Update user profile
- `DELETE /api/user/profile` - Delete user account

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `MONGO_URI` | MongoDB connection string | `mongodb://localhost:27017` |
| `DATABASE_NAME` | Database name | `AI_Support_DB` |
| `JWT_SECRET` | JWT secret key | `your-secret-key` |
| `OPENAI_API_KEY` | OpenAI API key | Required |
| `OPENAI_MODEL` | OpenAI model | `gpt-3.5-turbo` |
| `NEXT_PUBLIC_API_URL` | Backend API URL | `http://localhost:8000` |

## 📊 Data Flow

1. **User → Frontend (React)**
   - User interacts with the chat interface
   - Authentication handled by AuthProvider context

2. **Frontend → Backend (API call)**
   - Axios sends authenticated requests to FastAPI
   - JWT tokens included in Authorization headers

3. **Backend → AI Logic (LangChain + LLM)**
   - FastAPI processes requests
   - LangChain chains handle AI interactions
   - OpenAI GPT models generate responses

4. **AI → Backend → MongoDB (save chat)**
   - Responses saved to chat_history collection
   - User data stored in users collection

5. **Backend → Frontend (return answer)**
   - JSON responses sent back to frontend
   - Real-time UI updates in chat interface

## 🧪 Testing

### Backend Tests
```bash
cd server
pytest app/tests/ -v
```

### Frontend Tests
```bash
cd client
npm test
```

## 📦 Deployment

### Production Environment

1. **Environment Variables**
   ```bash
   export ENVIRONMENT=production
   export DEBUG=False
   export MONGO_URI=mongodb://your-production-db:27017
   export OPENAI_API_KEY=your-production-key
   ```

2. **Docker Production Build**
   ```bash
   docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
   ```

3. **Database Backup**
   ```bash
   ./database/scripts/backup.sh
   ```

### Cloud Deployment Options
- **AWS**: ECS, EC2, DocumentDB
- **GCP**: Cloud Run, Compute Engine, MongoDB Atlas
- **Azure**: Container Instances, CosmosDB
- **DigitalOcean**: App Platform, Droplets

## 🔍 Monitoring & Logging

- Application logs stored in `logs/` directory
- MongoDB performance monitoring via Mongo Express
- API metrics available at `/health` endpoint

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Check the API documentation
- Review the logs for debugging

## 🔮 Future Enhancements

- [ ] File upload support for document analysis
- [ ] Multi-language support
- [ ] Voice chat integration
- [ ] Advanced analytics dashboard
- [ ] Custom AI model training
- [ ] WebSocket real-time updates
- [ ] Mobile app (React Native)
- [ ] Admin panel for chat management

## ⚡ Performance Tips

- Use MongoDB indexes for faster queries
- Implement caching with Redis
- Optimize Docker images for production
- Monitor API response times
- Use CDN for static assets