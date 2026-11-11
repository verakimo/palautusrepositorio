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

Register With Password Containing Numbers
    Set Username    kalle
    Set Password    kalle123
    Set Password Confirmation    kalle123
    Click  button >> text=Register
    Welcome Page Should Be Open

Register With Password Containing Special Characters
    Set Username    kalle
    Set Password    kalle#abc
    Set Password Confirmation    kalle#abc
    Click  button >> text=Register
    Welcome Page Should Be Open

Reject Password Containing Only Letters
    Set Username    kalle
    Set Password    kallekalle
    Set Password Confirmation    kallekalle
    Click  button >> text=Register
    Registration Should Fail With Message    Password must contain a number or special character

Reject Password With Uppercase And Lowercase Letters Only
    Set Username    kalle
    Set Password    KalleKalle
    Set Password Confirmation    KalleKalle
    Click  button >> text=Register
    Registration Should Fail With Message    Password must contain a number or special character

Register With Matching Password Confirmation
    Set Username    kalle
    Set Password    kalle123
    Set Password Confirmation    kalle123
    Click  button >> text=Register
    Welcome Page Should Be Open

Reject Different Password Confirmation
    Set Username    kalle
    Set Password    kalle123
    Set Password Confirmation    kalle456
    Click  button >> text=Register
    Registration Should Fail With Message    Password and password confirmation do not match

*** Keywords ***
Reset Application And Go To Register Page
    Reset Application
    Go To  ${REGISTER_URL}

Welcome Page Should Be Open
    Get Title  ==  Welcome to Ohtu Application!

Registration Should Fail With Message
    [Arguments]    ${message}
    Register Page Should Be Open
    Get Text  body  *=  ${message}
