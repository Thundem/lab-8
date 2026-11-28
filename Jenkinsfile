pipeline {
    agent any

    triggers {
        // Poll SCM: перевірка репозиторію кожні 5 хвилин
        pollSCM('H/5 * * * *')
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/ВАШ_ЛОГІН/ВАШ_РЕПО.git'
            }
        }

        stage('Static Code Analysis') {
            steps {
                sh 'python3 -m venv .venv'
                // selenium/behave потрібні pylint, інакше import-error (E0401) обвалює оцінку
                sh '. .venv/bin/activate && pip install -r requirements.txt'
                // Quality Gate: збірка падає, якщо оцінка коду нижча за 7
                sh '''. .venv/bin/activate
                    status=0
                    pylint --fail-under=7 features pages > pylint-report.txt || status=$?
                    cat pylint-report.txt
                    exit $status'''
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '. .venv/bin/activate && pip install -r requirements.txt'
            }
        }

        stage('Run UI Tests') {
            steps {
                script {
                    catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
                        sh '. .venv/bin/activate && behave -f allure_behave.formatter:AllureFormatter -o allure-results'
                    }
                }
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'pylint-report.txt', allowEmptyArchive: true
            allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
        }
        failure {
            echo 'Pipeline failed.'
        }
    }
}