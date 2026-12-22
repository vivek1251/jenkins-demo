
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
        echo 'Running tests and generating JUnit XML...'
        sh '''
            python3 -m pip install --user unittest-xml-reporting
            mkdir -p test-reports
            python3 -m xmlrunner discover -s . -p "test_app.py" -o test-reports
        '''
    }
    post {
        always {
            junit 'test-reports/*.xml'
            archiveArtifacts artifacts: 'test-reports/*.xml', allowEmptyArchive: true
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
