pipeline {
    agent any

    options {
        timestamps()
        timeout(time: 10, unit: 'MINUTES')
        skipDefaultCheckout(true)
    }

    parameters {
        string(
            name: 'BRANCH',
            defaultValue: 'master',
            description: 'Git branch to clone'
        )

        booleanParam(
            name: 'RUN_SYSTEM_CHECK',
            defaultValue: true,
            description: 'Run system information checks'
        )

        booleanParam(
            name: 'GENERATE_REPORT',
            defaultValue: true,
            description: 'Generate validation report'
        )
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

        stage('Clone Repository') {
            steps {
                dir('Hello-World') {
                    git branch: params.BRANCH,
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
                        test -f README
                    '''
                }
            }
        }

        stage('System Information') {
            when {
                expression { params.RUN_SYSTEM_CHECK }
            }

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

        stage('Generate Report') {
            when {
                expression { params.GENERATE_REPORT }
            }

            steps {
                dir('Hello-World') {
                    sh '''
                        mkdir -p reports

                        {
                            echo "Jenkins Parameterized Pipeline Report"
                            echo "Job: $JOB_NAME"
                            echo "Build: $BUILD_NUMBER"
                            echo "Branch: $BRANCH"
                            echo "Commit: $(git rev-parse HEAD)"
                            echo "Date: $(date)"
                        } > reports/report.txt

                        cat reports/report.txt
                    '''
                }
            }
        }

        stage('Archive Report') {
            when {
                expression { params.GENERATE_REPORT }
            }

            steps {
                archiveArtifacts artifacts: 'Hello-World/reports/report.txt',
                                 fingerprint: true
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
