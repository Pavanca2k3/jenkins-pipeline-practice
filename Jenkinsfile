pipeline {
    agent any

    options {
        timestamps()
        timeout(time: 10, unit: 'MINUTES')
        skipDefaultCheckout(true)
    }

    stages {

        stage('1. Environment Check') {
            steps {
                sh '''
                    echo "Checking Jenkins environment..."
                    hostname
                    whoami
                    pwd
                    git --version
                '''
            }
        }

        stage('2. Clone Public Repository') {
            steps {
                dir('Hello-World') {
                    git branch: 'master',
                        url: 'https://github.com/octocat/Hello-World.git'
                }
            }
        }

        stage('3. Verify Repository') {
            steps {
                dir('Hello-World') {
                    sh '''
                        echo "Checking repository..."
                        pwd
                        ls -la

                        echo "Latest commit:"
                        git log -1 --oneline

                        echo "Git status:"
                        git status

                        echo "Checking README..."
                        test -f README
                    '''
                }
            }
        }

        stage('4. Generate Report') {
            steps {
                dir('Hello-World') {
                    sh '''
                        mkdir -p reports

                        {
                            echo "Jenkins Practice Report"
                            echo "======================="
                            echo "Job: $JOB_NAME"
                            echo "Build: $BUILD_NUMBER
