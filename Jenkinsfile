pipeline {
    agent any

    options {
        timestamps()
        timeout(time: 10, unit: 'MINUTES')
        skipDefaultCheckout(true)
    }

    stages {
        stage('Environment Check') {
            steps {
                sh '''
                    echo "Checking Jenkins environment"
                    hostname
                    whoami
                    git --version
                '''
            }
        }

        stage('Clone Public Repository') {
            steps {
                dir('Hello-World') {
                    git branch: 'master',
                        url: 'https://github.com/octocat/Hello-World.git'
                }
            }
        }

        stage('Verify Repository') {
            steps {
                dir('Hello-World') {
                    sh '''
                        echo "Checking repository"
                        pwd
                        ls -la
                        git log -1 --oneline
                        git status
                        test -f README
                    '''
                }
            }
        }

        stage('Generate Report') {
            steps {
                dir('Hello-World') {
                    sh '''
                        mkdir -p reports

                        {
                            echo "Jenkins Practice Report"
                            echo "Job: $JOB_NAME"
                            echo "Build: $BUILD_NUMBER"
                            echo "Commit: $(git rev-parse HEAD)"
                            echo "Date: $(date)"
                        } > reports/report.txt

                        cat reports/report.txt
                    '''
                }
            }
        }

        stage('Archive Report') {
            steps {
                archiveArtifacts artifacts: 'Hello-World/reports/report.txt',
                                 fingerprint: true
            }
        }

        stage('System Information') {
            steps {
                sh '''
                    echo "Operating System:"
                    uname -a

                    echo "Disk Space:"
                    df -h

                    echo "Memory:"
                    free -h
                '''
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check Console Output.'
        }

        always {
            echo 'Pipeline execution finished.'
        }
    }
}
