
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
                echo 'Checking Python version...'
                sh 'python3 --version'
            }
        }

        stage('Test') {
            steps {
                echo 'Running automated Python tests...'
                sh 'python3 -m unittest -v test_app.py'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deployment completed!'
            }
        }
    }
}
