pipeline {
    agent any

    options {
        timestamps()
        timeout(time: 15, unit: 'MINUTES')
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

        stage('1. Environment Check') {
        steps {
            sh '''
                echo "===== Jenkins Environment Details ====="
    
                echo "Hostname:"
                hostname
    
                echo "Operating System:"
                cat /etc/os-release
    
                echo "Kernel Information:"
                uname -a
    
                echo "Current User:"
                whoami
    
                echo "Git Version:"
                git --version
    
                echo "Working Directory:"
                pwd
            '''
        }
    }

        stage('2. Clone Repository') {
            steps {
                dir('Hello-World') {
                    git branch: params.BRANCH,
                        url: 'https://github.com/octocat/Hello-World.git'
                }
            }
        }

        stage('3. Parallel Validation') {

            parallel {

                stage('Git Validation') {
                    steps {
                        dir('Hello-World') {
                            sh '''
                                echo "Checking Git repository..."
                                git status
                                git log -1 --oneline
                                git branch --show-current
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
                            echo "Checking system information..."
                            hostname
                            uname -a
                            df -h
                            free -h
                        '''
                    }
                }

                stage('File Analysis') {
                    steps {
                        dir('Hello-World') {
                            sh '''
                                echo "Analyzing repository files..."
                                ls -la

                                echo "Total tracked files:"
                                git ls-files | wc -l

                                echo "Repository size:"
                                du -sh .
                            '''
                        }
                    }
                }
            }
        }

        stage('4. Generate Report') {
            when {
                expression { params.GENERATE_REPORT }
            }

            steps {
                dir('Hello-World') {
                    sh '''
                        mkdir -p reports

                        {
                            echo "Jenkins Parallel Pipeline Report"
                            echo "================================"
                            echo "Job: $JOB_NAME"
                            echo "Build: $BUILD_NUMBER"
                            echo "Branch: $BRANCH"
                            echo "Commit: $(git rev-parse HEAD)"
                            echo "Agent: $NODE_NAME"
                            echo "Date: $(date)"
                        } > reports/report.txt

                        cat reports/report.txt
                    '''
                }
            }
        }

        stage('5. Archive Report') {
            when {
                expression { params.GENERATE_REPORT }
            }

            steps {
                archiveArtifacts artifacts: 'Hello-World/reports/report.txt',
                                 fingerprint: true
            }
        }
        stage('6. Trigger Test Runner') {
    steps {
        script {
            echo 'Triggering secondary Jenkins job...'

            def downstreamBuild = build(
                job: 'CATEYE-Test-Runner',
                parameters: [
                    string(name: 'TEST_NAME', value: 'BootROM_Sanity'),
                    booleanParam(name: 'RUN_TESTS', value: true)
                ],
                wait: true,
                propagate: true
            )

            echo "Secondary job result: ${downstreamBuild.result}"
            echo "Secondary build number: ${downstreamBuild.number}"
        }
    }
}
        
    }
    post {
        success {
            echo 'SUCCESS: Parallel pipeline completed!'
        }

        failure {
            echo 'FAILURE: Check the Jenkins console output.'
        }

        always {
            echo 'Pipeline execution finished.'
        }
    }
}
