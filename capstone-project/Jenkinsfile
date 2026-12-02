// =============================================================================
// Friday: The Restaurant, Fully Staffed - Jenkins CI/CD Pipeline
// =============================================================================
pipeline {
    agent any

    environment {
        APP_NAME     = 'bistro-api'
        IMAGE_TAG    = "${env.BUILD_NUMBER}"
        REGISTRY     = "local-registry:5000"
        PORT         = "8000"
    }

    stages {
        stage('1. Code Checkout') {
            steps {
                echo 'Checking out latest code for Opening Night Capstone...'
                checkout scm
            }
        }

        stage('2. Lint & Unit Testing') {
            steps {
                echo 'Running unit tests and code health verification...'
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements-dev.txt
                    pytest tests/ -v
                '''
            }
        }

        stage('3. Container Packaging (Thursday: The Shipping Container)') {
            steps {
                echo "Building clean multi-stage container image: ${APP_NAME}:${IMAGE_TAG}..."
                sh """
                    docker build -t ${APP_NAME}:${IMAGE_TAG} -t ${APP_NAME}:latest .
                """
            }
        }

        stage('4. Security & Secret Audit') {
            steps {
                echo 'Auditing build for zero exposed keys or credentials...'
                sh '''
                    # Ensure no AWS secret keys or tokens are in repo
                    ! grep -rE "AKIA[0-9A-Z]{16}" . || exit 1
                    echo "[OK] Security check passed - Zero secrets exposed."
                '''
            }
        }

        stage('5. Kubernetes Orchestration (Friday: Fully Staffed)') {
            steps {
                echo 'Validating and applying Kubernetes deployment manifests...'
                sh '''
                    kubectl kustomize k8s/
                    kubectl apply -k k8s/
                    kubectl rollout status deployment/bistro-api-deployment -n bistro-production --timeout=90s
                '''
            }
        }

        stage('6. Opening Night Smoke Test') {
            steps {
                echo 'Placing real verification order from the kitchen queue...'
                sh '''
                    . venv/bin/activate
                    python scripts/health_check.py
                    python scripts/demo_traffic.py --count 3
                '''
            }
        }
    }

    post {
        always {
            echo 'Archiving test results and cleaning pipeline workspace...'
            cleanWs()
        }
        success {
            echo '================================================================'
            echo '  OPENING NIGHT PIPELINE SUCCEEDED - READY FOR LIVE AUDIENCE'
            echo '================================================================'
        }
        failure {
            echo 'Pipeline failed. Trigger calm diagnosis and review rollback.'
        }
    }
}
