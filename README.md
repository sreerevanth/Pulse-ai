# Pulse AI - Cardiac Risk Assessment System
**Pulse AI** is an intelligent cardiac risk assessment platform that leverages machine learning and advanced data analysis to predict and evaluate cardiovascular health risks. This system combines modern frontend and backend technologies to provide healthcare professionals and patients with accurate, real-time cardiac health insights.

##screenshots
<img width="1439" height="770" alt="image" src="https://github.com/user-attachments/assets/5874fdca-03ce-4f80-b23c-d95a187dd3cf" />
<img width="1439" height="760" alt="image" src="https://github.com/user-attachments/assets/a6674713-95a1-4e29-b7cf-ebe8b7355c4c" />


## 🎯 Project Overview


Pulse AI is a comprehensive solution designed to:
- **Assess Cardiac Risk**: Evaluate cardiovascular health using advanced algorithms
- **Predict Health Outcomes**: Provide data-driven predictions about cardiac events
- **User-Friendly Interface**: Deliver insights through an intuitive web-based application
- **Secure & Reliable**: Ensure patient data privacy and system reliability

## 📁 Project Structure

```
cardiac-risk-assessment/
├── cardiac-risk-system/
│   ├── backend/          # REST API & ML Models
│   └── frontend/         # Web Interface
└── README.md
```

## 🏗️ Architecture

### Backend
The backend powers Pulse AI with:
- RESTful API for data processing
- Machine learning models for risk prediction
- Database management for patient records
- Authentication & authorization
- Data validation and security protocols

### Frontend
The frontend provides:
- Interactive dashboard for risk assessment
- Real-time data visualization
- Patient health monitoring interface
- User-friendly forms and input validation
- Responsive design for all devices

## 🚀 Getting Started

### Prerequisites
- Python 3.8+ (Backend)
- Node.js 14+ (Frontend)
- Git

### Installation

#### Backend Setup
```bash
cd cardiac-risk-system/backend
pip install -r requirements.txt
python app.py
```

#### Backend Configuration

- `APP_ENV`: `development` (default) or `production`. Selects the default CORS allow-list.
- `CORS_ALLOWED_ORIGINS`: Optional comma-separated list of trusted frontend origins; overrides the environment defaults.

#### Running Backend Tests

```bash
cd cardiac-risk-system/backend
pip install -r requirements-dev.txt
pytest
```

#### Frontend Setup
```bash
cd cardiac-risk-system/frontend
npm install
npm start
```

## 📊 Features

- ✅ Real-time cardiac risk prediction
- ✅ Patient data management
- ✅ Interactive health dashboards
- ✅ Risk stratification reports
- ✅ Secure user authentication
- ✅ Mobile-responsive design
- ✅ Historical data analysis

## 🛠️ Tech Stack

**Backend:**
- Python/Flask or FastAPI
- Machine Learning Libraries (scikit-learn, TensorFlow, etc.)
- PostgreSQL/MongoDB
- REST API Architecture

**Frontend:**
- React/Vue.js
- TypeScript
- Responsive CSS Framework
- Chart.js/D3.js for visualizations

## 📈 Usage

1. **Register/Login**: Create an account or sign in
2. **Input Health Data**: Enter patient cardiac information
3. **Get Risk Assessment**: AI model analyzes data and provides risk score
4. **View Reports**: Access detailed health reports and recommendations
5. **Track Progress**: Monitor health trends over time

## 🔒 Security & Privacy

- HIPAA-compliant data handling
- End-to-end encryption for sensitive information
- Secure authentication mechanisms
- Regular security audits and updates

## 🤝 Contributing

We welcome contributions! Please:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/YourFeature`)
3. Commit your changes (`git commit -m 'Add YourFeature'`)
4. Push to the branch (`git push origin feature/YourFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 📧 Support

For questions, issues, or suggestions, please open an issue in the repository or contact the development team.

## 🎓 Disclaimer

Pulse AI is designed as a supportive tool for healthcare professionals. Always consult with qualified medical practitioners for diagnosis and treatment decisions.

---

**Pulse AI** - Making Cardiac Health Assessment Intelligent & Accessible
