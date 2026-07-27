pipeline {
    agent any

    environment {
        // ========== 两个仓库地址 ==========
        MOCK_REPO = 'https://github.com/yaojiang22/mock_server.git'
        MOCK_BRANCH = 'main'

        TEST_REPO = 'https://github.com/yaojiang22/api_assert.git'
        TEST_BRANCH = 'main'

        MOCK_USERNAME = 'admin'
        MOCK_PASSWORD = '123456'
    }

    stages {
        // ========== 阶段1：拉取被测项目 (Mock 服务) ==========
        stage('Checkout Mock Server') {
            steps {
                checkout([
                    $class: 'GitSCM',
                    branches: [[name: env.MOCK_BRANCH]],
                    userRemoteConfigs: [[url: env.MOCK_REPO]],
                    extensions: [[$class: 'RelativeTargetDirectory', relativeTargetDir: 'mock_server']]
                ])
                echo "✅ 被测项目(Mock)拉取成功"

                script {
                    env.MOCK_COMMIT = sh(
                        script: 'cd mock_server && git rev-parse --short HEAD',
                        returnStdout: true
                    ).trim()
                    echo "📝 被测项目 Commit: ${env.MOCK_COMMIT}"
                }
            }
        }

        // ========== 阶段2：拉取测试框架 ==========
        stage('Checkout Test Framework') {
            steps {
                checkout([
                    $class: 'GitSCM',
                    branches: [[name: env.TEST_BRANCH]],
                    userRemoteConfigs: [[url: env.TEST_REPO]],
                    extensions: [[$class: 'RelativeTargetDirectory', relativeTargetDir: 'api_assert']]
                ])
                echo "✅ 测试框架拉取成功"
            }
        }

        // ========== 阶段3：构建被测项目 (Mock 服务) ==========
        stage('Build Mock Server') {
            steps {
                dir('mock_server') {
                    sh 'docker build -t mock_server .'
                }
                echo "✅ 被测项目构建成功 (镜像: mock_server)"
            }
        }

        // ========== 阶段4：启动被测服务 ==========
        stage('Start Mock Service') {
            steps {
                script {
                    sh 'docker rm -f mock_server 2>/dev/null || true'
                    sh 'docker run -d -p 5000:5000 --name mock_server mock_server'
                    sh 'sleep 3'
                    sh 'curl -f http://localhost:5000/api/health || exit 1'
                }
                echo "✅ 被测服务启动成功 (端口: 5000)"
            }
        }

        // ========== 阶段5：构建测试镜像 ==========
        stage('Build Test Image') {
            steps {
                dir('api_assert') {
                    sh 'docker build -t api_assert .'
                }
                echo "✅ 测试镜像构建成功"
            }
        }

        // ========== 阶段6：执行测试 ==========
        stage('Run Tests') {
            steps {
                dir('api_assert') {
                    sh '''
                        docker run --rm --network host \
                            -e MOCK_USERNAME=${MOCK_USERNAME} \
                            -e MOCK_PASSWORD=${MOCK_PASSWORD} \
                            -e MOCK_BASE_URL=http://localhost:5000 \
                            api_assert pytest -v -m "not webtest" --alluredir=allure-results
                    '''
                }
            }
            post {
                always {
                    script {
                        dir('api_assert') {
                            // ========== 修复1: 确保目录存在并复制 Allure 结果 ==========
                            sh 'mkdir -p allure-results'

                            // ========== 修复2: 从容器复制 Allure 结果（容器还在运行） ==========
                            // 注意：allure-results 在容器内的 /app 目录下
                            sh 'docker cp mock_server:/app/allure-results/. ./allure-results/ 2>/dev/null || echo "⚠️ 无 Allure 结果可复制"'
                        }
                    }
                    // ========== 修复3: Allure 报告路径指向正确位置 ==========
                    allure includeProperties: false, jdk: '', results: [[path: 'api_assert/allure-results']]
                }
            }
        }

        // ========== 阶段7：清理 ==========
        stage('Cleanup') {
            steps {
                sh 'docker rm -f mock_server 2>/dev/null || true'
                echo "✅ 清理完成"
            }
        }
    }

    post {
        success {
            echo "✅ 所有测试通过！"
            script {
                // ========== 修复4: 安全处理 BUILD_URL，避免 null ==========
                def buildUrl = env.BUILD_URL ?: "请配置 Jenkins Root URL"
                def mockCommit = env.MOCK_COMMIT ?: "未知"

                emailext (
                    subject: "✅ [成功] 集成测试通过 - ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                    body: """
                        📦 被测项目: ${env.MOCK_REPO}
                        📝 被测代码 Commit: ${mockCommit}
                        📊 测试报告: ${buildUrl}allure

                        结果: ✅ 全部通过
                    """,
                    to: '2410509818@qq.com'
                )
            }
        }
        failure {
            echo "❌ 有测试失败！"
            script {
                def buildUrl = env.BUILD_URL ?: "请配置 Jenkins Root URL"
                def mockCommit = env.MOCK_COMMIT ?: "未知"

                emailext (
                    subject: "❌ [失败] 集成测试失败 - ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                    body: """
                        📦 被测项目: ${env.MOCK_REPO}
                        📝 被测代码 Commit: ${mockCommit}
                        📋 控制台日志: ${buildUrl}console

                        结果: ❌ 有用例失败，请检查!
                    """,
                    to: '2410509818@qq.com'
                )
            }
        }
        aborted {
            echo "⏹️ 构建被取消"
        }
    }
}