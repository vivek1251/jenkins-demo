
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

stage('Docker Build') {
    steps {
        echo 'Building Docker image...'
        sh 'docker build -t jenkins-python-app:latest .'
        sh 'docker images'
    }
}

        


stage('Test') {
    steps {
        echo 'Creating Python virtual environment...'

        sh '''
            python3 -m venv .venv

            .venv/bin/python -m pip install unittest-xml-reporting

            mkdir -p test-reports

            .venv/bin/python -m xmlrunner discover \
                -s . \
                -p "test_app.py" \
                -o test-reports
        '''
    }

    post {
        always {
            junit allowEmptyResults: true,
                  testResults: 'test-reports/*.xml'

            archiveArtifacts artifacts: 'test-reports/*.xml',
                             allowEmptyArchive: true
        }
    }
}



stage('Credential Test') {
    steps {
        withCredentials([
            usernamePassword(
                credentialsId: 'demo-docker-creds',
                usernameVariable: 'DOCKER_USER',
                passwordVariable: 'DOCKER_PASS'
            )
        ]) {
            sh '''
                echo "Docker username: $DOCKER_USER"
                echo "Password is stored securely in Jenkins"
            '''
        }
    }
}


        

stage('Deploy') {
    steps {
        echo 'Starting Docker container...'
        sh '''
            docker rm -f jenkins-python-container || true
            docker run -d --name jenkins-python-container jenkins-python-app:latest
            docker ps -a
        '''
    }
}

    }
}
