*** Settings ***
Resource  resource.robot
Suite Setup     Open And Configure Browser
Suite Teardown  Close Browser
Test Setup      Reset Application And Go To Register Page

*** Test Cases ***
Register With Valid Credentials
    Set Username    kalle
    Set Password    kalle123
    Set Password Confirmation    kalle123
    Click  button >> text=Register
    Welcome Page Should Be Open

*** Keywords ***
Reset Application And Go To Register Page
    Reset Application
    Go To  ${REGISTER_URL}

Welcome Page Should Be Open
    Get Title  ==  Welcome to Ohtu Application!
