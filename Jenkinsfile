// Le pipeline Jenkins, versionne avec le projet
pipeline {
    agent any

    options {
        timestamps()                 // affiche l'heure dans le journal
        disableConcurrentBuilds()    // un seul build a la fois par branche
    }

    stages {
        stage('Installer') {
            steps {
                sh 'python3 -m venv venv'
                sh 'venv/bin/pip install -r requirements.txt -r requirements-dev.txt'
            }
        }

        stage('Entrainer') {
            steps {
                sh 'venv/bin/python ci/entrainer_ci.py'
            }
        }

        stage('Tests') {
            steps {
                sh 'venv/bin/python -m pytest tests -v --junitxml=rapport.xml'
            }
            post {
                always { junit 'rapport.xml' }   // affiche les tests dans Jenkins
            }
        }

        stage('Image Docker') {
            steps {
                sh 'docker build -f docker/Dockerfile -t panne-api:$BUILD_NUMBER .'
            }
        }

        stage('Publier sur GHCR') {
            when { branch 'develop' }            // seulement depuis develop
            steps {
                withCredentials([usernamePassword(credentialsId: 'github-pat',
                                                  usernameVariable: 'GH_USER',
                                                  passwordVariable: 'GH_TOKEN')]) {
                    sh '''
                    echo "$GH_TOKEN" | docker login ghcr.io -u "$GH_USER" --password-stdin
                    IMAGE=ghcr.io/$(echo "$GH_USER" | tr A-Z a-z)/panne-api:jenkins-$BUILD_NUMBER
                    docker tag panne-api:$BUILD_NUMBER $IMAGE
                    docker push $IMAGE
                    '''
                }
            }
            post {
                always { sh 'docker logout ghcr.io' }
            }
        }
    }

    post {
        success { echo 'Pipeline termine avec succes' }
        failure { echo 'Pipeline en echec : ouvrez l etape en rouge' }
    }
}