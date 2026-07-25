pipeline {
    agent any

    // 环境变量
    environment {
        // 从 Jenkins 凭据读取
        JUHE_API_KEY = credentials('juhe-api-key')
        MOCK_USERNAME = 'admin'
        MOCK_PASSWORD = '123456'
    }

    stages {
        // ========== 阶段1：拉取代码 ==========
        stage('Checkout') {
            steps {
                checkout scm
                echo "✅ 代码拉取成功"
            }
        }

        // ========== 阶段2：构建 Docker 镜像 ==========
        stage('Build Docker Image') {
            steps {
                script {
                    sh 'docker rmi -f api_assert 2>/dev/null || true'
                }
                sh 'docker build -t api_assert .'
                echo "✅ Docker 镜像构建成功"
            }
        }

        // ========== 阶段3：启动 Mock 服务 ==========
        stage('Start Mock Service') {
            steps {
                script {
                    sh 'docker rm -f mock-server 2>/dev/null || true'
                    sh 'docker run -d -p 5000:5000 --name mock-server api_assert python mock/mock_server.py'
                    sleep 3
                }
                echo "✅ Mock 服务启动成功"
            }
        }

        // ========== 阶段4：运行测试 ==========
        stage('Run Tests') {
            steps {
                script {
                    sh '''
                        docker run --rm --network host \
                            -e JUHE_API_KEY=${JUHE_API_KEY} \
                            -e MOCK_USERNAME=${MOCK_USERNAME} \
                            -e MOCK_PASSWORD=${MOCK_PASSWORD} \
                            api_assert pytest -v -m "not webtest" --alluredir=allure-results
                    '''
                }
            }
            post {
                always {
                    script {
                        sh 'docker cp $(docker ps -aq --filter "name=mock-server"):/app/allure-results ./allure-results 2>/dev/null || true'
                    }
                    allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
                }
            }
        }

        // ========== 阶段5：停止 Mock 服务 ==========
        stage('Cleanup') {
            steps {
                sh 'docker rm -f mock-server 2>/dev/null || true'
                echo "✅ 清理完成"
            }
        }
    }

    // ========== 构建后操作 ==========
post {
    success {
        echo "✅ 所有测试通过！"
        emailext (
            subject: "✅ [成功] API_Assert 测试通过 - #${env.BUILD_NUMBER}",
            body: """
                项目: ${env.JOB_NAME}
                构建号: #${env.BUILD_NUMBER}
                测试结果: ✅ 全部通过 (7 passed, 5 deselected)
                执行时间: ${env.BUILD_DURATION}

                查看报告: ${env.BUILD_URL}allure
                控制台日志: ${env.BUILD_URL}console
            """,
            to: '2410509818@qq.com'
        )
    }
    failure {
        echo "❌ 有测试失败！"
        emailext (
            subject: "❌ [失败] API_Assert 测试失败 - #${env.BUILD_NUMBER}",
            body: """
                项目: ${env.JOB_NAME}
                构建号: #${env.BUILD_NUMBER}
                测试结果: ❌ 有用例失败
                执行时间: ${env.BUILD_DURATION}

                查看报告: ${env.BUILD_URL}allure
                控制台日志: ${env.BUILD_URL}console
            """,
            to: '2410509818@qq.com'
        )
    }
    aborted {
        echo "⏹️ 构建被取消"
    }
  }
}