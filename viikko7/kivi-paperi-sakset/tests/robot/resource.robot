*** Settings ***
Library         Browser
Library         Process
Library         RequestsLibrary
Library         String

*** Variables ***
${BASE_URL}       http://127.0.0.1:5001
${SERVER_ALIAS}  kps-web-server

*** Keywords ***
Start Web Application
    ${secret_key}=    Generate Random String    32
    ${environment}=    Create Dictionary    FLASK_SECRET_KEY=${secret_key}
    ${python}=    Evaluate    sys.executable    modules=sys
    Start Process    ${python}    src/web.py
    ...    cwd=${CURDIR}${/}..${/}..
    ...    env=${environment}
    ...    alias=${SERVER_ALIAS}
    Create Session    kps    ${BASE_URL}
    Wait Until Keyword Succeeds    30s    1s    Web Application Should Be Ready

Web Application Should Be Ready
    ${response}=    GET On Session    kps    /
    Should Be Equal As Integers    ${response.status_code}    200

Stop Web Application
    Run Keyword And Ignore Error    Terminate Process    ${SERVER_ALIAS}    kill=True

Open Game Page
    New Context
    New Page    ${BASE_URL}

Start Game Mode
    [Arguments]    ${mode_name}
    Click    button.mode-button >> text="${mode_name}"
    Get Text    h2    ==    ${mode_name}

Click Move
    [Arguments]    ${move_name}
    Click    button.move-button >> text=${move_name}

Play PvP Round
    [Arguments]    ${first_move}    ${second_move}
    Click Move    ${first_move}
    Click Move    ${second_move}
