import pytest
import os

pytest.main()

#执行命令
os.system("allure generate -o report -c temps")
