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
    }
    post {
        success {
            echo 'JobApplyBot CI PASSED'
        }
        failure {
            echo 'JobApplyBot CI FAILED'
        }
    }
}