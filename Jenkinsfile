pipeline {
    agent any

    triggers {
        // Poll SCM every 5 minutes; swap for a webhook trigger if the repo host supports it
        pollSCM('H/5 * * * *')
    }

    environment {
        BROWSER   = 'chrome'
        HEADLESS  = 'true'
        REPORT_DIR = 'reports'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Set Up Python Env') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Automation Suite') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest --browser=$BROWSER --headless=$HEADLESS
                '''
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: '**/reports/*.xml'
            archiveArtifacts artifacts: 'reports/**', allowEmptyArchive: true
            publishHTML(target: [
                reportName: 'Pytest HTML Report',
                reportDir: 'reports',
                reportFiles: 'report.html',
                keepAll: true,
                alwaysLinkToLastBuild: true
            ])
        }
        failure {
            echo 'Build failed — check reports/report.html and screenshots under reports/screenshots for details.'
            // Hook in Slack/email notification here, e.g.:
            // slackSend(channel: '#qa-automation', message: "Build ${env.BUILD_NUMBER} failed")
        }
    }
}
