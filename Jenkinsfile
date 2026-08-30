pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Building application...'
            }
        }

        stage('Test') {
            steps {
                echo 'Running tests...'
            }
        }

        stage('Docker Build') {
            steps {
               bat 'docker build -t myapp:%BUILD_NUMBER% .'
            }
        }

        stage('Docker Test') {
            steps {
                bat 'docker rm -f myapp 2>NUL || exit /B 0'
                bat 'docker run -d --name myapp -p 5000:5000 myapp:%BUILD_NUMBER%'
                bat 'curl http://localhost:5000/'
                bat 'docker stop myapp'
                bat 'docker rm myapp'
            }
        }

        stage('Load Image to Minikube') {
    environment {
        // ⚠️ Replace 'Your-Windows-Username' with your actual Windows account name
        MINIKUBE_HOME = "C:\\Users\\anfal"
    }
    steps {
        // Use standard Windows batch execution
        bat 'minikube image load myapp:16'
    }
}

        stage('Deploy to Kubernetes') {
            steps {
                bat 'kubectl apply -f k8s/'
                bat 'kubectl set image deployment/myapp myapp=myapp:%BUILD_NUMBER%'
            }
        }

        stage('Verify Rollout') {
            steps {
                bat 'kubectl rollout status deployment/myapp'
            }
        }

        stage('Verify Kubernetes') {
            steps {
                bat 'kubectl get pods'
                bat 'kubectl get services'
            }
        }
    }
}