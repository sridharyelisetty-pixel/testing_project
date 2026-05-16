@echo off

echo Deleting old reports...
rmdir /s /q allure-results
rmdir /s /q allure-report


echo Running pytest...
pytest  --alluredir=allure-results

echo Opening Allure report...
allure serve allure-results

pause