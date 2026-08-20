pipeline {

    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'py -m pip install --upgrade pip'
                bat 'py -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat 'py -m pytest'
            }
        }

        stage('Build EXE') {
            steps {
                bat 'pyinstaller --noconfirm --clean --onedir --name JobApplyBot app.py'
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