
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Source code is ready!'
            }
        }

        stage('Build') {
            steps {
                echo 'Building Python application...'
                sh 'python3 --version'
            }
        }

        stage('Test') {
            steps {
                echo 'Testing Python application...'
                sh 'python3 app.py'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deployment completed!'
            }
        }
    }
}
