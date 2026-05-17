pipeline {

    agent any

    stages {
        

        stage('Install Dependencies') {
            steps {
                bat 'pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat 'pytest -n 4 --headless=true --alluredir=reports/'
            }
        }

        stage('Generate Allure Report') {
            steps {
        allure([
            includeProperties: false,
            jdk: '',
            results: [[path: 'reports']],
            commandline: 'allure'
        ])
    }
}
    }
}