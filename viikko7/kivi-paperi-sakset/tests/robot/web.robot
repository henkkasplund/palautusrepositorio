*** Settings ***
Resource         resource.robot
Suite Setup      Start Web Application
Suite Teardown   Stop Web Application
Test Setup       Open Game Page
Test Teardown    Close Context

*** Test Cases ***
Player Can Choose Each Game Mode
    Get Text    h2    ==    Valitse vastustaja
    Click    button.mode-button >> text=Pelaaja vastaan pelaaja
    Get Text    h2    ==    Pelaaja vastaan pelaaja
    Click    button.text-button
    Click    button.mode-button >> text="Tekoäly"
    Get Text    h2    ==    Tekoäly
    Click    button.text-button
    Click    button.mode-button >> text="Parannettu tekoäly"
    Get Text    h2    ==    Parannettu tekoäly

AI Round Updates The Score
    Start Game Mode    Tekoäly
    Click Move    Kivi
    Get Text    .history li strong    ==    Pelaaja 2 voitti
    Get Text    .scoreboard div:nth-child(1) strong    ==    0
    Get Text    .scoreboard div:nth-child(3) strong    ==    1

Player Versus Player Hides First Move And Awards Correct Point
    Start Game Mode    Pelaaja vastaan pelaaja
    Click Move    Kivi
    Get Text    .private-move    ==    Ensimmäinen pelaaja on tehnyt siirtonsa. Siirtoa ei näytetä.
    Get Element Count    .history    ==    0
    Get Text    .scoreboard div:nth-child(1) strong    ==    0
    Get Text    .scoreboard div:nth-child(3) strong    ==    0

    Click Move    Sakset
    Get Text    .history li strong    ==    Pelaaja 1 voitti
    Get Text    .scoreboard div:nth-child(1) strong    ==    1
    Get Text    .scoreboard div:nth-child(3) strong    ==    0

Starting A New Game Resets The Score
    Start Game Mode    Tekoäly
    Click Move    Kivi
    Get Text    .scoreboard div:nth-child(3) strong    ==    1
    Click    button.text-button
    Get Text    h2    ==    Valitse vastustaja
    Click    button.mode-button >> text="Pelaaja vastaan pelaaja"
    Get Text    .scoreboard div:nth-child(1) strong    ==    0
    Get Text    .scoreboard div:nth-child(3) strong    ==    0
    Get Element Count    .history    ==    0

Game Ends After Five Wins And Offers A New Game
    Start Game Mode    Tekoäly
    Click Move    Sakset
    Click Move    Kivi
    Click Move    Paperi
    Click Move    Sakset
    Click Move    Kivi

    Get Text    .scoreboard div:nth-child(1) strong    ==    5
    Get Text    .winner    ==    Pelaaja 1 voitti pelin!
    Get Element Count    .move-grid    ==    0
    Click    button.new-game-button
    Get Text    h2    ==    Valitse vastustaja
