pipeline {

    agent any

    environment {
        PYTHON = 'C:\\Users\\hassan\\AppData\\Local\\Programs\\Python\\Python313\\python.exe'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Check Python') {
            steps {
                bat '"%PYTHON%" --version'
                bat '"%PYTHON%" -c "import sys; print(sys.executable)"'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"%PYTHON%" -m pip install --upgrade pip'
                bat '"%PYTHON%" -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat '"%PYTHON%" -m pytest'
            }
        }

        stage('Build EXE') {
            steps {
                bat '"%PYTHON%" -m PyInstaller --noconfirm --clean --onedir --name JobApplyBot app.py'
            }
        }
    }

    post {

        success {
            echo 'JobApplyBot CI/CD PASSED'
        }

        failure {
            echo 'JobApplyBot CI/CD FAILED'
        }
    }
}