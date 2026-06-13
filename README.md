# Internship Projects Portfolio

A comprehensive collection of internship projects across three domains:
**AI/ML**, **Cyber Security**, and **DevOps**.

## 📁 Project Structure

```
internship-projects/
├── aiml/                           # AI/ML Projects
│   ├── face-mask-detection/        # Real-time face mask detection with CNN
│   ├── stock-price-prediction/     # LSTM-based stock price forecasting
│   └── INTERVIEW_QUESTIONS_AI_ML.md
├── cybersecurity/                  # Cyber Security Projects
│   ├── web-vulnerability-scanner/ # Automated web vulnerability scanner
│   ├── personal-firewall/         # Python-based packet filtering firewall
│   └── INTERVIEW_QUESTIONS_CYBERSECURITY.md
├── devops/                        # DevOps Projects
│   ├── cicd-pipeline/            # CI/CD with GitHub Actions & Docker
│   ├── self-healing-infra/       # Auto-recovery with Prometheus & Ansible
│   └── INTERVIEW_QUESTIONS_DEVOPS.md
└── .gitignore
```

## 🚀 Quick Start

### AI/ML Projects
```bash
cd aiml/face-mask-detection
pip install -r requirements.txt
python train.py              # Train the model
python mask_detector.py      # Run webcam detection
python app.py                # Start web interface
```

```bash
cd aiml/stock-price-prediction
pip install -r requirements.txt
python stock_predictor.py
```

### Cyber Security Projects
```bash
cd cybersecurity/web-vulnerability-scanner
pip install -r requirements.txt
python scanner.py http://target-url.com
```

```bash
cd cybersecurity/personal-firewall
pip install -r requirements.txt
sudo python firewall.py start
```

### DevOps Projects
```bash
cd devops/cicd-pipeline
docker-compose up
pytest tests/ -v
```

```bash
cd devops/self-healing-infra
docker-compose up -d
curl http://localhost:5000/status
```

## 📚 Interview Questions

Each domain includes 50 comprehensive interview questions with detailed answers:
- `aiml/INTERVIEW_QUESTIONS_AI_ML.md` — 50 AI/ML questions
- `cybersecurity/INTERVIEW_QUESTIONS_CYBERSECURITY.md` — 50 Cyber Security questions
- `devops/INTERVIEW_QUESTIONS_DEVOPS.md` — 50 DevOps questions

## ⚠️ Disclaimer

These projects are for **educational and internship purposes only**.
- Cyber security tools should only be used on systems you own or have permission to test.
- The firewall requires root privileges for packet capture.
- Always follow responsible disclosure practices.
