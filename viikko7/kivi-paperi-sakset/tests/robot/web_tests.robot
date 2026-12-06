*** Settings ***
Library           Process
Library           RequestsLibrary
Suite Setup       Kaynnista Web-palvelin
Suite Teardown    Sulje Web-palvelin
Test Setup        Sulje Edellinen Ottelu

*** Variables ***
${PORT}           8001
${BASE_URL}       http://127.0.0.1:${PORT}

*** Test Cases ***
Tekoalypeli Nayttaa Kierrostuloksen
    Aloita Pelimuoto    b
    Tee Siirto          s
    ${vastaus}=    GET On Session    kps    /
    Should Contain    ${vastaus.text}    VIIME KIERROS
    Should Contain    ${vastaus.text}    Tietokone

Parannettu Tekoaly Kaynnistaa Kierroksen
    Aloita Pelimuoto    c
    Tee Siirto          p
    ${vastaus}=    GET On Session    kps    /
    Should Contain    ${vastaus.text}    Parannettu tekoäly
    Should Contain    ${vastaus.text}    VIIME KIERROS

Hot Seat Piilottaa Ensimmäisen Siirron Vuoronvaihdossa
    Aloita Pelimuoto    a
    Tee Siirto          k
    ${vaihtonakyma}=    GET On Session    kps    /
    Should Contain        ${vaihtonakyma.text}    Pelaaja 2, valitse siirtosi.
    Should Not Contain    ${vaihtonakyma.text}    Kivi —
    Tee Siirto            s
    ${tulosnakyma}=    GET On Session    kps    /
    Should Contain    ${tulosnakyma.text}    Sinä voitat kierroksen

Ottelu Paattyy Viiteen Voittoon
    Aloita Pelimuoto    b
    @{voittavat_siirrot}=    Create List    s    k    p    s    k
    FOR    ${siirto}    IN    @{voittavat_siirrot}
        Tee Siirto    ${siirto}
    END
    ${vastaus}=    GET On Session    kps    /
    Should Contain        ${vastaus.text}    OTTELU PÄÄTTYI
    Should Contain        ${vastaus.text}    Sinä voitit
    Should Not Contain    ${vastaus.text}    move-grid

Saksien Mestari Ilmoitetaan Ottelun Paattaytyessa
    Aloita Pelimuoto    a
    FOR    ${kierros}    IN RANGE    5
        Tee Siirto    s
        Tee Siirto    p
    END
    ${vastaus}=    GET On Session    kps    /
    Should Contain    ${vastaus.text}    Saksien Mestari!

Virheellinen Siirto Hylataan
    Aloita Pelimuoto    a
    Tee Siirto          x
    ${vastaus}=    GET On Session    kps    /
    Should Contain    ${vastaus.text}    Valitse kivi, paperi tai sakset

*** Keywords ***
Kaynnista Web-palvelin
    Create Session    kps    ${BASE_URL}
    Start Process    uv    run    python    src/web_app.py    alias=kps-web    env:PORT=${PORT}
    Wait Until Keyword Succeeds    20 sec    1 sec    Tarkista Web-palvelin
    ${kaynnissa}=    Is Process Running    kps-web
    Should Be True    ${kaynnissa}

Tarkista Web-palvelin
    ${vastaus}=    GET On Session    kps    /
    Should Be Equal As Integers    ${vastaus.status_code}    200

Sulje Web-palvelin
    Terminate Process    kps-web    kill=True

Sulje Edellinen Ottelu
    ${vastaus}=    POST On Session    kps    /lopeta
    Should Be Equal As Integers    ${vastaus.status_code}    200

Aloita Pelimuoto
    [Arguments]    ${pelimuoto}
    &{data}=    Create Dictionary    pelimuoto=${pelimuoto}
    ${vastaus}=    POST On Session    kps    /uusi-ottelu    data=${data}
    Should Be Equal As Integers    ${vastaus.status_code}    200

Tee Siirto
    [Arguments]    ${valinta}
    &{data}=    Create Dictionary    siirto=${valinta}
    ${vastaus}=    POST On Session    kps    /siirto    data=${data}    allow_redirects=${False}    expected_status=302
    Should Be Equal As Integers    ${vastaus.status_code}    302