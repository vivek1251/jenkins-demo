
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
    post {
        always {
            sh 'python3 -m unittest test_app.py > test-output.txt 2>&1 || true'
            archiveArtifacts artifacts: 'test-output.txt', allowEmptyArchive: true
        }
    }
}


        stage('Deploy') {
            steps {
                echo 'Deployment completed!'
            }
        }
    }
}
