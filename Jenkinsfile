
        // ========== 阶段2：构建 Docker 镜像 ==========
        stage('Build Docker Image') {
            steps {
                script {
                    // 检查镜像是否存在，如果存在先删除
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
                    // 清理旧容器
                    sh 'docker rm -f mock-server 2>/dev/null || true'
                    // 启动新容器
                    sh 'docker run -d -p 5000:5000 --name mock-server api_assert python mock/mock_server.py'
                    // 等待服务启动
                    sleep 3
                }
                echo "✅ Mock 服务启动成功"
            }
        }

        // ========== 阶段4：运行测试 ==========
        stage('Run Tests') {
            steps {
                script {
                    try {
                        sh '''
                            docker run --rm --network host \
                                -e JUHE_API_KEY=${JUHE_API_KEY} \
                                -e MOCK_USERNAME=${MOCK_USERNAME} \
                                -e MOCK_PASSWORD=${MOCK_PASSWORD} \
                                api_assert pytest -v -m "not webtest" --alluredir=allure-results
                        '''
                    } finally {
                        // 无论成功失败，都保存 Allure 结果
                        sh '''
                            docker cp $(docker ps -aq --filter "name=mock-server"):/app/allure-results ./allure-results 2>/dev/null || true
                        '''
                    }
                }
            }
            post {
                always {
                    // 归档 Allure 结果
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
                subject: "✅ [成功] API 测试通过 - ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                body: """
                    构建号: ${env.BUILD_NUMBER}
                    测试结果: 全部通过 ✅
                    查看报告: ${env.BUILD_URL}allure
                """,
                to: 'your-email@company.com'
            )
        }
        failure {
            echo "❌ 有测试失败！"
            emailext (
                subject: "❌ [失败] API 测试失败 - ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                body: """
                    构建号: ${env.BUILD_NUMBER}
                    测试结果: 有用例失败 ❌
                    查看日志: ${env.BUILD_URL}console
                """,
                to: 'your-email@company.com'
            )
        }
        aborted {
            echo "⏹️ 构建被取消"
        }
    }
}