pipeline {
    agent any
    stages{
        stage('Checkout') {
            steps {
                echo 'Checking...'
                checkout scm
            }
        }   
        stage('Build') {
            steps {
                echo 'Building...'

            }
        }
        stage('Test') {
            steps {
                echo 'Testing...'
            }
        }
        stage('Docker Build') {
            steps {
                bat 'docker build -t my-image:v1 .'
            }
        }
        stage('Deploy'){
            steps {
                echo 'Deploying to Kubernetes...'
            }
        }
        stage('Verify') {
            steps {
                bat 'kubectl rollout status deployment/myapp'
            }
        }

    }
}